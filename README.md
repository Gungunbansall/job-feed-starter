# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

**Live API:** https://job-feed-starter-sulu.onrender.com/jobs?city=Pune&q=analyst
Run locally: `python3 app.py`, then open http://localhost:8000/jobs?city=Pune&q=analyst
