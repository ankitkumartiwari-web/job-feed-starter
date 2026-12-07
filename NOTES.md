# Notes

- Fixed 3 failing tests in `jobfeed/feed.py`; function names unchanged; `pytest -q` → 3 passed.
- `min_years()` now takes the lowest number ("0-2 yrs" → 0); `normalize_city()` lowercases before alias lookup; `dedupe()` lowercases company/title/city.
- Backend: added `search(jobs, city=None, role_contains=None, fresher_only=True)`; `server.py` serves `GET /jobs?city=Pune&q=analyst`; `render.yaml` deploys it on Render.
- Frontend: `docs/index.html` — mobile-first feed with city filter + search, deployed on GitHub Pages; calls the Render `/jobs` API and falls back to bundled data if offline.
- Page logic mirrors `feed.py` (173 fresher roles; Pune + "analyst" → 1).
- Threw away: a Netlify Python-function attempt (Netlify can't run Python) and Docker/Procfile scaffolding.
- Live backend on Render: `https://job-feed-api-s0a3.onrender.com/jobs?city=Pune&q=analyst` (free tier cold-starts ~30–50s).
