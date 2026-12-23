# player-progression-api

A Python API that stores game players' progress: level, XP and quests. A study and portfolio project, built step by step, with tests from the start.

## Status

Work in progress. The API currently has a `GET /health` route.

## The problem

A game needs to keep each player's progress on a server, not inside the game itself, where it could be tampered with. The rules live on the server too. For example, completing the same quest twice must not grant XP twice.

## Roadmap

- [ ] Player and level-up logic with an XP curve, covered by tests
- [ ] Player and quest models
- [ ] SQL storage for players, quests and completed quests, with no duplicate completions
- [ ] Quest generation with an LLM, with validated output and a fallback when the model fails
- [ ] Full REST API: players, quests, quest completion, leaderboard and quest generation
- [ ] API tests, CI with GitHub Actions and linting with ruff
- [ ] Deployment on Render with a PostgreSQL database on Neon
- [ ] An agent that uses the API's own routes as tools
- [ ] Integration with a Roblox game (optional)

## Running locally

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m fastapi dev app/main.py
```

Then open http://127.0.0.1:8000/docs.