from pathlib import Path
from typing import Optional
from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI()
JOBS = load(Path(__file__).resolve().parent / "data" / "jobs.json")


@app.get("/jobs")
def get_jobs(city: Optional[str] = None, q: Optional[str] = None, fresher_only: bool = True):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)