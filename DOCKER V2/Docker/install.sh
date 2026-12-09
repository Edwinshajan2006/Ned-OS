#!/usr/bin/env bash
set -euo pipefail

UUID="radial-dock@ned"
SCHEMA_ID="org.gnome.shell.extensions.radial-dock"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
DEST="${HOME}/.local/share/gnome-shell/extensions/${UUID}"
SCHEMA_DIR="${SCRIPT_DIR}/schemas"

for command in glib-compile-schemas; do
    if ! command -v "$command" >/dev/null 2>&1; then
        printf 'Error: required command not found: %s\n' "$command" >&2
        exit 1
    fi
done

for file in extension.js metadata.json "${SCHEMA_ID}.gschema.xml"; do
    if [[ ! -f "${SCRIPT_DIR}/${file}" && ! -f "${SCHEMA_DIR}/${file}" ]]; then
        printf 'Error: required package file is missing: %s\n' "$file" >&2
        exit 1
    fi
done

if [[ ! -f "${SCHEMA_DIR}/${SCHEMA_ID}.gschema.xml" ]]; then
    printf 'Error: settings schema not found in %s\n' "$SCHEMA_DIR" >&2
    exit 1
fi

mkdir -p "$DEST/schemas"
install -m 0644 "${SCRIPT_DIR}/extension.js" "$DEST/extension.js"
install -m 0644 "${SCRIPT_DIR}/metadata.json" "$DEST/metadata.json"
install -m 0644 "${SCHEMA_DIR}/${SCHEMA_ID}.gschema.xml" "$DEST/schemas/${SCHEMA_ID}.gschema.xml"
glib-compile-schemas "$DEST/schemas"

printf 'Installed Radial Dock to %s\n' "$DEST"
printf 'Log out and back in (required on Wayland), then run:\n'
printf '  gnome-extensions enable %s\n' "$UUID"
printf 'Toggle the dock with Super+D.\n'
