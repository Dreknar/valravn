"""Build both Valravn themes for VS Code from the Nine Realms palette and check them.

Usage: python3 scripts/build_theme.py
"""
import json
from pathlib import Path

from syntax_rules import SEMANTIC_RULES, STYLES, TOKEN_RULES
from workbench_colors import ROLES, WORKBENCH_COLORS

ROOT = Path(__file__).resolve().parent.parent
PALETTE = json.loads((ROOT / "scripts" / "nine_realms_palette.json").read_text())
THEMES = ("dark", "light")
MINIMUM_CONTRAST = 4.5
TEXT_SURFACES = ("canvas", "frame", "highlight", "raised")
CHAT_PAIRS = (
    ("foreground", "input.background"),
    ("input.placeholderForeground", "input.background"),
    ("descriptionForeground", "input.background"),
    ("chat.slashCommandForeground", "chat.slashCommandBackground"),
    ("textPreformat.foreground", "textPreformat.background"),
    ("foreground", "textCodeBlock.background"),
    ("textLink.foreground", "sideBar.background"),
    ("sideBar.foreground", "sideBar.background"),
    ("menu.foreground", "menu.background"),
    ("menu.selectionForeground", "menu.selectionBackground"),
    ("list.hoverForeground", "list.hoverBackground"),
    ("quickInput.foreground", "quickInput.background"),
    ("descriptionForeground", "quickInput.background"),
    ("notifications.foreground", "notifications.background"),
    ("button.secondaryForeground", "button.secondaryBackground"),
    ("sideBarSectionHeader.foreground", "sideBarSectionHeader.background"),
)


def resolve_color(reference, theme):
    """Return a hex value for `role`, `scale_step`, `dark|light` or `role@alpha`."""
    if "|" in reference:
        reference = reference.split("|")[THEMES.index(theme)]
    name, _, alpha = reference.partition("@")
    if name in STYLES:
        name = STYLES[name][THEMES.index(theme)]
    if name in ROLES:
        name = ROLES[name][THEMES.index(theme)]
    color = PALETTE["themes"][theme].get(name) or PALETTE["scales"][name]
    return color + alpha


def build_token_colors(theme):
    token_colors = []
    for name, style, scopes in TOKEN_RULES:
        settings = {"foreground": resolve_color(style, theme)}
        font_style = STYLES[style][2] if style in STYLES else ""
        settings["fontStyle"] = font_style
        token_colors.append({"name": name, "scope": scopes.split("; "), "settings": settings})
    return token_colors


def build_semantic_colors(theme):
    semantic_colors = {}
    for selectors, style in SEMANTIC_RULES:
        for selector in selectors.split():
            if style == "deprecated":
                semantic_colors[selector] = {"strikethrough": True}
                continue
            font_style = STYLES[style][2].split()
            semantic_colors[selector] = {
                "foreground": resolve_color(style, theme),
                "bold": "bold" in font_style,
                "italic": "italic" in font_style,
                "underline": "underline" in font_style,
            }
    return semantic_colors


def build_workbench_colors(theme):
    colors = {}
    for reference, keys in WORKBENCH_COLORS:
        for key in keys.split():
            if key in colors:
                raise ValueError(f"{key} is defined twice")
            colors[key] = resolve_color(reference, theme)
    return dict(sorted(colors.items()))


def build_theme(theme):
    return {
        "$schema": "vscode://schemas/color-theme",
        "name": f"Valravn {theme.title()}",
        "type": theme,
        "semanticHighlighting": True,
        "colors": build_workbench_colors(theme),
        "semanticTokenColors": build_semantic_colors(theme),
        "tokenColors": build_token_colors(theme),
    }


def get_luminance(color):
    channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def get_contrast(first_color, second_color):
    lighter, darker = sorted(map(get_luminance, (first_color, second_color)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def check_contrast(theme):
    """Fail when a syntax or chat color is hard to read on its background."""
    checked_pairs = 0
    failures = []
    for style in STYLES:
        for surface in TEXT_SURFACES:
            contrast = get_contrast(resolve_color(style, theme), resolve_color(surface, theme))
            checked_pairs += 1
            if contrast < MINIMUM_CONTRAST:
                failures.append(f"{theme}: {style} on {surface} is {contrast:.2f}:1")
    colors = build_workbench_colors(theme)
    for foreground, background in CHAT_PAIRS:
        contrast = get_contrast(colors[foreground], colors[background])
        checked_pairs += 1
        if contrast < MINIMUM_CONTRAST:
            failures.append(f"{theme}: {foreground} on {background} is {contrast:.2f}:1")
    if failures:
        raise SystemExit("\n".join(failures))
    return checked_pairs


def main():
    (ROOT / "themes").mkdir(exist_ok=True)
    for theme in THEMES:
        checked_pairs = check_contrast(theme)
        target = ROOT / "themes" / f"valravn_{theme}_color_theme.json"
        target.write_text(json.dumps(build_theme(theme), indent=2) + "\n")
        print(f"wrote {target.relative_to(ROOT)}, {checked_pairs} color pairs checked")


if __name__ == "__main__":
    main()
