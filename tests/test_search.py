from jobfeed.feed import search

JOBS = [
    {"id": "1", "title": "Data Analyst", "company": "A", "city": "bangalore", "experience": "Fresher", "posted_on": "2026-11-01", "url": "u1"},
    {"id": "2", "title": "Backend Engineer", "company": "B", "city": "Bengaluru", "experience": "Fresher", "posted_on": "2026-11-20", "url": "u2"},
    {"id": "3", "title": "Senior Engineer", "company": "C", "city": "Pune", "experience": "5+ years", "posted_on": "2026-11-10", "url": "u3"},
    {"id": "4", "title": "Data Analyst", "company": "D", "city": "Pune", "experience": "0-2 yrs", "posted_on": "2026-11-15", "url": "u4"},
]


def ids(result):
    return [j["id"] for j in result]


def test_city_filter_ignores_case_and_uses_aliases():
    result = search(JOBS, city="BANGALORE")
    assert ids(result) == ["2", "1"]
    assert all(j["city"] == "Bengaluru" for j in result)


def test_results_are_newest_first():
    assert ids(search(JOBS)) == ["2", "4", "1"]


def test_fresher_only_default_excludes_experienced_and_false_includes():
    assert "3" not in ids(search(JOBS))
    assert ids(search(JOBS, fresher_only=False)) == ["2", "4", "3", "1"]


def test_role_contains_is_case_insensitive_and_combines_with_city():
    assert ids(search(JOBS, role_contains="ANALYST")) == ["4", "1"]
    assert ids(search(JOBS, city="pune", role_contains="analyst")) == ["4"]


def test_no_match_returns_empty_list():
    assert search(JOBS, city="Mars") == []


def test_duplicates_are_removed():
    dup = dict(JOBS[0], id="99", city="Bangalore", title="DATA ANALYST")
    assert len(search(JOBS + [dup], city="Bengaluru")) == 2

def test_empty_q_means_no_title_filter():
    assert ids(search(JOBS, role_contains="")) == ["2", "4", "1"]


def test_city_with_extra_spaces_still_matches():
    assert ids(search(JOBS, city="  pune ")) == ["4"]


def test_city_filter_with_fresher_only_false():
    assert ids(search(JOBS, city="Pune", fresher_only=False)) == ["4", "3"]