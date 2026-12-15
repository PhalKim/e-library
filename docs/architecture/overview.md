# Architecture

The e-Library is a server-rendered Django application backed by one SQLite database. It runs as a single Gunicorn container behind the host's reverse proxy at `e-library.phalkim.site`.

```
Browser ─▶ Cloudflare (if approved) ─▶ host reverse proxy (TLS) ─▶ 127.0.0.1:8000 Gunicorn ─▶ Django
                                                                                     ├─ SQLite  (volume: library_data → /app/data)
                                                                                     └─ media   (volume: library_media → /app/media)
```

## Technology

| Layer | Choice | Notes |
| --- | --- | --- |
| UI | Django templates, Bootstrap 5.3, Bootstrap Icons, vanilla JavaScript | Bootstrap and icons load from jsDelivr with Subresource Integrity hashes. |
| Backend | Python 3.12, Django 5.2 | Django REST Framework is installed but not used until an API is justified. |
| Database | SQLite through the Django ORM | WAL mode, `IMMEDIATE` transactions, 20 s busy timeout. |
| Static files | WhiteNoise | Hashed, compressed files with long cache lifetimes; no extra web server needed. |
| Runtime | Docker, Gunicorn (3 sync workers) | Non-root user; port bound to loopback only. |

## Folder structure

```
config/            settings (environment-driven), URLs, WSGI/ASGI, test settings
apps/
  core/            shared pieces: health check, error handlers, form rendering, context processors
  accounts/        custom User model with roles, sign-in/out, profile, password change
  dashboard/       role-aware home page
  members/ books/ authors/ publishers/ categories/ inventory/
  circulation/ reservations/ fines/ notifications/ reports/ audit_logs/
                   planned apps (empty until their phase)
templates/         base layouts, components, authentication, dashboard, errors
static/            css/tokens.css (design tokens), css/app.css, js/app.js
tests/             unit/, integration/, security/
docs/              architecture, database, deployment, user guides
```

## App responsibilities

| App | Phase | Owns |
| --- | --- | --- |
| core | 1 | Health check, error pages, shared form renderer, site context. Later: shared model mixins and policy helpers. |
| accounts | 1 | `User` (custom from the first migration) with `role`: Administrator, Librarian, Member. Authentication views. |
| dashboard | 1 | Home page. Later: role-specific summaries fed by `reports`. |
| members | 2 | `MembershipType` (loan limit, loan period, fine policy, hold days) and `Member` (library patron, optional link to a `User`). |
| authors, publishers, categories | 2 | Reference data for the catalog. |
| books | 2 | `Book`: the bibliographic record (title, ISBN, authors, categories, publisher). |
| inventory | 2 | `Shelf` and `BookCopy`: each physical copy with a unique barcode and a status. |
| circulation | 3 | `Loan`: checkout, due date, renewal, return. Business rules live in `services.py`, not views. |
| reservations | 3 | `Reservation` queue per book with deterministic order and hold expiry. |
| fines | 3 | `Fine` and `Payment` with idempotent charging and payment recording. |
| notifications | 3 | Due-soon, overdue, and hold-ready messages. |
| reports | 4 | Read-only queries for the dashboard and exports. |
| audit_logs | 4 | Append-only `AuditLog` of staff actions. |

## Roles and access

- **Administrator**: everything, including account and role management. `createsuperuser` assigns this role automatically.
- **Librarian**: runs the library (catalog, members, circulation, fines) from Phase 2 on.
- **Member**: signs in to see their own loans, holds, and fines.

Administration (the Django admin) opens only for the Administrator role and superusers: `User.save()` sets `is_staff` from the role, so the two cannot drift apart. Every permission check happens on the server; templates only hide links. `User.is_library_staff` (Administrator or Librarian) is the check later librarian screens will build on. Usernames are unique regardless of letter case.

## Database design

The planned schema and its integrity rules are in [docs/database/erd.md](../database/erd.md).

## SQLite concurrency limits

SQLite allows many readers but **only one writer at a time**, for the whole database. The settings make that safe for a modest single-server library:

- `transaction_mode: IMMEDIATE` makes every `transaction.atomic()` block take the write lock when it starts. A second writer waits up to 20 seconds instead of failing halfway with "database is locked".
- WAL journal mode lets pages keep loading while a checkout or payment is writing. SQLite's default `synchronous=FULL` stays on, so a committed loan or payment survives a power loss.
- `select_for_update()` does nothing on SQLite. Correctness comes from the write lock above plus database constraints, such as the planned partial unique index that allows only one open loan per copy.

This suits one library with a handful of staff desks. It does not suit several app servers sharing one database file, a network file system, or sustained heavy writes. If those appear, plan a move to PostgreSQL (which needs approval under `AGENTS.md`).

## Phase 1 risks and follow-ups

- Sign-in has no rate limiting yet. Add throttling (for example `django-axes`) before public launch.
- No Content Security Policy header yet; templates already avoid inline scripts so one can be added.
- HSTS is off until HTTPS is verified end to end; `check --deploy` reports this as its one remaining warning.
- Self-service password reset by email needs an email provider; until then librarians reset passwords.
- Database and media backups are manual (see the README) and not yet scheduled or tested for restore (Phase 6).
