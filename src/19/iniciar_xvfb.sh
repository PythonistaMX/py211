#!/bin/sh
# Arranca un Xvfb en el display :42 si aún no está en marcha.
# Usa las mismas opciones que src/19/xvfb.service (equivalente sin systemd).
set -eu

DISPLAY_NUM="${DISPLAY_NUM:-42}"
SOCKET="/tmp/.X11-unix/X${DISPLAY_NUM}"
LOG="${XVFB_LOG:-/tmp/xvfb-${DISPLAY_NUM}.log}"

if [ -S "$SOCKET" ]; then
  echo "Xvfb ya está en marcha en :${DISPLAY_NUM}"
  exit 0
fi

mkdir -p /tmp/.X11-unix
chmod 1777 /tmp/.X11-unix 2>/dev/null || true

Xvfb ":${DISPLAY_NUM}" -screen 0 1920x1080x24 -ac +extension GLX +render -noreset >"$LOG" 2>&1 &
pid=$!

i=0
while [ "$i" -lt 50 ]; do
  if [ -S "$SOCKET" ]; then
    echo "Xvfb iniciado en :${DISPLAY_NUM} (pid ${pid})"
    exit 0
  fi
  if ! kill -0 "$pid" 2>/dev/null; then
    echo "Xvfb terminó antes de quedar listo. Registro en ${LOG}:" >&2
    tail -n 50 "$LOG" >&2 || true
    exit 1
  fi
  i=$((i + 1))
  sleep 0.1
done

echo "Se agotó el tiempo de espera al arrancar Xvfb. Registro en ${LOG}:" >&2
tail -n 50 "$LOG" >&2 || true
exit 1
