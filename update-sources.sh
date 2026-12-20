#!/bin/sh -eu
# Обновить python3-module-pyedbglib до новейшего тега upstream (теги без префикса).
# Подробности: ../update-upstream-git.sh и README-AFALINA.md.
# Запуск: ./update-sources.sh [-c]   (-c: ещё сборка и выкладка)
G="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
exec "$G/../update-upstream-git.sh" -d "$G" -p "" "$@"
