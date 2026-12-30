#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PROJECT_ROOT="$PWD"
export SIMULATE=true NO_DEVICE=true PLATFORM=unknown
export IS_WIFI_ENABLED=false IS_I2C_ENABLED=false IS_USB_I2C_ENABLED=false
unset PFC_START_COORDINATOR
export STORAGE_LOCATION="${STORAGE_LOCATION:-$PWD/.pfc-local/test}"
exec "${PFC_PYTHON:-$PWD/.venv/bin/python}" -m pytest "$@"
