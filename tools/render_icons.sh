#!/usr/bin/env bash
# Renders the menu icons of this plugin (white on transparent, 96x96 like the app's) into images/icons/.
# The app tints them with the theme's "icon" colour. Needs rsvg-convert (librsvg).
set -euo pipefail
cd "$(dirname "$0")"
rsvg-convert -w 96 -h 96 heart.svg -o ../images/icons/heart.png
echo "wrote images/icons/heart.png"
