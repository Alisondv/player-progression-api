# Devlog

## 2026-12-17
- Done: created the repo, first route (/health) and README
- Broke: PowerShell blocked the venv activation; fixed with Set-ExecutionPolicy
- Next: first pytest test

## 2026-12-21
- Done: added the GET /players/{player_name} route and the level calculation rule (game_rules.py)
- Broke: got a 422 error because the path variable and the function parameter had different names; also learned that a function parameter not in the path becomes a required query parameter. The first level rule returned 2 instead of 3 for 250 XP because it was missing the starting level (+1)
- Next: connect the level rule to the /players route using a query parameter