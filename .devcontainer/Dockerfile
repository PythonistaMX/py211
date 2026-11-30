# Imagen oficial de devcontainers/images (src/python, versión 3.3.4, variante 3.15-trixie),
# fijada por digest. Dependabot (ecosistema docker) propone las actualizaciones.
FROM mcr.microsoft.com/devcontainers/python:3-3.15-trixie@sha256:6e261c4a01a94ab86485a6b9d08083c3e968ea51440c0c24b6efaa771c33312d

ENV DEBIAN_FRONTEND=noninteractive

# Parches de Debian (apt-get upgrade), GitPython corregido (la imagen trae 3.1.60) y
# Google Chrome estable para las demos de Selenium en modo headless (cuaderno 20).
# Se elimina el repositorio de Yarn de la imagen base si su clave no verifica,
# para que apt-get update no falle por ese origen ajeno al curso.
RUN rm -f /etc/apt/sources.list.d/yarn.list /etc/apt/sources.list.d/yarn.list.save \
    && apt-get update \
    && apt-get upgrade -y --no-install-recommends \
    && apt-get install -y --no-install-recommends \
        unzip \
        wget \
        gnupg \
        ca-certificates \
        fonts-liberation \
    && wget -qO /tmp/google-chrome.deb https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb \
    && apt-get install -y --no-install-recommends /tmp/google-chrome.deb \
    && rm -f /tmp/google-chrome.deb \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/* \
    && python -m pip install --no-cache-dir --upgrade pip "GitPython==3.2.1"
