"""Fetch live GitHub stats for lilbordyyy's 5 public project repos and render dual-theme SVGs."""

import datetime as dt
import json
import math
import os
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

OWNER = "lilbordyyy"
REPOS = [
    "Football-Analytics",
    "Local-PDF-RAG",
    "Obsidian-Toolkit",
    "Watch-Time-Sync",
    "Finance-HQ",
]

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

FONT_SANS = 'Google Sans, ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif'
FONT_MONO = 'Cascadia Mono, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace'

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "card": "#161B22",
        "border": "#30363D",
        "track": "#21262D",
        "text": "#E6EDF3",
        "muted": "#8B949E",
        "accent": "#FFC799",
        "red": "#FF453A",
        "gold": "#F5C451",
        "green": "#30D158",
        "blue": "#409CFF",
        "pill_bg": "#0D1117",
    },
    "light": {
        "bg": "#F8F7F4",
        "card": "#FFFFFF",
        "border": "#DCDAD3",
        "track": "#EAE8E1",
        "text": "#16181A",
        "muted": "#525860",
        "accent": "#B85D19",
        "red": "#D93025",
        "gold": "#B07D00",
        "green": "#1E8E3E",
        "blue": "#1A73E8",
        "pill_bg": "#F8F7F4",
    },
}


def api_get(url: str) -> object:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "lilbordyyy-profile-stats",
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_stats() -> dict:
    lang_totals: dict[str, int] = {}
    total_releases = 0
    total_commits = 0
    for repo in REPOS:
        langs = api_get(f"https://api.github.com/repos/{OWNER}/{repo}/languages")
        if isinstance(langs, dict):
            for name, size in langs.items():
                lang_totals[name] = lang_totals.get(name, 0) + int(size)
        releases = api_get(f"https://api.github.com/repos/{OWNER}/{repo}/releases?per_page=100")
        if isinstance(releases, list):
            total_releases += len(releases)
        contribs = api_get(f"https://api.github.com/repos/{OWNER}/{repo}/contributors?per_page=100")
        if isinstance(contribs, list):
            for c in contribs:
                if isinstance(c, dict) and c.get("login", "").lower() == OWNER.lower():
                    total_commits += int(c.get("contributions", 0))

    total_bytes = sum(lang_totals.values()) or 1
    top3 = sorted(lang_totals.items(), key=lambda kv: kv[1], reverse=True)[:3]
    top_langs = [(name, (size / total_bytes) * 100.0) for name, size in top3]

    dhaka = dt.timezone(dt.timedelta(hours=6))
    updated = dt.datetime.now(dhaka).strftime("%d-%m-%Y")
    return {
        "public_repos": len(REPOS),
        "total_releases": total_releases,
        "total_commits": total_commits,
        "top_langs": top_langs,
        "updated": updated,
    }


def render_stats_svg(t: dict, stats: dict) -> str:
    r = 44
    cx, cy = 76, 114
    circ = 2 * math.pi * r
    ratio = min(1.0, max(0.18, stats["total_releases"] / 60.0))
    dash = circ * ratio

    bar_colors = [t["green"], t["gold"], t["red"]]
    bars_svg = []
    y_positions = [76, 118, 160]
    bar_x = 158
    bar_w = 290
    for i, (lang, pct) in enumerate(stats["top_langs"]):
        y = y_positions[i]
        color = bar_colors[i % len(bar_colors)]
        fill_w = max(8.0, (pct / 100.0) * bar_w)
        bars_svg.append(
            f'  <text x="{bar_x}" y="{y - 8}" font-family="{FONT_SANS}" font-size="12" font-weight="600" fill="{t["text"]}">{escape(lang)}</text>\n'
            f'  <text x="{bar_x + bar_w}" y="{y - 8}" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" fill="{t["muted"]}">{pct:.1f}%</text>\n'
            f'  <rect x="{bar_x}" y="{y}" width="{bar_w}" height="8" rx="4" fill="{t["track"]}"/>\n'
            f'  <rect x="{bar_x}" y="{y}" width="{fill_w:.1f}" height="8" rx="4" fill="{color}"/>'
        )

    rows = [
        ("Commits", str(stats["total_commits"]), t["gold"]),
        ("Public repos", str(stats["public_repos"]), t["blue"]),
        ("CI & CodeQL", "Active", t["green"]),
        ("Updated", stats["updated"], t["accent"]),
    ]
    rows_svg = []
    ry = 62
    for label, val, color in rows:
        pw = max(68, int(len(val) * 7.2 + 22))
        px = 856 - pw
        rows_svg.append(
            f'  <text x="514" y="{ry + 16}" font-family="{FONT_SANS}" font-size="12.5" fill="{t["muted"]}">{escape(label)}</text>\n'
            f'  <rect x="{px}" y="{ry}" width="{pw}" height="24" rx="12" fill="{t["pill_bg"]}" stroke="{color}" stroke-opacity="0.65" stroke-width="1"/>\n'
            f'  <text x="{px + pw / 2:.1f}" y="{ry + 16}" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{color}">{escape(val)}</text>'
        )
        ry += 32

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="196" viewBox="0 0 880 196" role="img" aria-label="lilbordyyy live GitHub stats">\n'
        # Left panel (flush x=0..474)
        f'  <rect x="0" y="0" width="474" height="196" rx="12" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.25"/>\n'
        f'  <text x="24" y="34" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{t["muted"]}">Shipped &amp; top languages</text>\n'
        f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["track"]}" stroke-width="8"/>\n'
        f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["accent"]}" stroke-width="8" stroke-linecap="round" stroke-dasharray="{dash:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})"/>\n'
        f'  <text x="{cx}" y="{cy + 4}" text-anchor="middle" font-family="{FONT_SANS}" font-size="22" font-weight="700" fill="{t["text"]}">{stats["total_releases"]}</text>\n'
        f'  <text x="{cx}" y="{cy + 20}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t["muted"]}">Releases</text>\n'
        + "\n".join(bars_svg)
        # Right panel (flush x=490..880, 16px gap)
        + f'\n  <rect x="490" y="0" width="390" height="196" rx="12" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.25"/>\n'
        f'  <text x="514" y="34" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{t["muted"]}">GitHub snapshot</text>\n'
        f'  <line x1="514" y1="48" x2="856" y2="48" stroke="{t["border"]}" stroke-width="1"/>\n'
        + "\n".join(rows_svg)
        + "\n</svg>\n"
    )


def main() -> None:
    DOCS.mkdir(parents=True, exist_ok=True)
    stats = fetch_stats()
    for theme_name, theme in THEMES.items():
        (DOCS / f"stats-{theme_name}.svg").write_text(render_stats_svg(theme, stats), encoding="utf-8")
    print(f"Updated stats SVGs: {stats}")


if __name__ == "__main__":
    main()
