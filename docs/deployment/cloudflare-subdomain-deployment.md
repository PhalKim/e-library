# Deployment Plan — `e-library.phalkim.site`

This is a deployment runbook template, not evidence that DNS or hosting is already configured. Confirm the real server and Cloudflare state before applying any changes.

## 1. Target topology

Visitor → Cloudflare DNS/proxy → HTTPS reverse proxy on origin → Gunicorn/Django container → persistent SQLite database and media storage.

- Public hostname: `e-library.phalkim.site`
- Application container should not be directly exposed to the internet.
- Bind the app to localhost or a private Docker network behind the reverse proxy.
- Use a production WSGI server such as Gunicorn; Django `runserver` is for development only.
- Keep SQLite database and uploaded media on persistent storage outside the disposable container layer.

## 2. Information Amp must verify first

Do not guess any of these:
- Origin VPS/server public IP and operating system.
- SSH access and deployment user permissions.
- Whether Docker and Docker Compose are installed.
- Existing reverse proxy (Nginx, Apache, Caddy, Traefik) and occupied ports.
- Whether `phalkim.site` is already managed in the intended Cloudflare account.
- Existing DNS records for `e-library`.
- Cloudflare proxy status and SSL/TLS mode.
- Firewall/security group rules.
- Existing applications and deployment conventions on the host.
- Backup storage and restore procedure.

If Amp cannot inspect a resource, request the needed non-secret information. Never ask for API tokens, passwords, private keys, or secret values in chat.

## 3. Cloudflare DNS plan

After confirming the correct origin IP and Cloudflare zone:
1. Open Cloudflare Dashboard → select `phalkim.site` → DNS → Records.
2. Check whether `e-library` already exists. Do not overwrite an existing record without understanding its purpose.
3. If no record exists and the user approves, create:
   - Type: `A`
   - Name: `e-library`
   - IPv4 address: verified origin server public IPv4
   - Proxy status: choose DNS-only or Proxied based on the verified origin/TLS/security design; explain the choice first.
4. If the origin uses IPv6 and is correctly configured, consider an `AAAA` record only after verification.
5. Verify DNS resolution after the approved change.

Do not invent an IP address. Do not expose the origin IP in public documentation unnecessarily.

## 4. Reverse proxy and application

Configure the existing reverse proxy to route `e-library.phalkim.site` to the app's private/loopback listener. Prefer an existing host-wide proxy rather than starting a second service that conflicts on ports 80/443.

Production requirements:
- Gunicorn or another approved production WSGI server.
- `DEBUG=False`.
- `ALLOWED_HOSTS` includes `e-library.phalkim.site`.
- `CSRF_TRUSTED_ORIGINS` includes `https://e-library.phalkim.site`.
- `SECURE_SSL_REDIRECT=True` when HTTPS is correctly terminated.
- Secure session and CSRF cookies.
- Correct proxy HTTPS headers, configured only for the trusted proxy. The proxy must overwrite (not append to or pass through) `X-Forwarded-Proto` before setting `DJANGO_TRUST_PROXY_SSL_HEADER=True`.
- Static files collected and served using an approved static-file strategy.
- Media uploads stored persistently and protected from executable content.
- Health check, structured logs, and restart policy.
- No public exposure of SQLite, media storage internals, or Django development server.

## 5. TLS / Cloudflare

Choose and document one compatible TLS design after inspecting the current setup:
- Cloudflare proxy with Full (strict) and a valid origin certificate; or
- DNS-only with a valid publicly trusted certificate at the origin.

Do not use Flexible mode for a production Django application. Do not change the zone-wide SSL/TLS mode without approval because it can affect other subdomains.

If using Cloudflare Origin CA, understand that the origin certificate is intended for traffic proxied through Cloudflare and is not a browser-trusted certificate for direct DNS-only access. Protect private keys and install them only on the origin host.

## 6. Django environment

Set production environment variables through the host's protected secret mechanism:
- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG=False`
- `DJANGO_ALLOWED_HOSTS=e-library.phalkim.site`
- `DJANGO_CSRF_TRUSTED_ORIGINS=https://e-library.phalkim.site`

Never commit `.env`. Keep `.env.example` limited to variable names and safe placeholders.

## 7. SQLite and backups

- Persist the SQLite file on a durable host volume.
- Ensure the app user has least-privilege read/write access.
- Do not store the database in a container's ephemeral writable layer.
- Use a consistent SQLite backup method (for example SQLite Online Backup API / `sqlite3 .backup`) rather than copying a live database file blindly.
- Back up uploaded media with the database and document retention.
- Test restoring into a separate non-production location.
- Monitor disk capacity and database growth.
- Assess write concurrency; SQLite is intended for modest single-instance workloads. Re-evaluate database choice if concurrent writes or scale exceed its suitability, but do not migrate without approval.

## 8. Deployment sequence (approval required)

1. Inventory host, DNS, proxy, TLS, firewall, and current application state.
2. Create a deployment issue and approved change plan.
3. Back up current application configuration and any existing data affected.
4. Build and test the production image in a non-production environment.
5. Validate Django production settings and static/media behavior.
6. Obtain explicit approval for DNS, firewall, proxy, TLS, and production changes.
7. Apply the approved changes in a controlled window.
8. Run migrations only after a verified database backup and explicit approval.
9. Verify HTTPS, login, permissions, book search, circulation, uploads, logs, and health checks.
10. Verify backup and restore procedure.
11. Document deployment commit, image/version, configuration changes, and rollback.

## 9. Rollback

Prepare a tested rollback before deployment:
- Restore previous reverse-proxy configuration.
- Restore prior application image/version.
- Revert DNS only if the approved change requires it and the previous record is documented.
- Restore database/media backups only under an approved recovery plan.
- Never assume reversing a migration restores deleted data.

## 10. Post-deployment verification

- `https://e-library.phalkim.site` resolves and loads.
- Valid TLS certificate and no mixed content.
- Django production checks pass.
- Static assets and book cover uploads work.
- Authentication and role permissions work.
- Borrow/return transaction tests pass.
- Logs contain no secrets or personal data beyond operational need.
- SQLite and media persist across container recreation.
- Backup and restore are verified.
