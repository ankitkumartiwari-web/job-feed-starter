# Notes

- **min_years** took the last number, so "0-2 yrs" counted as 2 and freshers vanished. Now uses the lowest number.
- **normalize_city** looked aliases up case-sensitively ("Bangalore"/"PUNE" missed). Now lowercases before lookup.
- **dedupe** keyed on raw values, so "Pune"/"pune" and "Data Analyst"/"DATA ANALYST" were not deduped. Key is lowercased.
- Added `search(jobs, city, role_contains, fresher_only)` returning results newest-first by `posted_on`.
- Added `server.py`: dependency-free `GET /jobs?city=Pune&q=analyst`; runs locally with `python server.py`.
- `render.yaml` + `server.py` are ready for a one-click Render deploy of the real `/jobs` API; I could not deploy from here (no Render account key), so it runs locally with `python server.py`. Static feed is live on GitHub Pages (`docs/`).
- Tests pass (`pytest -q`); no test files were edited.
- Discarded: one Netlify Python-function attempt (its bundler found no functions).
