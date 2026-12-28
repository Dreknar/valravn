# Valravn Theme

<img src="images/icon.png" alt="A raven feather made of colored lines" width="96">

GrimDark dark and light themes for VS Code, built from the Nine Realms palette. Deep blue leads, backed by cold iron, tarnished gold and dried blood. Nothing is neon and nothing is pastel.

In Danish ballads, a valravn is a supernatural raven, a knight under a curse. The logo is a raven feather whose barbs are lines of code.

![Valravn Dark: diff view, source control and terminal](docs/images/editor_dark.webp)

![Valravn Light: Python, explorer and terminal](docs/images/editor_light.webp)

## Features

- **Two themes:** Valravn Dark (soft white on a dark blue-gray) and Valravn Light (black on white).
- **A color for every data type:** `1`, `1.0`, `"1.0"` and `True` all look different.
- **Constants stand out:** `MAX_RETRIES` and `max_retries` have different colors in Python, shell and Dockerfile.
- **Font styles with a meaning:** bold keywords and definitions, italic arguments, bold italic modifiers, underlined links, struck-through deprecated code.
- **Markdown code blocks:** the preview shows them on their own background, in the syntax colors of the theme.
- **Semantic highlighting** rules for Pylance and other language servers.
- **Claude Code chat:** the background, messages, prompt field, code blocks and tool cards of the [Claude Code](https://marketplace.visualstudio.com/items?itemName=anthropic.claude-code) extension follow the palette, in both the classic and the new look.
- **Readable:** every syntax color has a contrast of at least 4.5:1 on the editor, the sidebar and the active line.
- **The whole workbench:** editor, terminal, diffs, merge conflicts, debugger, tests, notebooks and chat.

## Supported formats

The theme colors every language. These formats were tuned by hand, and small grammar additions fill gaps in the built-in highlighting:

| Format | Added by this extension |
|---|---|
| Python | Semantic rules for arguments, modules, properties and constants |
| JSON | Floats differ from integers |
| YAML | Dates |
| Dockerfile | Images, stages, variables, options, commands and numbers |
| SQL | Decimals, `TRUE`, `FALSE` and `NULL` |
| Shell (bash, zsh) | `UPPER_CASE` variables differ from `lower_case` ones |
| CSV | Ten column colors, used by the [Rainbow CSV](https://marketplace.visualstudio.com/items?itemName=mechatroner.rainbow-csv) extension |

## Install

1. Open the command palette with `Ctrl+Shift+P` or `Cmd+Shift+P`.
2. Run **Extensions: Install from VSIX...** and pick `valravn_theme.vsix`.
3. Run **Preferences: Color Theme** and pick a Valravn theme.

To follow the system theme, add this to `settings.json`:

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredDarkColorTheme": "Valravn Dark",
  "workbench.preferredLightColorTheme": "Valravn Light"
}
```

## Development

The theme files are generated. Edit the rules, then build:

```sh
python3 scripts/build_theme.py
npx @vscode/vsce package -o valravn_theme.vsix
```

GitHub Actions runs the same build on every push. To download the package, open the run in the **Actions** tab and pick `valravn_theme.vsix` under **Artifacts**. The run fails when the committed theme files are out of date.

| Path | Contents |
|---|---|
| `scripts/syntax_rules.py` | Syntax styles, scopes and semantic rules |
| `scripts/workbench_colors.py` | Interface colors and the palette steps behind each role |
| `scripts/nine_realms_palette.json` | The Nine Realms palette, version 1.1.0 |
| `syntaxes/` | Grammar additions |
| `samples/` | Sample files in every tuned format |
| `.github/workflows/build_vsix.yml` | Package build in GitHub Actions |
| `docs/index.html` | Interactive presentation, open it in a browser |

The build stops when a syntax or chat color falls below 4.5:1.

## License

[MIT](LICENSE)

This is an unofficial fan project inspired by Norse mythology and the Warhammer 40,000 universe. It is not affiliated with or endorsed by Games Workshop.
