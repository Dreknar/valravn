#!/usr/bin/env bash
# Nightly backup of the realms
set -euo pipefail

readonly BACKUP_DIR="/srv/backup"
export RETENTION_DAYS=14
target_host="${1:-muninn}"
declare -a realms=(asgard midgard helheim)

log_line() {
  local message="$1"
  printf '%s %s\n' "$(date +%F)" "$message" >&2
}

for realm in "${realms[@]}"; do
  if [[ ! -d "$BACKUP_DIR/$realm" ]]; then
    mkdir -p "$BACKUP_DIR/$realm" || exit 1
  fi
  rsync -az --delete "$target_host:/data/$realm/" "$BACKUP_DIR/$realm/"
  log_line "synced $realm, code $?"
done

find "$BACKUP_DIR" -mtime +$((RETENTION_DAYS * 2)) -delete | tee /tmp/prune.log
