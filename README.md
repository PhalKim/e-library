# e-Library: Library Management System

A server-rendered library management system built with Django, SQLite, and Bootstrap 5, governed by the Amp multi-agent workflow in `AGENTS.md`.

**Status: Phase 1 (foundation).** Sign-in, roles, the dashboard shell, the design system, and the production Docker image work today. The catalog, circulation, reservations, and fines arrive in later phases (see [Project phases](#project-phases)).

## Technology
- Frontend: HTML5, CSS3, vanilla JavaScript, Bootstrap 5, Bootstrap Icons
- Backend: Python 3.12, Django 5.2; Django REST Framework only when justified
- Database: SQLite via the Django ORM
- Runtime: Docker, Gunicorn, WhiteNoise, behind the host's reverse proxy
- Public hostname target: `e-library.phalkim.site`

## Local development

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env            # DJANGO_DEBUG=True for local work
set -a && . ./.env && set +a    # load the variables into this shell
python manage.py migrate
python manage.py createsuperuser   # gets the Administrator role
python manage.py runserver
```

Open http://localhost:8000 and sign in. Create librarian and member accounts in Administration.

## Tests

```bash
python manage.py test --settings=config.settings_test
```

The suite covers roles, sign-in and sign-out, password change, admin access, the health check, error pages, CSRF, security headers, the HTTPS redirect, and production settings defaults.

## Docker

```bash
cp .env.example .env    # set a real DJANGO_SECRET_KEY; on a server also set DJANGO_DEBUG=False and the production values in the file
docker compose build
docker compose up -d
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

The container runs Gunicorn as a non-root user and listens on `127.0.0.1:8000` only. SQLite lives on the `library_data` volume and uploads on `library_media`, so both survive container rebuilds. Migrations never run automatically: back up the database first, then run `migrate`.

**Production must run with `DJANGO_DEBUG=False`.** The example file enables debug mode for local work only.

### Back up and restore SQLite

Copying the live database file is unsafe in WAL mode. Use SQLite's online backup instead, then copy the backup and the media volume off the server:

```bash
docker compose exec web python -c "import sqlite3; src = sqlite3.connect('/app/data/db.sqlite3'); dst = sqlite3.connect('/app/data/backup.sqlite3'); src.backup(dst); dst.close()"
docker compose cp web:/app/data/backup.sqlite3 ./backup-$(date +%F).sqlite3
docker compose cp web:/app/media ./media-$(date +%F)
```

To restore, stop the app, copy the backup over the database, and start it again:

```bash
docker compose stop web
docker compose cp ./backup-YYYY-MM-DD.sqlite3 web:/app/data/db.sqlite3
docker compose start web
```

Practice a restore on a non-production copy before relying on it.

With `DJANGO_DEBUG=False`, plain HTTP redirects to HTTPS, so test production mode through the reverse proxy (or set `DJANGO_SECURE_SSL_REDIRECT=False` and `DJANGO_SECURE_COOKIES=False` for a local check only).

## Documentation
- [Architecture, app boundaries, SQLite concurrency limits](docs/architecture/overview.md)
- [Entity relationships and integrity rules](docs/database/erd.md)
- [Design system and contrast checks](docs/architecture/design-system.md)
- [Deployment runbook for e-library.phalkim.site](docs/deployment/cloudflare-subdomain-deployment.md)

## Project phases
1. Foundation: architecture, Django configuration, SQLite, Docker, base UI, authentication. **(this phase)**
2. Core catalog: books, copies, authors, publishers, categories, members, inventory.
3. Operations: borrowing, returning, reservations, fines, notifications.
4. Dashboard, reporting, audit logs.
5. Testing, security, database and performance reviews.
6. Deployment, backup/restore, documentation.

## Production deployment warning
Do not deploy merely because the hostname is listed here. The origin IP, server access, Cloudflare zone, DNS record, reverse proxy, TLS mode, firewall, and hosting topology must be verified first. No production change is authorized yet. See the deployment runbook.

## Governance
Read `AGENTS.md`, `DATABASE_RULES.md`, and `PR_TEMPLATE.md`. Never merge automatically. Human approval is required for production deployment and DNS changes.
