# Pinned by digest (multi-arch index for python:3.11-slim, read from Docker Hub
# 2026-12-12; tag last updated 2026-11-28). To refresh: read the tag's index digest
# from the registry, replace it here, and rebuild.
FROM python:3.11-slim@sha256:7032841967d07aa3353905945dc186901c89b6b319c61425f4439f677a4a8a34 AS base

WORKDIR /app

# Vendored packages first (they change less often than app code). Install order
# matters: cinderhaven-store-universe is the canonical-universe SSOT that the
# household panel depends on, so it goes in before the panel.
COPY packages/ /app/packages/
RUN pip install --no-cache-dir /app/packages/lailara-palette/ \
 && pip install --no-cache-dir /app/packages/cinderhaven-store-universe/ \
 && pip install --no-cache-dir /app/packages/cinderhaven-household-panel/

# Install app dependencies (the local packages above already satisfy their pins).
COPY pyproject.toml /app/
RUN pip install --no-cache-dir .

# Copy application code
COPY app/ /app/app/
COPY assets/ /app/assets/
COPY wsgi.py /app/

# Run as a non-root user (same pattern as Decompose). The app writes nothing to
# disk: the panel is cached in memory, and gunicorn's worker tmp files use /tmp.
RUN useradd --create-home --uid 10001 appuser
USER appuser

EXPOSE 8050

# No DATABASE_URL — Leaky Bucket has no database. Each gunicorn worker warms its own
# in-process panel copy at boot, then serves everything from cache.
CMD ["gunicorn", "wsgi:server", "--bind", "0.0.0.0:8050", "--workers", "2", "--timeout", "120"]
