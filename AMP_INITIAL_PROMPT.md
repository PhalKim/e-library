# Amp Initial Prompt — Library Management System

**Target GitHub repository:** `https://github.com/PhalKim/e-library.git`

**Important:** Your task is to build the application source code in this repository and publish the work to the target GitHub repository using the safe branch/PR workflow below. Do not claim a push succeeded unless Git confirms it.

Act as the Tech Lead of a professional AI software engineering team. Build a production-minded Library Management System in this repository while following `AGENTS.md`, `DATABASE_RULES.md`, `PR_TEMPLATE.md`, and `README.md`.

## Fixed technology requirements
- Frontend: HTML5, CSS3, vanilla JavaScript, Bootstrap 5, Bootstrap Icons.
- Backend: Python + Django. Use Django REST Framework only where an API is needed.
- Database: SQLite through Django ORM and migrations.
- Containerization: Docker and Docker Compose.
- Target deployment hostname: `e-library.phalkim.site`, with Cloudflare in front of the origin if the existing infrastructure supports it.

Do not introduce a different frontend framework, backend, or database without asking for approval.

## First: assess, do not blindly modify
1. Inspect repository files and `git status`.
2. Read all governance files and inspect existing code.
3. Discover relevant Amp skills and verify available subagent functionality.
4. Check `gh auth status` and `gh repo view`. Do not print tokens or secrets. If GitHub access is unavailable, stop and tell the user what authentication/access is missing.
5. Identify the actual default/base branch. Never assume it is `main` or `develop`.
6. Verify the repository identity is exactly `PhalKim/e-library` and inspect its current files, branches, and remote. If this local folder is not already connected to the target repository, add `origin` pointing to `https://github.com/PhalKim/e-library.git` only after confirming no conflicting remote exists. Never replace an unrelated remote silently.
7. Preserve existing repository content. Do not force-push, overwrite unrelated work, or push directly to the default branch.
6. Find a matching GitHub issue or create one with scope and acceptance criteria. If GitHub access fails, stop.
7. Present architecture, app boundaries, ERD, palette proposal, issue scope, task breakdown, risks, and Phase 1 plan before broad implementation.

## Product modules
Create modular Django apps for:
- accounts and role-based access
- dashboard
- members and membership types
- books and physical book copies
- authors
- publishers
- categories
- inventory and shelves
- circulation (borrowing and returns)
- reservations and queues
- fines and payments
- notifications
- reports
- audit logs
- shared core/configuration

Adjust module boundaries if a better documented design is justified. Keep business rules in service/domain modules, not oversized views.

## Core business rules
- Only active/eligible members may borrow.
- Enforce configurable borrowing limits and loan periods.
- Only available physical copies can be checked out.
- A physical copy cannot be actively loaned to more than one member.
- Record checkout, due date, return date, actor, and status.
- Handle overdue calculations and configurable fine policies.
- Do not charge a fine twice for the same overdue period/payment event.
- Reservation queues must have deterministic ordering and expiration rules.
- Preserve circulation, payment, and audit history.
- Use transaction-safe workflows and explicitly document SQLite's concurrency limits.
- Validate all permissions server-side.

## UI/UX
Generate a coherent, accessible design system suitable for a modern library: calm, trustworthy, knowledge-oriented, professional. AI should choose and justify the palette rather than copy arbitrary colors. Define CSS custom properties for primary, secondary, accent, page background, surfaces, sidebar, text, borders, success, warning, danger, info, hover, active, and disabled states. Target WCAG 2.2 AA contrast. Use consistent typography, spacing, radii, shadows, buttons, forms, tables, badges, dialogs, toasts, empty states, and responsive navigation. Keep the UI Bootstrap-based.

## Security
Use Django security best practices: secure authentication, server-side authorization, CSRF, output escaping, ORM query safety, validated uploads, secure sessions/cookies, environment-based secrets, and production settings with `DEBUG=False`. Never commit `.env`, credentials, API tokens, private keys, or database dumps containing real member data.

## Deployment planning
Prepare a deployment plan for `e-library.phalkim.site`, but do not execute production changes. First inspect and report:
- origin server OS and Docker availability
- public origin IP (only use it locally in deployment configuration; do not expose secrets)
- Cloudflare zone/DNS access and current record state
- existing Nginx/Apache/Traefik/Caddy reverse proxy and port usage
- TLS mode and certificate approach
- firewall rules
- persistent paths for SQLite database and media
- backup/restore plan and monitoring/logging

Recommend a DNS record and reverse-proxy/TLS configuration only after verifying the environment. Do not guess the origin IP. Do not enable Cloudflare proxy or change TLS mode without explaining compatibility and obtaining approval. Do not expose port 8000 publicly. Use a production WSGI server (e.g. Gunicorn) behind the existing reverse proxy. Configure `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` for the exact hostname. Persist and back up SQLite and media. Provide rollback steps. Ask for explicit approval before DNS, firewall, server, service, or production database changes.

## Workflow
Use separate feature branches/worktrees for independent writers. Assign Backend, Frontend, Database, Security, QA, and independent Review agents where supported. Do not claim parallel work unless it happened. Use Conventional Commits, push feature branches, create PRs using `PR_TEMPLATE.md`, run tests, obtain independent reviews, and wait for human approval. Never auto-merge.

## First deliverable
Return:
1. repository assessment
2. proposed architecture and folder structure
3. ERD and model relationships
4. Django app responsibilities
5. AI-generated color palette and accessibility rationale
6. GitHub issue and acceptance criteria
7. agent task assignments/dependencies
8. Phase 1 implementation plan and risks

Then implement Phase 1 in small reviewable steps, subject to the workflow and approval requirements.


## Required GitHub destination and delivery
- Repository URL: https://github.com/PhalKim/e-library.git
- Expected owner/repository: PhalKim/e-library
- Deliver actual application source code, tests, Docker configuration, documentation, and governance files.
- Before any push, inspect `git diff`, `git status`, staged files, commit message, and ensure no `.env`, credentials, private keys, database dumps, or personal/member data are included.
- Push only a feature branch and open a PR. Human approval is required before merge.
- In the final report, include the branch name, commit SHA, PR URL, test commands and actual results. If any action could not be completed, state it plainly.
