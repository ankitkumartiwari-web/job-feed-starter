# Notes

- **min_years** took the last number, so "0-2 yrs" counted as 2 and freshers vanished. Now uses the lowest number.
- **normalize_city** looked aliases up case-sensitively ("Bangalore"/"PUNE" missed). Now lowercases before lookup.
- **dedupe** keyed on raw values, so "Pune"/"pune" and "Data Analyst"/"DATA ANALYST" were not deduped. Key is lowercased.
- Added `search(jobs, city, role_contains, fresher_only)` returning results newest-first by `posted_on`.
- Added `server.py`: dependency-free `GET /jobs?city=Pune&q=analyst`; runs locally with `python server.py`.
- Live page: `docs/index.html` on GitHub Pages reproduces the fresher feed with city filter + search in the browser. The Python API itself is still local only (`python server.py`).
- Tests pass (`pytest -q`); no test files were edited.
- Discarded: one Netlify Python-function attempt (its bundler found no functions).
