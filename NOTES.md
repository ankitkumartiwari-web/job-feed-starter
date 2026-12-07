# Notes

- Track: Frontend — one mobile-first page on GitHub Pages.
- Bug: `min_years()` read the last number, so "0-2 yrs" → 2 and freshers vanished; now takes the lowest number.
- Bug: `normalize_city()` matched city aliases case-sensitively ("Bangalore"/"PUNE" missed); now lowercases first.
- Bug: `dedupe()` keyed on raw text, so "Pune"/"pune" and "Data Analyst"/"DATA ANALYST" weren't merged; now lowercased.
- Page: `docs/index.html` — city filter + search, runs the same cleaning in JS (173 fresher roles; Pune + "analyst" → 1).
- Tests: `pytest -q` → 3 passed; `tests/test_feed.py` untouched.
- Threw away: a Python `/jobs` API plus Render/Netlify/Docker attempts (not part of the frontend track).
