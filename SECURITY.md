# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability, please report it responsibly:

- **Do NOT** open a public GitHub issue
- Email [admin@devflare.de](mailto:admin@devflare.de) or use GitHub's private vulnerability reporting
- Include: description, steps to reproduce, potential impact

## Response Timeline

| Action | Timeframe |
|---|---|
| Acknowledgment | Within 48 hours |
| Assessment | Within 1 week |
| Fix or mitigation | Within 2 weeks (depending on severity) |

## Scope

This project is a Pygame CE game. Security concerns are limited to:

- Dependency vulnerabilities (pygame-ce, ruff)
- Malicious asset files (if community contributions are accepted)

## Dependencies

We pin dependencies via `uv.lock` and use semantic versioning ranges.
Run `uv lock --upgrade` regularly to pull security patches.
