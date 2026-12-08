# Notes

- **Broke 1 – cities:** `normalize_city` looked up aliases case-sensitively, so "bangalore"/"Gurgaon" never mapped. Fixed: look up `c.lower()`.
- **Broke 2 – experience:** `min_years` took the *last* number ("0-2 yrs" -> 2), so fresher posts were dropped. Fixed: take the smallest number.
- **Broke 3 – duplicates:** `dedupe` keyed on raw company/title/city, so "DATA ANALYST"/"pune" counted as new. Fixed: lowercase + strip, and use the normalized city.
- **Added:** `search(jobs, city, role_contains, fresher_only=True)` in `feed.py` (case-insensitive, newest first) and `app.py` serving `GET /jobs?city=Pune&q=analyst` as JSON. `pytest.ini` sets `pythonpath = .` so plain `pytest -q` can import `jobfeed`.
- **Threw away:** Flask/FastAPI. I used Python's built-in `http.server` so there is nothing to install. I also dropped keying duplicates on URL (tracking params differ), because company+title+city is enough.
- **Kept as-is:** "Navi Mumbai" -> Mumbai (existing alias). Data oddities like "Senior Software Engineer" marked "Fresher" are left alone; I filter on the experience field only.
- **Live:** https://job-feed-starter-sulu.onrender.com/jobs?city=Pune&q=analyst (Render free plan: the first request after it has been idle can take ~50s).
- **Limits:** `q` matches the job title only, not the company. There are no new tests for `search()`, only a manual check with curl (Pune + analyst -> 1 result, 164 fresher posts in total).
