# Publish SentinelScan on GitHub

## 1. Create the repository

1. Sign in to GitHub and create a new repository named `sentinelscan`.
2. Set it to **Public** if you want it visible on your portfolio.
3. Do not initialize it with a README, `.gitignore`, or license because this project already contains those files.

## 2. Extract and open the project

Extract `sentinelscan_github_ready.zip`. Open the extracted `sentinelscan` folder in VS Code, then open its integrated terminal.

## 3. Push the project

Replace `<YOUR-USERNAME>` with your GitHub username:

```bash
git init
git add .
git commit -m "Initial commit: SentinelScan web vulnerability scanner"
git branch -M main
git remote add origin https://github.com/<YOUR-USERNAME>/sentinelscan.git
git push -u origin main
```

GitHub may open a browser sign-in flow to authorize Git. Do not paste an access token into source code or commit it to the repository.

## 4. Add repository details

Suggested GitHub **About** description:

> A Flask-based passive web security scanner with SQLite scan history, heuristic risk summaries, and PDF/JSON reports.

Suggested topics:

`flask` `python` `cybersecurity` `web-security` `vulnerability-scanner` `sqlite` `owasp` `security-tools` `learning-project`

## 5. Add screenshots

Run the app locally, capture the genuine screens listed in `docs/SCREENSHOTS.md`, and place them in `screenshots/`. Commit the screenshots:

```bash
git add screenshots/
git commit -m "Add application screenshots"
git push
```

## 6. Check the repository

- Confirm the README renders correctly on the repository home page.
- Check that `.env`, `instance/`, `*.db`, and `.venv/` are not committed.
- Open the **Actions** tab and confirm the pytest workflow completes after dependencies are available.
- Add a repository description and topics under the repository's About settings.
