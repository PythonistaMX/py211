FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

ENV DEBIAN_FRONTEND=noninteractive

# Xvfb (servidor X virtual) y Google Chrome estable para las demos de Selenium.
# Se elimina el repositorio de Yarn de la imagen base si su clave no verifica,
# para que apt-get update no falle por ese origen ajeno al curso.
RUN rm -f /etc/apt/sources.list.d/yarn.list /etc/apt/sources.list.d/yarn.list.save \
    && apt-get update \
    && apt-get install -y --no-install-recommends \
        xvfb \
        xauth \
        x11-utils \
        unzip \
        wget \
        gnupg \
        ca-certificates \
        fonts-liberation \
    && wget -qO /tmp/google-chrome.deb https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb \
    && apt-get install -y --no-install-recommends /tmp/google-chrome.deb \
    && rm -f /tmp/google-chrome.deb \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

ENV DISPLAY=:42
