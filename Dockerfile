FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DJANGO_SETTINGS_MODULE=config.settings \
    DJANGO_SQLITE_PATH=/app/data/db.sqlite3 \
    DJANGO_MEDIA_ROOT=/app/media

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Collect static files at build time; the throwaway key never reaches runtime.
# The app user can read static files but only write to data and media.
RUN DJANGO_SECRET_KEY=collectstatic-only python manage.py collectstatic --noinput \
    && useradd --create-home --uid 1000 appuser \
    && chown -R root:appuser /app/staticfiles \
    && mkdir -p /app/data /app/media \
    && chown -R appuser:appuser /app/data /app/media

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD python -c "import os, urllib.request; host = os.environ.get('DJANGO_ALLOWED_HOSTS', 'localhost').split(',')[0].strip(); urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8000/healthz/', headers={'Host': host}), timeout=4)"

# Migrations are not run automatically: back up the database first, then run
# `docker compose exec web python manage.py migrate` (see README).
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3", "--access-logfile", "-"]
