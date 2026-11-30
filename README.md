# Catppuccin Latte for OmegaTube

A soft pink light theme for [OmegaTube](https://github.com/IIyn/omegatube), the native YouTube client for Samsung
TVs, in the [Catppuccin](https://catppuccin.com) Latte palette: a cream page, pastel glass panels, pink focus, and an
immersive home where the focused video fills the screen (with a muted preview after a short rest).

It is also **the reference example of the plugin format**: it uses every key, and this README explains each of them.
Copy it to start your own plugin.

- [Install](#install)
- [How a plugin works](#how-a-plugin-works)
- [Files](#files): [plugin.json](#pluginjson), [strings.json](#stringsjson), [theme.json](#themejson),
  [cards.json](#cardsjson), [rail.json](#railjson), [home.json](#homejson)
- [Images](#images)
- [Try it on a TV](#try-it-on-a-tv), [Publish](#publish), [Get it validated](#get-it-validated)
- [Versions of the format](#versions-of-the-format), [What a plugin cannot change](#what-a-plugin-cannot-change)

## Install

On the TV, open **Settings › Interface**. If the theme is in **Official plugins**, choose it there. Otherwise use
**Add a plugin by its address** with
`https://github.com/IIyn/catppuccin-latte-omegatube-plugin/releases/latest/download/plugin.zip`.

Needs an OmegaTube version with interface plugins (plugin SDK 1.0).

## How a plugin works

A plugin is **data**: JSON files and images in a zip. OmegaTube reads them and builds its own native screens with
them. A plugin never runs code, so it cannot reach the network, your accounts or your history. The worst it can do is
look wrong, and then you remove it.

Everything is optional except `plugin.json`. A missing file or key keeps OmegaTube's default (the built-in Omega
look). A mistake (a wrong type, an image that is not in the package, a number out of range) is written to the app's
log and the default is used, or the number is brought back into its range. Only a broken `plugin.json` makes the
package unusable.

Units: pixels on a 1920 x 1080 screen. Colours: `"#rrggbb"`, `"#rrggbbaa"` (with transparency), or the name of a
theme colour (`"accent"`, see [theme.json](#themejson)).

## Files

```
plugin.json      who it is (required)
strings.json     its texts in each language
theme.json       colours, text sizes, corner radii, panel and button images
cards.json       how video cards look
rail.json        the side menu
home.json        the home layout
images/          the images the JSON files point to
tools/           the scripts that drew the images (not part of the zip)
make-zip.sh      packs plugin.zip
```

### plugin.json

```json
{
  "id": "io.github.iiyn.catppuccin-latte",
  "name": "@name",
  "version": "1.0.0",
  "author": "IIyn",
  "description": "@description",
  "homepage": "https://github.com/IIyn/catppuccin-latte-omegatube-plugin",
  "sdk": "1.0",
  "update": "https://github.com/IIyn/catppuccin-latte-omegatube-plugin/releases/latest/download/plugin.zip"
}
```

| Key | Required | What |
|---|---|---|
| `id` | yes | A reverse domain name in lower case: `io.github.<your login>.<name>`. It names the install folder and must never change once published. |
| `name` | yes | Shown in Settings. Plain text, or `"@key"` to take it from `strings.json`. |
| `version` | yes | `1.0.0`, `1.2`, `2.0.0-beta.1`... |
| `sdk` | yes | The format version the plugin is written for (see [Versions](#versions-of-the-format)). |
| `author`, `description` | no | Shown in Settings. Text or `"@key"`. |
| `homepage` | no | An `https://` page about the plugin. |
| `update` | no | An `https://` address of the latest zip: Settings › Interface › Update downloads it. |
| `preview` | no | A screenshot inside the package (`"images/preview.jpg"`), used for the official list. |

### strings.json

```json
{ "en": { "name": "Catppuccin Latte", "description": "A soft pink light theme..." },
  "fr": { "name": "Catppuccin Latte", "description": "Un thème clair rose tout doux..." } }
```

The texts behind `"@key"` values, by app language (`en`, `fr`, `es`, `cs`, `ru`). A missing language uses `en`,
then the key itself.

### theme.json

The colours, text sizes and surfaces every screen uses.

```json
{
  "colors": { "background": "#eff1f5", "accent": "#ea76cb", "text": "#4c4f69", "icon": "#4c4f69", ... },
  "type": { "title": 34, "body": 24, "small": 19 },
  "radius": { "card": 14, "panel": 28 },
  "surfaces": {
    "panel": { "image": "images/panel.9.png" }, "panelLit": { "image": "images/panel_lit.9.png" },
    "pill": { "image": "images/pill.9.png" }, "pillLit": { "image": "images/pill_lit.9.png" }
  }
}
```

**Colours** (each one is also a name you can use as a colour elsewhere):

| Key | Where | Omega's default |
|---|---|---|
| `background` | the page behind everything | `#000000` |
| `pageTint` | the page below the first home row, when `home.json` asks for it | `#0f121c` |
| `surface`, `surfaceHigh`, `surfaceFocused` | buttons, keyboard keys, selected entries | `#262626`, `#3a3a3a`, `#3a3a3a` |
| `cardInfo`, `cardInfoFocused`, `cardTextFocused` | the text box of `box` cards, resting and focused, and its focused text; also the focused row in Settings | `#1f1f1f`, `#e3e3e3`, `#2a2a2a` |
| `accent` | focus, progress bars, the current section | `#e52d27` |
| `text`, `textDim`, `textMuted` | text, secondary text, faint text | `#f1f1f1`, `#aaaaaa`, `#6f6f6f` |
| `scrim` | the veil behind dialogs | `#000000a6` |
| `panel`, `panelLine` | Settings and Account panels, separators (flat themes) | `#181818`, `#2c2c2c` |
| `success` | confirmations | `#2ba640` |
| `glassButton`, `glassPanel`, `glassHigh` | translucent fills over pictures | translucent grey / white |
| `icon` | the app's icons (they are white images drawn in this colour) | white |
| `iconDim` | receding icons (the other Settings categories) | grey |
| `iconFocused` | icons on a focused element (`cardInfoFocused`) | near black |
| `textFocusedDim` | secondary text on a focused element | dark grey |

A light theme like this one must set `text`, `textDim`, `icon`, `iconDim` and `iconFocused`: the defaults are made
for a dark page.

**type**: text sizes in pixels, `title` (16 to 80), `body` (14 to 60), `small` (12 to 48).
**radius**: `card` and `panel` corner radii (0 to 60), for the parts drawn in code.

**surfaces**: images for the panels (`panel`, focused `panelLit`) and pill buttons (`pill`, focused `pillLit`).
Give all four or none. With them, Settings, Account and dialogs switch to their "glass" variant: no opaque page,
these images instead of flat panels, and the layout unchanged. Without them, flat rounded panels in `panel` /
`surface` colours (Omega).

### cards.json

A card look is one of the app's native card layouts plus its settings. Cards are the most numerous things on screen,
so their layout stays native and fast; a plugin tunes it.

```json
{
  "classic":  { "info": "box", "focusScale": 1.08, "mask": "images/card_mask.png", "boxHeight": 104,
                "boxColor": "cardInfo", "boxFocusedColor": "accent", "textFocusedColor": "#ffffff" },
  "glass":    { "info": "overlay", "mask": "images/card_mask.png", "shadow": "images/card_shadow.9.png",
                "shadowMargin": 36, "shadowDrop": 10, "outline": "images/card_ring.9.png",
                "overlayPanel": "images/card_info.9.png", "overlayTextColor": "text", "preview": true },
  "featured": { "base": "glass", "info": "none", "preview": false },
  "bubble":   { "base": "glass", "focusScale": 1.15 }
}
```

The app uses three looks by name: `classic` (grids: search results, channels, Omega's feeds), `glass` and
`featured`. You can redefine them and add your own (`bubble` here), then use them in `home.json`. A look named like
a built-in one starts from it; a new one starts from `base` (default `classic`). Up to 16 looks.

| Key | What | Range / default |
|---|---|---|
| `info` | `box`: title and details in a box under the thumbnail. `overlay`: focused, a title panel fades in on the thumbnail and the details show under it. `none`: the thumbnail alone | |
| `focusScale` | zoom of the focused card | 1 to 1.2, default 1.1 |
| `mask` | the image whose transparency rounds the thumbnail (stretched to it) | app's `round_mask` |
| `shadow` | a blurred nine-patch under the card, drawn `shadowMargin` px larger on each side and `shadowDrop` px lower; `null` for none | margin 0 to 100, drop 0 to 50 |
| `outline` | a nine-patch ring round the focused card; `null` for none | |
| `preview` | the animated preview plays on the focused card (`overlay` only; the user can switch it off) | false |
| `boxHeight` | `box`: the text box's height | 60 to 200, default 104 |
| `boxColor`, `boxFocusedColor`, `textFocusedColor` | `box`: its colours, resting and focused | `cardInfo`, `cardInfoFocused`, `cardTextFocused` |
| `overlayPanel`, `overlayTextColor` | `overlay`: the focused title's panel image and text colour | app's dark panel, `text` |

The duration / LIVE badge and the watched bar are always drawn by the app.

### rail.json

The side menu (Home, Search, Subscriptions...). Two native kinds:

- `drawer` (Omega): a panel with the icons that widens with the labels while the menu has the focus;
- `overlay` (this theme): folded into one pill with the current section; when focused it opens over the page, over
  a fade, with a `pillLit` surface on the focused entry.

```json
{
  "mode": "overlay", "width": 110, "openWidth": 330, "shift": 25,
  "fade": "images/menu_fade.png", "fadeTail": 150, "chip": "images/menu_chip.9.png",
  "idleOpacity": 0.35, "openOpacity": 0.75, "underlineColor": "accent",
  "icons": { "subscriptions": "images/icons/heart.png" }
}
```

| Key | Mode | What | Range / default |
|---|---|---|---|
| `mode` | | `drawer` or `overlay` | `drawer` |
| `width`, `openWidth` | both | width with icons only, with labels | 60 to 300 (110), up to 700 (330) |
| `shift` | both | distance from the screen edge | 0 to 100; `overlay` 25 |
| `panelColor`, `panelOpenColor` | drawer | the panel, folded / open | `background`, `surface` |
| `currentColor`, `focusedColor` | drawer | the current section's background, idle / focused | `surfaceHigh`, `accent` |
| `focusedTextColor` | drawer | text and icon of the focused entry | `text`, `icon` |
| `fade`, `fadeTail` | overlay | the image behind the open menu, from the screen edge, and how far past the labels it reaches | app's dark fade, 0 to 600 (150) |
| `chip` | overlay | the folded pill's nine-patch | app's dark glass |
| `idleOpacity`, `openOpacity` | overlay | the other entries, folded / open | 0 to 1 (0.25, 0.7) |
| `underlineColor` | overlay | the line under the current section when folded | `accent` |
| `icons` | both | replacement icons by entry: `home`, `search`, `subscriptions`, `history`, `set_account`, `settings`, and the menu sections' `music`, `gaming`, `trending`, `news`, `sports`, `live`, `kids` | |
| `iconSuffix` | both | try the app's icon variant `<key><suffix>` first | none |

Icons are white on transparent (the app draws them in the `icon` colour), 96 x 96 like the app's.

### home.json

```json
{
  "feeds": "rows", "header": false,
  "rows": { "top": 120, "underRail": true, "inset": 75, "card": "bubble", "rowHeight": 374,
            "firstCard": "featured", "firstCardWidth": 317, "firstCardGap": 34, "firstRowHeight": 340,
            "firstRowTop": 500, ... },
  "grid": { "top": 600, "left": 45 },
  "hero": { "leftScrim": "images/hero_left.png", "bottomScrim": "images/hero_bottom.png",
            "titleWidth": 820, "titleSize": 56, "videoPreview": true },
  "tintBelowFirstRow": true,
  "fades": { "left": "images/fade_left.png", "right": "images/fade_right.png", "bottom": "images/fade_bottom.png" }
}
```

| Key | What | Range / default |
|---|---|---|
| `feeds` | `auto`: Home as rows by topic, the other sections as a grid (Omega). `rows`: every section as rows; a section without topics becomes a first row of `rows.flatFeatured` videos, then grid rows | `auto` |
| `header` | the section's name above it | true |
| `rows.top` | where the rows start | 0 to 900 (90) |
| `rows.underRail` | rows span the whole width and slide under the menu (else they start beside it) | false |
| `rows.inset` | x of the focused card | 0 to 300 (30) |
| `rows.card`, `cardWidth`, `cardGap`, `rowHeight` | the rows' card look and sizes | `classic`, 160 to 900 (352), 0 to 120 (30), 100 to 1000 (470) |
| `rows.firstCard`, `firstCardWidth`, `firstCardGap`, `firstRowHeight` | a different first row (sizes default to the other rows') | none |
| `rows.firstRowTop` | how much lower the first row sits while focused (room for the hero text) | 0 to 900 (0) |
| `rows.flatFeatured`, `gridColumns`, `gridCardWidth`, `gridGap`, `gridRowHeight`, `gridTitledRowHeight` | `feeds: rows`, sections without topics: videos in the first row, then columns, card width, gap and row heights of the grid rows | 0 to 50 (10), 1 to 10 (5), 120 to 900 (330), 0 to 120 (30), 100 to 1000 (300, 360) |
| `grid.top`, `grid.left` | grid sections' position (`left` -1: beside the menu) | 0 to 1000 (110), -1 to 600 (-1) |
| `hero` | the backdrop behind the first row: the focused video's picture, title and details, then a muted video preview after a rest. Leave it out for no hero. `leftScrim` / `bottomScrim`: full-screen fades over the picture; `titleWidth` (200 to 1800, 768), `titleSize` (20 to 120, 59), `videoPreview` (true; the user can switch it off) | none |
| `tintBelowFirstRow` | below the first row, the page takes `pageTint` (hero homes) | false |
| `fades.left`, `right`, `bottom` | fades over the screen edges and under the first row while the hero shows | none |

## Images

- **A file of the package**: `"images/x.png"` (`.png`, `.jpg`, `.jpeg` or `.webp`), path relative to the package
  root. Or **one of the app's images** by name without extension (`"round_mask"`).
- **Nine-patches** end in `.9.png`: a 1 px border marks the stretchable middle (top and left edges) and the content
  area (bottom and right). The app draws them at any size and the corners stay sharp. Use them for anything with
  rounded corners: Tizen 5.5 TVs cannot round corners, blur or draw shadows, so those are baked into images.
- **White images, coloured by the app**: the menu icons are drawn in the `icon` colour.
- **Fades** are images with the gradient in their transparency, stretched to the screen: keep them small along the
  direction that does not change (`hero_left.png` is 480 x 16).
- `tools/make_images.py` draws every image of this theme from the palette (numpy and Pillow), and
  `tools/render_icons.sh` renders the heart icon from `tools/heart.svg` (rsvg-convert). Change the colours at the top
  of the script and run it again.

## Try it on a TV

**The quick way, with a dev build of OmegaTube** (you build the app yourself, see
[Development](https://github.com/IIyn/omegatube#development)): your plugin shows up in the official list and installs
in one click, and every change becomes an update.

1. Put your plugin folder next to the `omegatube` clone and start the dev server from there:
   ```sh
   omegatube/tools/plugin-index/serve_dev.py catppuccin-latte-omegatube-plugin --host 192.168.1.17
   ```
   `--host` is your computer's address on the local network (`10.0.2.2` for the Tizen TV emulator). It packs the
   plugin itself: no need to run `make-zip.sh`.
2. Build and install OmegaTube with the address it prints:
   ```sh
   cd omegatube
   OMEGA_DEV_PLUGINS=http://192.168.1.17:8767/index.json OMEGA_DEV_LOG=192.168.1.17:5555 scripts/build-app.sh
   TV_IP=192.168.1.x scripts/deploy.sh
   ```
   `OMEGA_DEV_LOG` is optional: with `scripts/serve-test-media.sh` running, it shows the app's log, including what it
   found wrong in your files.
3. On the TV: Settings › Interface › Official plugins › "Catppuccin Latte (dev)" › Install.
4. Edit the files, leave Interface and open it again: the plugin offers "Update". Install it to see the change.

**With the OmegaTube app you already have** (no build):

1. Pack: `./make-zip.sh` (writes `plugin.zip`).
2. Serve the folder from your computer: `python3 -m http.server 8000`.
3. On the TV: Settings › Interface › Add a plugin by its address: `http://<your computer's IP>:8000/plugin.zip`
   (`http://10.0.2.2:8000/plugin.zip` from the Tizen TV emulator). Plain `http://` is accepted for local network
   addresses only; anywhere else, `https://`.

Installing the same `id` again replaces it and applies it right away. Mistakes in the files are listed in the app's
log, one line per key, when the plugin is installed.

## Publish

1. Bump `version` in `plugin.json`.
2. Commit, tag and push: `git tag v1.0.1 && git push --tags`.
3. The `release` workflow (`.github/workflows/release.yml`) checks that the tag matches `plugin.json` and attaches
   `plugin.zip` to the release.

People who installed it by address get the new version with Settings › Interface › Update (it downloads `update`).

## Get it validated

Validated plugins are listed in the app and on [the official plugins page](https://iiyn.github.io/omegatube/plugins/),
and install without a warning. Fill in a
[Plugin validation request](https://github.com/IIyn/omegatube/issues/new?template=plugin-validation.yml) on
OmegaTube with the release's `plugin.zip` link (`.../releases/download/v1.0.0/plugin.zip`, not `latest`), your
repository, a screenshot and the TVs you tried it on. A validation covers that exact file; each new version is
validated again.

## Versions of the format

`sdk` is `major.minor`. An app loads a plugin with the same major version and a minor version up to its own.

- **1.0**: the first format, everything described here.

New versions only add keys with defaults, so a plugin keeps working as OmegaTube changes; new sections and screens
show up in your theme's colours. Write the lowest `sdk` that has the keys you use.

## What a plugin cannot change

- **The player**: it keeps OmegaTube's dark look over the video, with your `accent`. Themeable player controls are
  planned.
- **Layouts other than cards, the menu and the home**: Settings, Account, Search and dialogs keep their layout and
  take your colours and surfaces.
- **Fonts**: not yet.
- **Behaviour**: what is shown, in which order, and what the keys do.

## Credits

Colours from [Catppuccin](https://github.com/catppuccin/catppuccin) (MIT). Heart icon from Material Icons
(Apache 2.0).
