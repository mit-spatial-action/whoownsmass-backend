FROM ghcr.io/astral-sh/uv:bookworm-slim

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
        gdal-bin \
        libgeos-c1v5 \
        libproj25 \
        proj-data \
    && rm -rf /var/lib/apt/lists/*

COPY .python-version pyproject.toml uv.lock ./
RUN uv sync --locked --no-install-project --no-dev

COPY . .

ENV PATH="/app/.venv/bin:$PATH"

RUN python -c "from django.contrib.gis.gdal import gdal_version; \
from django.contrib.gis.geos import geos_version; \
print('GDAL', gdal_version(), 'GEOS', geos_version())"

RUN chmod +x entrypoint.sh

EXPOSE 8000

ENTRYPOINT ["./entrypoint.sh"]
CMD ["gunicorn", "whoownsmass.wsgi:application", \
     "--bind", "0.0.0.0:8000", \
     "--workers", "3", \
     "--access-logfile", "-", "--error-logfile", "-"]