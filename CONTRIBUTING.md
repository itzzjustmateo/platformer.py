# Contributing

## Development Setup

1. Clone the repo
2. Run `uv sync` (installs pygame-ce + dev tools)
3. Run `uv run python main.py` to verify it works

## Code Quality

| Command | Purpose |
|---|---|
| `uv run ruff check` | Lint |
| `uv run ruff format` | Format |
| `uv run pytest` | Tests |

All three must pass in CI before merge.

## Commit Convention

Use [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` new feature
- `fix:` bug fix
- `docs:` documentation
- `chore:` maintenance
- `refactor:` code restructuring
- `test:` adding tests

## Pull Requests

1. Fork or branch from `main`
2. Keep PRs focused — one change per PR
3. Update docs if adding features
4. Request a review

## Assets

- Place new sprites in the correct `assets/` subdirectory
- Use `snake_case` filenames (e.g., `fire_ball.png`)
- No spaces or parentheses in filenames
- Follow the existing directory structure:
  - `backgrounds/` — tiled background textures
  - `characters/` — player/NPC sprite sheets
  - `effects/` — particles, transitions, shadows
  - `items/` — collectibles, checkpoints, boxes
  - `menu/` — buttons, text, level icons
  - `terrain/` — tilesets
  - `traps/` — hazards and obstacles

## Project Structure

```
platformer-python/
├── assets/          # Game sprites and tilesets
├── main.py          # Entry point
├── pyproject.toml   # Project config (uv)
├── uv.lock          # Dependency lockfile
└── .github/         # CI/CD workflows
```

## Questions?

Open a discussion or reach out at [admin@devflare.de](mailto:admin@devflare.de).
