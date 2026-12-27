# Contributing

Thanks for considering a contribution to SentinelScan.

## Before you start

- Open an issue to describe a bug or proposed feature.
- Keep changes focused and explain the reason for the change.
- Do not add real credentials, personal data, private scan targets, or generated database files.
- Keep scanner behavior passive and permission-based.

## Development setup

```bash
python -m venv .venv
# Activate the environment for your operating system
pip install -r requirements.txt
pytest -q
```

## Pull requests

- Describe what changed and why.
- Include steps to reproduce or verify the change.
- Add or update tests where practical.
- Update README or docs when behavior or setup changes.
- Do not claim a security check is comprehensive unless it has been independently validated.
