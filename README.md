# job-feed-starter

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed, with a search function and a small HTTP API (Backend track).

## What's here
- `jobfeed/feed.py`: `normalize_city`, `min_years`, `is_fresher`, `dedupe`, `fresher_feed`, and `search(jobs, city=None, role_contains=None, fresher_only=True)`.
- `app.py`: FastAPI app with `GET /jobs?city=Pune&q=analyst` (JSON, newest first by `posted_on`).
- `NOTES.md`: what broke, what I changed, what I threw away, and what I did not do.

## Run it
```
pip install pytest fastapi uvicorn
python -m pytest -q
uvicorn app:app --reload
```
Then open `http://127.0.0.1:8000/jobs?city=Pune&q=analyst`.

## Query parameters
- `city`: case-insensitive, aliases applied (e.g. `Bangalore` matches `Bengaluru`).
- `q`: substring match on the job title, case-insensitive.
- `fresher_only`: defaults to `true`.

## Limits
Not deployed. Tests for `search()` and the API are not written yet. See `NOTES.md`.