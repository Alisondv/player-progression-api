# Devlog

## 2026-12-17
- Done: created the repo, first route (/health) and README
- Broke: PowerShell blocked the venv activation; fixed with Set-ExecutionPolicy
- Next: first pytest test

## 2026-12-21
- Done: added the GET /players/{player_name} route
- Broke: got a 422 error because the path variable and the function parameter had different names; also learned that a function parameter not in the path becomes a required query parameter
- Next: add experience points and level-up rules