import os
import requests
from flask import current_app, url_for

GITHUB_AUTHORIZE_URL = "https://github.com/login/oauth/authorize"
GITHUB_ACCESS_TOKEN_URL = "https://github.com/login/oauth/access_token"
GITHUB_API_USER_URL = "https://api.github.com/user"
GITHUB_API_REPOS_URL = "https://api.github.com/user/repos"
GITHUB_API_EVENTS_URL = "https://api.github.com/repos/{full_name}/events"

def get_github_oauth_url():
    client_id = current_app.config["GITHUB_CLIENT_ID"]
    callback = current_app.config["GITHUB_OAUTH_CALLBACK_URL"]
    scope = "repo"
    return f"{GITHUB_AUTHORIZE_URL}?client_id={client_id}&redirect_uri={callback}&scope={scope}"

def exchange_code_for_token(code: str) -> str:
    data = {
        "client_id": current_app.config["GITHUB_CLIENT_ID"],
        "client_secret": current_app.config["GITHUB_CLIENT_SECRET"],
        "code": code,
        "redirect_uri": current_app.config["GITHUB_OAUTH_CALLBACK_URL"],
    }
    headers = {"Accept": "application/json"}
    response = requests.post(GITHUB_ACCESS_TOKEN_URL, data=data, headers=headers, timeout=10)
    response.raise_for_status()
    payload = response.json()
    return payload.get("access_token")

def fetch_github_user(access_token: str) -> dict:
    headers = {"Authorization": f"Bearer {access_token}", "Accept": "application/json"}
    response = requests.get(GITHUB_API_USER_URL, headers=headers, timeout=10)
    response.raise_for_status()
    return response.json()

def fetch_github_repos(access_token: str) -> list:
    headers = {"Authorization": f"Bearer {access_token}", "Accept": "application/json"}
    response = requests.get(GITHUB_API_REPOS_URL, headers=headers, timeout=10)
    response.raise_for_status()
    return response.json()

def fetch_repo_events(access_token: str, full_name: str) -> list:
    headers = {"Authorization": f"Bearer {access_token}", "Accept": "application/json"}
    url = GITHUB_API_EVENTS_URL.format(full_name=full_name)
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    return response.json()
