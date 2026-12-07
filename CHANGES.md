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
- Now binds `0.0.0.0` and reads `PORT` env so it works in containers/hosts.

## Added

- `NOTES.md` - <=10-line summary of what broke/changed/was discarded.
- `CHANGES.md` - this per-file record.
- `.gitignore` - ignores `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, venvs, `*.zip`.
- `Dockerfile` - `python:3.12-slim`, runs `server.py` on `$PORT`.
- `Procfile` - `web: python server.py` (Render/Railway/Heroku-style hosts).

## Removed (never committed)
- A Netlify Python-function attempt (`netlify/functions/jobs.py`, `netlify.toml`, `public/`)
  was tried and reverted: Netlify's bundler found no functions because it does not run
  Python; the deployed site returned 404 for `/jobs`.

## Unchanged
- `tests/test_feed.py` (not edited, per instructions), `data/jobs.json`, `README.md`, `ISSUE.md`, `jobfeed/__init__.py`.

## Verification
- `python -m pytest -q` -> `3 passed`.
- Local `GET /jobs?city=Pune&q=analyst` returned the expected single record.
- Hosted API: not completed (see Removed / NOTES).
