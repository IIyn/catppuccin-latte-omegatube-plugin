#!/usr/bin/env bash
# Packs the plugin as OmegaTube installs it: plugin.zip with the JSON files and images/ at its root.
set -euo pipefail
cd "$(dirname "$0")"
rm -f plugin.zip
zip -qrX plugin.zip plugin.json strings.json theme.json cards.json rail.json home.json images
echo "plugin.zip: $(wc -c < plugin.zip) bytes, sha256 $(sha256sum plugin.zip | cut -d' ' -f1)"
