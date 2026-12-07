1. normalize_city: alias lookup used the original case ("Bangalore" missed the lowercase key). Now lowercases before lookup.
2. min_years: took the last number, so "0-2 yrs" gave 2. Now takes the minimum, so "0-2 yrs" and "1-3 years" count as fresher.
3. dedupe: key used raw company/title/city. Now lowercased, whitespace-squashed, with normalized city, so "Pune"/"pune" and "Bangalore"/"Bengaluru" dedupe together.
4. Added search() in jobfeed/feed.py and GET /jobs (FastAPI). Sorted newest first by posted_on (ISO dates, so string sort works).
5. Checked by hand: /jobs?city=Bangalore and ?city=BANGALORE give the same 23 jobs, all "Bengaluru", sorted newest first. ?city=Pune&q=analyst works.
6. Threw away: a "6 months" rule and a multi-name date-field guess. Neither was backed by the data.
7. AI (Claude) wrote most of the code. I ran the tests and fixed a NameError caused by a leftover duplicate _date_key.
8. Added tests/test_search.py (6 tests: city case/alias, newest-first, fresher_only, title search, no-match, dedupe). Not done: not deployed, the HTTP endpoint was only tested by hand in the browser. Data quirk: "Senior Software Engineer" with "0-2 yrs" counts as fresher, per the spec.