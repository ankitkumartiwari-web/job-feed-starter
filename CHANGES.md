# Change Record

Tracked per file relative to the original `job-feed-starter.zip`.

## Modified

### `jobfeed/feed.py`
- `normalize_city`: alias lookup was case-sensitive (`CITY_ALIASES.get(c, ...)`).
  Now lowercases the key: `CITY_ALIASES.get(c.lower(), c.title())`.
- `min_years`: used the last number (`nums[-1]`), so "0-2 yrs" -> 2.
  Now uses the lowest number: `min(int(n) for n in nums)`.
- `dedupe`: key was case-sensitive, so "Pune"/"pune" and
  "Data Analyst"/"DATA ANALYST" counted as different posts.
  Key now lowercases company, title and city.
- Added `search(jobs, city=None, role_contains=None, fresher_only=True)`:
  filters by normalised city and a case-insensitive title substring,
  returns results sorted newest-first by `posted_on`.

## Added

### `server.py`
- Stdlib-only HTTP server exposing `GET /jobs?city=Pune&q=analyst`
  (no third-party dependency). Delegates to `jobfeed.feed.search`.

### `NOTES.md`
- <=10-line summary of what broke, what changed, what was thrown away.

### `CHANGES.md`
- This per-file change record.

### `.gitignore`
- Ignores `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, virtualenvs, `*.zip`.

## Unchanged
- `tests/test_feed.py` (not edited, per instructions).
- `data/jobs.json`, `README.md`, `ISSUE.md`, `jobfeed/__init__.py`.

## Verification
- `python -m pytest -q` -> `3 passed`.
- `GET /jobs?city=Pune&q=analyst` returned the expected single record.
