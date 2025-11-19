# Gitlytics

Tech stack: **Python, Flask, React, PostgreSQL, Docker, Celery, Redis, GitHub OAuth**

Gitlytics is a full stack web app that connects to a user's GitHub account,
pulls repository and collaboration data via the GitHub API, and visualizes
collaboration metrics on the frontend.

This project is split into:

- `backend/` — Flask REST API, GitHub OAuth, Celery tasks, PostgreSQL.
- `frontend/` — React SPA consuming the REST API.
- `docker-compose.yml` — Orchestrates backend, frontend, PostgreSQL and Redis.

> All secrets and OAuth credentials are **placeholders** — replace them with your own.
