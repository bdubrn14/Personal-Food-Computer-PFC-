#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PROJECT_ROOT="$PWD"
export STORAGE_LOCATION="${STORAGE_LOCATION:-$PWD/.pfc-local}"
export NO_DEVICE=false SIMULATE=true PLATFORM=unknown
export IS_WIFI_ENABLED=false IS_I2C_ENABLED=false IS_USB_I2C_ENABLED=false
export PFC_DEBUG=true DEFAULT_I2C_BUS=none
port=8000
while (( $# )); do
  case "$1" in
    --simulate) shift ;;
    --no-device) export NO_DEVICE=true; shift ;;
    --port) port="${2:?--port requires a value}"; shift 2 ;;
    *) echo "Unsupported argument $1 (simulation only)." >&2; exit 2 ;;
  esac
done
if [[ ! "$port" =~ ^[0-9]+$ ]] || ((port<1024 || port>65535)); then
  echo "Invalid local port (1024–65535 required)" >&2; exit 2
fi
python_bin="${PFC_PYTHON:-$PWD/.venv/bin/python}"
test -x "$python_bin" || { echo "Create .venv and install requirements.txt first." >&2; exit 1; }
mkdir -p "$STORAGE_LOCATION/db" "$STORAGE_LOCATION/config" "$STORAGE_LOCATION/images/stored"
umask 077
if [[ ! -f "$STORAGE_LOCATION/secret-key" ]]; then
  "$python_bin" -c 'import secrets; print(secrets.token_urlsafe(48))' > "$STORAGE_LOCATION/secret-key"
fi
export PFC_SECRET_KEY="$(cat "$STORAGE_LOCATION/secret-key")"
unset PFC_START_COORDINATOR
"$python_bin" manage.py migrate --noinput
if [[ "$NO_DEVICE" != true ]]; then export PFC_START_COORDINATOR=true; fi
exec "$python_bin" manage.py runserver "127.0.0.1:$port" --noreload
