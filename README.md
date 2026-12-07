# Basalt

A quiet, monochrome palette family for [Spotifast](https://spotifast.rocks). Five variations on a gray theme: cool matte surfaces, white type, no color competing with cover art.

![Basalt palettes](preview.svg)

Basalt is built on a simple idea: the interface should recede, the music should not. Every variant uses the same structure — a darker sidebar and player bar, raised gray surfaces for controls, a single white accent for progress and active states — and changes only the temperature and depth of the grays.

## Variants

| Theme | Character | `window` | `surface` | `accent` |
| --- | --- | --- | --- | --- |
| **Basalt Slate** | Neutral reference. Balanced, neither warm nor cool. | `#1C1C1E` | `#2A2A2C` | `#F2F2F7` |
| **Basalt Umber** | Warm grays with a sand/brown undertone. | `#1E1B18` | `#2C2723` | `#F5F0EB` |
| **Basalt Glacier** | Cool blue-gray, the most "system" of the set. | `#1A1D21` | `#262A30` | `#EFF3F8` |
| **Basalt Onyx** | The darkest and most contrasted; lights-off. | `#151517` | `#232326` | `#F2F2F7` |
| **Basalt Porcelain** | Lighter charcoal, softer separation, less void. | `#26262A` | `#34343A` | `#F2F2F7` |

Start with **Basalt Slate** if unsure. All five are dark palettes (`"base": "dark"`), so they appear in the dark list only.

## Install

Custom themes live in the `themes` folder next to Spotifast's `settings.json`.

| Platform | Folder |
| --- | --- |
| **Windows** (installed) | `%APPDATA%\paolino\spotifast\config\themes` |
| **Windows** (portable ZIP) | `spotifast-data\config\themes` next to `spotifast.exe` |
| **macOS** | `~/Library/Application Support/me.paolino.spotifast/themes` |
| **Linux** | `~/.config/spotifast/themes` (or `$XDG_CONFIG_HOME/spotifast/themes`) |
| **Linux** (Flatpak) | `~/.var/app/rocks.spotifast.Spotifast/config/spotifast/themes` |

1. Copy the `.json` files you want into that folder. Subfolders are not read; use plain files.
2. Refresh the list:
   - **Windows:** `"%LOCALAPPDATA%\Programs\Spotifast\spotifast.exe" reload-themes`
   - **macOS:** `/Applications/Spotifast.app/Contents/MacOS/spotifast reload-themes`
   - **Linux:** nothing to do — Spotifast watches the folder. You can still run `spotifast reload-themes` manually.
   The command talks to the running app, updates the palette list without interrupting playback, and does not start a closed app.
3. Open **Settings → Appearance → Theme** and pick **Basalt Slate** (or another variant). The name shown is the filename without `.json`.

### Fixed colors

By default Spotifast tints pages and the player bar from the album art. For the palette to look identical on every page, turn off **Colour from album art** in Settings. With it on, Basalt still supplies every other color and only the page tint follows the cover.

### Follow system

Basalt is dark-only. Under **Settings → Appearance → Theme → Follow system**, the variants appear in **Dark mode theme**, and the light side keeps Spotifast's own Light theme (or any light palette you prefer).

## Palette reference

Every variant sets all 17 supported colors, so nothing is inherited by surprise.

| Token | Slate | Umber | Glacier | Onyx | Porcelain |
| --- | --- | --- | --- | --- | --- |
| `base` | dark | dark | dark | dark | dark |
| `window` | `#1C1C1E` | `#1E1B18` | `#1A1D21` | `#151517` | `#26262A` |
| `panel` | `#18181A` | `#191613` | `#15181C` | `#101012` | `#202023` |
| `surface` | `#2A2A2C` | `#2C2723` | `#262A30` | `#232326` | `#34343A` |
| `surface_hover` | `#333335` | `#36302B` | `#2F343B` | `#2C2C30` | `#3E3E45` |
| `surface_active` | `#3C3C3E` | `#403A34` | `#383E46` | `#35353A` | `#484850` |
| `outline` | `#303032` | `#332D28` | `#2C3138` | `#2A2A2E` | `#3B3B42` |
| `text` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |
| `secondary` | `#9A9A9F` | `#A39B94` | `#98A0AA` | `#9C9CA3` | `#A8A8B0` |
| `dim` | `#6E6E73` | `#756C64` | `#6B7480` | `#6A6A72` | `#7C7C85` |
| `accent` | `#F2F2F7` | `#F5F0EB` | `#EFF3F8` | `#F2F2F7` | `#F2F2F7` |
| `accent_hover` | `#FFFFFF` | `#FFFCF9` | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` |
| `on_accent` | `#1C1C1E` | `#1E1B18` | `#1A1D21` | `#151517` | `#26262A` |
| `danger` | `#FF453A` | `#FF453A` | `#FF453A` | `#FF453A` | `#FF453A` |
| `warning` | `#FF9F0A` | `#FF9F0A` | `#FF9F0A` | `#FF9F0A` | `#FF9F0A` |
| `overlay` | `#2C2C2E` | `#2E2925` | `#282D34` | `#252529` | `#36363D` |
| `shadow` | `#00000073` | `#00000073` | `#00000073` | `#00000080` | `#00000073` |
| `tint` | `#FFFFFF0A` | `#FFE9D60A` | `#E8F1FF0A` | `#FFFFFF08` | `#FFFFFF0C` |

`shadow` and `tint` carry alpha in the last two hex digits.

## What each token does

| Token | Used for |
| --- | --- |
| `window` | Page background |
| `panel` | Sidebar and the player bar strip behind the controls |
| `surface` | Text fields, buttons, cards, menu items at rest |
| `surface_hover` | Same controls under the pointer |
| `surface_active` | Pressed and selected states |
| `outline` | Hairline dividers and window borders |
| `text` | Primary text, icons, and the filled play disc |
| `secondary` | Artist names, subtitles, secondary labels |
| `dim` | Timestamps, counts, disabled text |
| `accent` | Progress fill, shuffle/repeat active, liked heart, now-playing marker, menu checkmarks |
| `accent_hover` | Hover on accent-colored icons |
| `on_accent` | Glyph drawn on an accent fill |
| `danger` | Destructive actions and errors |
| `warning` | Warnings and non-blocking notices |
| `overlay` | Menus, popovers, tooltips and dialogs |
| `shadow` | Window and popup shadows |
| `tint` | Faint wash at the top of pages when album art is not coloring them |

## Design notes

- **Layering, not glow.** `panel` sits *below* `window` in value so the sidebar and player bar recede. `surface` sits above `window` so inputs and cards lift. `outline` is deliberately one step from both — visible only as a divider, never as a border.
- **One accent, used sparingly.** `accent` is white, so it never competes with cover art. In Spotifast it colors progress, active toggles, the liked heart and the playing marker; the play button itself uses `text`, which is why the disc reads white-on-dark without a separate color.
- **Measured grays.** `secondary` is near 6:1 contrast on `window`; `dim` is about 3.4:1 and reserved for metadata, matching how desktop music apps de-emphasize timestamps without making them unreadable.
- **Tint as a whisper.** `tint` is a 3–5% wash. It keeps art-free pages from looking like a flat hole, and stays invisible with album art coloring on.
- **Same skeleton everywhere.** Variants share every role and differ only in hue temperature and value, so switching between them feels like changing the finish, not the layout.

## Make your own variant

1. Copy the closest file and rename it, e.g. `Basalt Moss.json`. The filename becomes the label in the picker.
2. Keep `"base": "dark"` and adjust the gray ramp. `window` → `panel` → `surface` should stay ordered by value; `secondary` and `dim` should keep their contrast.
3. Keep all 17 tokens if you want the result to be predictable. Omitted tokens fall back to Spotifast's built-in dark palette, which is blue-tinted and will clash with a neutral ramp.
4. Run `spotifast reload-themes` and pick it in Settings.

Values must be `#RRGGBB` or `#RRGGBBAA` and the file must be UTF-8. Each file may be at most 64 KiB; a themes folder holds at most 128 JSON files and 512 entries total.

Before opening a pull request, run the repository check:

```sh
python3 scripts/validate.py
```

It verifies JSON syntax, UTF-8, the `base` value, that all 17 colors are present, every color format, the file size limit, and the palettes-folder count. The same script runs in CI on every push and pull request.

## Compatibility

- Custom palette files are supported by Spotifast 0.11.0 and later. Tested on 0.18.0 for Windows.
- Themes change colors only. Fonts, layout, Winamp skins and MilkDrop are untouched.
- Palettes apply to the main window; the Winamp mini player keeps its skins.
- If a selected file is removed or becomes invalid, Spotifast keeps the last accepted colors and explains the problem in the Theme row.

## Uninstall

Delete the `Basalt *.json` files from the themes folder, then choose another theme in Settings. Choosing a built-in theme clears the cached custom palette.

## License

MIT. See [LICENSE](LICENSE).
