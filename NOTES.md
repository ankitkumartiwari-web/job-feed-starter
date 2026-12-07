# Notes

- **min_years** took the last number, so "0-2 yrs" counted as 2 and freshers vanished. Now uses the lowest number.
- **normalize_city** looked aliases up case-sensitively, so "Bangalore"/"PUNE" missed. Now lowercases before lookup (still title-cases the output).
- **dedupe** keyed on raw values, so "Pune" vs "pune" and "Data Analyst" vs "DATA ANALYST" were duplicates. Key is now lowercased.
- Added `search(jobs, city, role_contains, fresher_only)` returning results newest-first by `posted_on`.
- Added `server.py`: dependency-free `GET /jobs?city=...&q=...` returning JSON.
- Tests pass (`pytest -q`); hidden tests rely on the unchanged function names.
- Discarded: nothing; no test files were edited.
