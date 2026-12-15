# Library Management System — Amp Starter

A professional Library Management System starter governed by the supplied Amp multi-agent workflow.

**Target GitHub repository:** https://github.com/PhalKim/e-library.git. See `GITHUB_REPOSITORY.md` and `AMP_INITIAL_PROMPT.md` for the safe handoff and push/PR workflow.

## Technology
- Frontend: HTML5, CSS3, vanilla JavaScript, Bootstrap 5, Bootstrap Icons
- Backend: Python, Django; Django REST Framework only when justified
- Database: SQLite via Django ORM
- Deployment target: Docker on an inspected host, behind a reverse proxy, with Cloudflare DNS/proxy as approved
- Public hostname target: `e-library.phalkim.site`

## Start with Amp
1. Put this folder in the intended Git repository.
2. Inspect `git status`, `gh auth status`, and `gh repo view`.
3. Ensure the original governance files are in the repository root.
4. Start Amp in this directory.
5. Paste the instructions in `AMP_INITIAL_PROMPT.md`.
6. Amp must inspect the repo and GitHub access before creating issues or branches. If access fails, stop and report the blocker.

## Local development
The initial project scaffold is intentionally not a complete application. Ask Amp to create the Django project and apps in Phase 1 after repository assessment and issue creation.

Suggested local setup after Phase 1 generates the project:
```bash
cp .env.example .env
docker compose build
docker compose up -d
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```
Check the generated Docker Compose service name and project settings before running commands; do not assume `web` if Amp changes the service name.

## Project phases
1. Foundation: architecture, Django configuration, SQLite, Docker, base UI, authentication.
2. Core catalog: books, copies, authors, publishers, categories, members, inventory.
3. Operations: borrowing, returning, reservations, fines, notifications.
4. Dashboard, reporting, audit logs.
5. Testing, security, database and performance reviews.
6. Deployment, backup/restore, documentation.

## Production deployment warning
Do not deploy merely because the hostname is listed here. The origin IP, server access, Cloudflare zone, DNS record, reverse proxy, TLS mode, firewall, and hosting topology must be verified first. No production change is authorized by this starter package. See `docs/deployment/cloudflare-subdomain-deployment.md`.

## Governance
Read `AGENTS.md`, `DATABASE_RULES.md`, and `PR_TEMPLATE.md`. Never merge automatically. Human approval is required for production deployment and DNS changes.
