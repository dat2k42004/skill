#!/usr/bin/env bash
# Fill the values below. See HUONG-DAN-SU-DUNG.md
PROJECT=''
AGENTS=''
SKILL_GROUPS=''
DEV=''
ROUTING=''
MEMORY=''
CONTEXT=''
RECONFIGURE=''
MODE=''

set -euo pipefail
if (( $# )); then echo 'Edit the settings above and run without arguments.' >&2; exit 2; fi
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
exec python3 "$root/tools/project.py" configured-install "PROJECT=$PROJECT" "AGENTS=$AGENTS" "SKILL_GROUPS=$SKILL_GROUPS" "DEV=$DEV" "ROUTING=$ROUTING" "MEMORY=$MEMORY" "CONTEXT=$CONTEXT" "RECONFIGURE=$RECONFIGURE" "MODE=$MODE"
