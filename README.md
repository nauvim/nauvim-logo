# Nauvim Logo

This is a part of the [Nauvim](https://github.com/nauvim/nauvim-spec) project.
This repository is the source for the logo used by
[nauvim-spec](https://github.com/nauvim/nauvim-spec),
[nauvim-core](https://github.com/nauvim/nauvim-core),
[nauvim-plugin](https://github.com/nauvim/nauvim-plugin), and
[nauvim](https://github.com/nauvim/nauvim).

## For users

![Nauvim logo](dst/nauvim-logo.svg)

Download the [SVG](dst/nauvim-logo.svg) or [PNG](dst/nauvim-logo.png) from
`dst/`. The logo artwork is licensed under
[Creative Commons Attribution 4.0 International](LICENSE). When sharing the
artwork, credit the author, link to the license, and indicate any changes.

## For developers

`src/` contains the editable [Illustrator source](src/nauvim-logo.ai).
The artwork was created in Adobe Illustrator using
[Quicksand from Adobe Fonts](https://fonts.adobe.com/fonts/quicksand).
Illustrator exports the PNG and SVG files to `dst/`.

### Export the logo

Open `src/nauvim-logo.ai` in Illustrator and choose **File > Export > Export As**
for each format. In both export dialogs, check **Use Artboards**, select
**Range**, and enter `1`. This uses the first artboard as the canvas for both
files.

- Save the PNG as `dst/nauvim-logo.png` at **300 dpi**.
- Save the SVG as `dst/nauvim-logo.svg` with the settings below.

| SVG option | Value |
| --- | --- |
| Styling | Presentation Attributes |
| Font | Convert to Outlines |
| Images | Preserve |
| Object IDs | Minimal |
| Decimal | 4 |
| Minify | Yes |
| Responsive | Yes |

If Illustrator adds an artboard suffix to either filename, rename the export to
the path listed above.

### Publish a logo update

1. Edit `src/nauvim-logo.ai` in Illustrator. Stage, commit, and push the source
   file to this repository.
2. Run `$logo-update` in Codex. If Codex reports outdated exports, export both
   files using the settings above.
3. If you re-exported the logo, reply `Updated dst` in the same Codex chat.
   Codex checks the exports, commits and pushes the update, and opens pull
   requests in the downstream repositories.
4. Review and merge each pull request. Increment the applicable versions and
   publish any required releases after merging.
