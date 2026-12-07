"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}


def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)


def _squash(s):
    return " ".join(str(s or "").split())


def normalize_city(city):
    c = _squash(city)
    return CITY_ALIASES.get(c.lower(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or re.search(r"\bintern(ship)?s?\b", e):
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1


def _key(job):
    return (
        _squash(job.get("company")).lower(),
        _squash(job.get("title")).lower(),
        normalize_city(job.get("city")).lower(),
    )


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city, ignoring case/spacing/city aliases)."""
    seen, out = set(), []
    for j in jobs:
        k = _key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j.get("city"))) for j in dedupe(jobs) if is_fresher(j)]


def _date_key(job):
    return job.get("posted_on") or ""  # ISO date (YYYY-MM-DD), so string sort works


def search(jobs, city=None, role_contains=None, fresher_only=True):
    if fresher_only:
        out = fresher_feed(jobs)
    else:
        out = [dict(j, city=normalize_city(j.get("city"))) for j in dedupe(jobs)]

    if city and city.strip():
        target = normalize_city(city)
        out = [j for j in out if j["city"] == target]

    if role_contains and role_contains.strip():
        q = role_contains.strip().lower()
        out = [j for j in out if q in _squash(j.get("title")).lower()]

    return sorted(out, key=_date_key, reverse=True)  # newest first