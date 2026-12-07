# Change Record

Tracked per file relative to the original `job-feed-starter.zip`.

## Modified

### `jobfeed/feed.py`
- `normalize_city`: alias lookup was case-sensitive; now `CITY_ALIASES.get(c.lower(), c.title())`.
- `min_years`: used `nums[-1]` ("0-2 yrs" -> 2); now `min(int(n) for n in nums)`.
- `dedupe`: key was case-sensitive; now lowercases company, title and city.
- Added `search(jobs, city=None, role_contains=None, fresher_only=True)`, newest-first by `posted_on`.

### `server.py`
- Stdlib-only HTTP server for `GET /jobs?city=Pune&q=analyst`; delegates to `search`.
- Binds `0.0.0.0` and reads `PORT` env so it can also run on any host if deployed.

## Added

- `NOTES.md` - <=10-line summary of what broke/changed/was discarded.
- `CHANGES.md` - this per-file record.
- `.gitignore` - ignores `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, venvs, `.netlify/`, `*.zip`.
- `docs/index.html` + `docs/jobs.json` - mobile-first static feed (city filter + search),
  served via GitHub Pages. Mirrors `feed.py` logic in the browser (same counts).
- `render.yaml` + `requirements.txt` - one-click Render blueprint to host the real
  `/jobs` Python API (`python server.py`, stdlib only, no deps).

## Removed (never committed / reverted)
- A Netlify Python-function attempt (`netlify/functions/jobs.py`, `netlify.toml`, `public/`)
  was tried and reverted: Netlify does not run Python, so `/jobs` returned 404.
- Unneeded Docker/Procfile scaffolding was added then removed to keep the repo minimal.

## Unchanged
- `tests/test_feed.py` (not edited, per instructions), `data/jobs.json`, `README.md`, `ISSUE.md`, `jobfeed/__init__.py`.

## Verification
- `python -m pytest -q` -> `3 passed`.
- Local `GET /jobs?city=Pune&q=analyst` returned the expected single record.
- Static page logic matches Python: 173 fresher roles, 1 Pune+analyst.
- Hosted Python API: not completed (see Removed / NOTES); static page is live on GitHub Pages.
