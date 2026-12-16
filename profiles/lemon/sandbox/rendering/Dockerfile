FROM python:3.13-slim-bookworm

LABEL org.opencontainers.image.source="https://github.com/Petri-Hub/pepper"

RUN apt-get update && apt-get install --no-install-recommends -y \
    libgl1 \
    libglib2.0-0 \
    libice6 \
    libopengl0 \
    libsm6 \
    libxkbcommon0 \
    libxrender1 \
    libxi6 \
    libxxf86vm1 \
    libxt6 \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir bpy==5.3.1 \
    && python -c 'import bpy, _cycles; assert bpy.app.version_string == "5.3.1"; assert _cycles.with_openimagedenoise'
