import React, { useState, useEffect } from "react";
import axios from "axios";

function App() {
  const [authUrl, setAuthUrl] = useState("");
  const [user, setUser] = useState(null);
  const [repos, setRepos] = useState([]);
  const [collab, setCollab] = useState([]);
  const [userId, setUserId] = useState("");

  const startGithubLogin = async () => {
    const res = await axios.get("/api/auth/github/login");
    window.location.href = res.data.authUrl;
  };

  // For a simple demo, allow manual entry of userId returned from callback API.
  const loadData = async () => {
    if (!userId) return;
    const headers = { "X-User-Id": userId };

    const [reposRes, collabRes] = await Promise.all([
      axios.get("/api/repos/", { headers }),
      axios.get("/api/analytics/collaboration-summary", { headers })
    ]);

    setRepos(reposRes.data);
    setCollab(collabRes.data);
  };

  return (
    <div style={{ fontFamily: "system-ui", padding: "1.5rem" }}>
      <h1>Gitlytics</h1>
      <p>A lightweight dashboard to explore GitHub collaboration.</p>

      <section style={{ marginTop: "1rem" }}>
        <h2>1. Connect GitHub</h2>
        <button onClick={startGithubLogin}>
          Login with GitHub
        </button>
        <p style={{ fontSize: "0.9rem", marginTop: "0.5rem" }}>
          (After login, note the <code>userId</code> from the JSON response.)
        </p>
      </section>

      <section style={{ marginTop: "1.5rem" }}>
        <h2>2. Load Collaboration Data</h2>
        <label>
          Your userId:{" "}
          <input
            value={userId}
            onChange={e => setUserId(e.target.value)}
            placeholder="Paste userId from callback response"
          />
        </label>
        <button onClick={loadData} style={{ marginLeft: "0.5rem" }}>
          Load Data
        </button>
      </section>

      <section style={{ marginTop: "1.5rem" }}>
        <h2>Repositories</h2>
        {repos.length === 0 && <p>No repos loaded yet.</p>}
        <ul>
          {repos.map(r => (
            <li key={r.id}>
              <strong>{r.fullName}</strong> {r.private ? "(private)" : ""}
            </li>
          ))}
        </ul>
      </section>

      <section style={{ marginTop: "1.5rem" }}>
        <h2>Collaboration</h2>
        {collab.length === 0 && <p>No collaboration events synced yet.</p>}
        <table border="1" cellPadding="4">
          <thead>
            <tr>
              <th>Repo</th>
              <th>Actor</th>
              <th>Event Type</th>
              <th>Count</th>
            </tr>
          </thead>
          <tbody>
            {collab.map((c, idx) => (
              <tr key={idx}>
                <td>{c.repo}</td>
                <td>{c.actor}</td>
                <td>{c.eventType}</td>
                <td>{c.count}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </div>
  );
}

export default App;
