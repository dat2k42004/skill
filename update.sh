#!/usr/bin/env bash
# Fill the values below. See HUONG-DAN-SU-DUNG.md
PROJECT=''
AGENTS=''
MODE=''

set -euo pipefail
if (( $# )); then echo 'Edit the settings above and run without arguments.' >&2; exit 2; fi
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 "$root/tools/project.py" configured-update "PROJECT=$PROJECT" "AGENTS=$AGENTS" "MODE=$MODE"
