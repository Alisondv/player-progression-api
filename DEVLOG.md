# Devlog

## 2026-12-17
- Done: created the repo, first route (/health) and README
- Broke: PowerShell blocked the venv activation; fixed with Set-ExecutionPolicy
- Next: first pytest test

## 2026-12-21
- Done: added the GET /players/{player_name} route and the level calculation rule (game_rules.py)
- Broke: got a 422 error because the path variable and the function parameter had different names; also learned that a function parameter not in the path becomes a required query parameter. The first level rule returned 2 instead of 3 for 250 XP because it was missing the starting level (+1)
- Next: - Next: write automated tests for calculate_level with pytest

## 2026-12-22
- Done: added a tests folder with 4 pytest tests for calculate_level and added pytest to requirements.txt; Added route tests with TestClient and the add_experience rule, which rejects zero or negative values
- Broke: first wrote a single test with 4 asserts; pytest stops at the first failing assert, so I split it into one test per case. Removed the +1 on purpose to see the failure report, then restored it. Also fixed a test name copied from another case (99 instead of 250)
- Next: store players in a SQLite database