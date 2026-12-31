"""Generate dual-theme Warm Peach SVG hero and clickable project cards for lilbordyyy."""

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

FONT_SANS = 'Google Sans, ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif'
FONT_MONO = 'Cascadia Mono, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace'

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "card": "#161B22",
        "border": "#30363D",
        "text": "#E6EDF3",
        "muted": "#8B949E",
        "accent": "#FFC799",
        "red": "#FF453A",
        "gold": "#F5C451",
        "green": "#30D158",
        "blue": "#409CFF",
        "pill_bg": "#0D1117",
        "pill_border": "#30363D",
    },
    "light": {
        "bg": "#F8F7F4",
        "card": "#FFFFFF",
        "border": "#DCDAD3",
        "text": "#16181A",
        "muted": "#525860",
        "accent": "#B85D19",
        "red": "#D93025",
        "gold": "#B07D00",
        "green": "#1E8E3E",
        "blue": "#1A73E8",
        "pill_bg": "#F8F7F4",
        "pill_border": "#DCDAD3",
    },
}


def render_hero(theme_name: str, t: dict) -> str:
    tiles = [
        (516, 102, "Data Science", "xG · xT · StatsBomb", t["red"]),
        (682, 102, "Local AI", "RAG · ONNX · Ollama", t["gold"]),
        (516, 166, "Windows Tools", "PowerShell · Inno Setup", t["green"]),
        (682, 166, "Android BLE", "Kotlin · Offline Sync", t["blue"]),
    ]
    tile_svg = []
    for x, y, title, sub, color in tiles:
        tile_svg.append(
            f'  <rect x="{x}" y="{y}" width="154" height="54" rx="9" fill="{t["pill_bg"]}" stroke="{color}" stroke-opacity="0.60" stroke-width="1.2"/>\n'
            f'  <text x="{x + 14}" y="{y + 23}" font-family="{FONT_SANS}" font-size="12" font-weight="700" fill="{color}">{escape(title)}</text>\n'
            f'  <text x="{x + 14}" y="{y + 41}" font-family="{FONT_SANS}" font-size="11" fill="{t["muted"]}">{escape(sub)}</text>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="240" viewBox="0 0 880 240" role="img" aria-label="lilbordyyy — Offline-first tools and AI systems">\n'
        f'  <rect width="880" height="240" rx="14" fill="{t["bg"]}"/>\n'
        f'  <rect x="20" y="18" width="840" height="204" rx="12" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.25"/>\n'
        f'  <line x1="20" y1="60" x2="860" y2="60" stroke="{t["border"]}" stroke-width="1"/>\n'
        f'  <circle cx="46" cy="39" r="5" fill="#FF453A"/>\n'
        f'  <circle cx="64" cy="39" r="5" fill="#F5C451"/>\n'
        f'  <circle cx="82" cy="39" r="5" fill="#30D158"/>\n'
        f'  <text x="102" y="43" font-family="{FONT_MONO}" font-size="11.5" fill="{t["muted"]}">github.com/lilbordyyy</text>\n'
        f'  <rect x="752" y="28" width="84" height="22" rx="11" fill="{t["pill_bg"]}" stroke="{t["accent"]}" stroke-opacity="0.60" stroke-width="1"/>\n'
        f'  <text x="794" y="43" text-anchor="middle" font-family="{FONT_SANS}" font-size="11" font-weight="600" fill="{t["accent"]}">MIT</text>\n'
        f'  <text x="44" y="114" font-family="{FONT_SANS}" font-size="30" font-weight="700" fill="{t["text"]}" letter-spacing="-0.6">Offline-first tools.</text>\n'
        f'  <text x="44" y="144" font-family="{FONT_SANS}" font-size="14.5" fill="{t["muted"]}">Local AI, data science, and automation.</text>\n'
        f'  <rect x="44" y="168" width="108" height="3" rx="1.5" fill="{t["accent"]}"/>\n'
        f'  <rect x="160" y="168" width="48" height="3" rx="1.5" fill="{t["text"]}"/>\n'
        f'  <text x="44" y="196" font-family="{FONT_SANS}" font-size="12" fill="{t["muted"]}">Dhaka · 5 public repos · Zero cloud lock-in</text>\n'
        f'  <text x="516" y="90" font-family="{FONT_SANS}" font-size="11.5" font-weight="600" fill="{t["muted"]}">Focus</text>\n'
        + "\n".join(tile_svg)
        + "\n</svg>\n"
    )


def pill_width(label: str) -> int:
    return max(54, int(len(label) * 6.8 + 20))


def render_grid_card(theme_name: str, t: dict, index: str, category: str, color_key: str, title: str, line1: str, line2: str, tags: list[str]) -> str:
    color = t[color_key]
    pills_svg = []
    px = 24
    for tag in tags:
        pw = pill_width(tag)
        pills_svg.append(
            f'  <rect x="{px}" y="154" width="{pw}" height="24" rx="12" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>\n'
            f'  <text x="{px + pw / 2:.1f}" y="170" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" font-weight="600" fill="{t["muted"]}">{escape(tag)}</text>'
        )
        px += pw + 8

    cta = "View repo &#x2197;"
    cta_w = 96
    cta_x = 432 - 24 - cta_w

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="432" height="204" viewBox="0 0 432 204" role="img" aria-label="{escape(title)} — {escape(category)}">\n'
        f'  <rect width="432" height="204" rx="12" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.25"/>\n'
        f'  <rect x="24" y="0" width="64" height="3" rx="1.5" fill="{color}"/>\n'
        f'  <circle cx="30" cy="30" r="4" fill="{color}"/>\n'
        f'  <text x="42" y="34" font-family="{FONT_SANS}" font-size="11.5" font-weight="600" fill="{color}">{escape(index)} · {escape(category)}</text>\n'
        f'  <text x="24" y="70" font-family="{FONT_SANS}" font-size="21" font-weight="700" fill="{t["text"]}" letter-spacing="-0.3">{escape(title)}</text>\n'
        f'  <text x="24" y="102" font-family="{FONT_SANS}" font-size="13" fill="{t["muted"]}">{escape(line1)}</text>\n'
        f'  <text x="24" y="122" font-family="{FONT_SANS}" font-size="13" fill="{t["muted"]}">{escape(line2)}</text>\n'
        f'  <line x1="24" y1="140" x2="408" y2="140" stroke="{t["border"]}" stroke-width="1"/>\n'
        + "\n".join(pills_svg)
        + f'\n  <rect x="{cta_x}" y="154" width="{cta_w}" height="24" rx="12" fill="{t["pill_bg"]}" stroke="{t["accent"]}" stroke-opacity="0.75" stroke-width="1.1"/>\n'
        f'  <text x="{cta_x + cta_w / 2:.1f}" y="170" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" font-weight="600" fill="{t["accent"]}">{cta}</text>\n'
        f'</svg>\n'
    )


def render_wide_card(theme_name: str, t: dict) -> str:
    accent = t["accent"]
    green = t["green"]
    tags = ["HTML/CSS", "JavaScript", "Notion"]
    pills_svg = []
    px = 24
    for tag in tags:
        pw = pill_width(tag)
        pills_svg.append(
            f'  <rect x="{px}" y="104" width="{pw}" height="24" rx="12" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>\n'
            f'  <text x="{px + pw / 2:.1f}" y="120" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" font-weight="600" fill="{t["muted"]}">{escape(tag)}</text>'
        )
        px += pw + 8

    cta_w = 112
    cta_x = 880 - 24 - cta_w
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="146" viewBox="0 0 880 146" role="img" aria-label="Finance-HQ — Live Storefront">\n'
        f'  <rect width="880" height="146" rx="12" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.25"/>\n'
        f'  <rect x="24" y="0" width="84" height="3" rx="1.5" fill="{accent}"/>\n'
        f'  <circle cx="30" cy="28" r="4" fill="{accent}"/>\n'
        f'  <text x="42" y="32" font-family="{FONT_SANS}" font-size="11.5" font-weight="600" fill="{accent}">05 · Live Storefront</text>\n'
        f'  <text x="24" y="64" font-family="{FONT_SANS}" font-size="21" font-weight="700" fill="{t["text"]}" letter-spacing="-0.3">Finance-HQ</text>\n'
        f'  <text x="24" y="88" font-family="{FONT_SANS}" font-size="13" fill="{t["muted"]}">Dark-mode BDT &amp; bKash personal finance system for Notion Free with an interactive EN/BN demo.</text>\n'
        + "\n".join(pills_svg)
        + f'\n  <rect x="{cta_x}" y="58" width="{cta_w}" height="32" rx="16" fill="{t["pill_bg"]}" stroke="{green}" stroke-opacity="0.80" stroke-width="1.2"/>\n'
        f'  <text x="{cta_x + cta_w / 2:.1f}" y="78" text-anchor="middle" font-family="{FONT_SANS}" font-size="12" font-weight="600" fill="{green}">Live site &#x2197;</text>\n'
        f'</svg>\n'
    )


CARDS = [
    (
        "card-football",
        "01",
        "Data Science",
        "red",
        "Football-Analytics",
        "Explore StatsBomb Open Data, train xG & xT models,",
        "and export shot maps and HTML dossiers.",
        ["Python", "scikit-learn", "NumPy"],
    ),
    (
        "card-pdf-rag",
        "02",
        "Local AI",
        "gold",
        "Local-PDF-RAG",
        "Ask questions about local PDFs with exact page",
        "citations, OCR, and Ollama Vision.",
        ["Python", "FAISS", "SQLite FTS5"],
    ),
    (
        "card-obsidian",
        "03",
        "Windows Tool",
        "green",
        "Obsidian-Toolkit",
        "MarkItDown right-click, hourly GitHub backups,",
        "and vault health checks with no admin rights.",
        ["PowerShell", "Windows", "Inno Setup"],
    ),
    (
        "card-watch",
        "04",
        "Android BLE",
        "blue",
        "Watch-Time-Sync",
        "Sync smartwatch clocks over Bluetooth with zero",
        "INTERNET permission or vendor companion apps.",
        ["Kotlin", "Python", "BLE"],
    ),
]


def main() -> None:
    DOCS.mkdir(parents=True, exist_ok=True)
    for theme_name, theme in THEMES.items():
        (DOCS / f"hero-{theme_name}.svg").write_text(render_hero(theme_name, theme), encoding="utf-8")
        for stem, index, cat, color_key, title, l1, l2, tags in CARDS:
            svg = render_grid_card(theme_name, theme, index, cat, color_key, title, l1, l2, tags)
            (DOCS / f"{stem}-{theme_name}.svg").write_text(svg, encoding="utf-8")
        (DOCS / f"card-finance-{theme_name}.svg").write_text(render_wide_card(theme_name, theme), encoding="utf-8")
    print("Generated 12 dual-theme SVGs in docs/.")


if __name__ == "__main__":
    main()
