#!/usr/bin/env python3
"""Apply BuffForge Editorial V3 (Light Archival Magazine) to the 5 rollout EN pages.

Idempotent. Strictly EN-only — NEVER touches ru/ seed pages, Title, H1, URL,
canonical, hreflang, or sitemap.xml.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent

CSS_LINK = '<link rel="stylesheet" href="/assets/editorial-v3.css?v=v3mag8">'

CONFIGS = {
    "aion-2/index.html": {
        "wrap": True,
        "kicker": "AION 2 // Tools &amp; Economy Dossier",
        "img": "/assets/aion-2/season-missions-kr-ui.webp",
        "alt": "AION 2 Season Missions interface showing weekly progress and rewards",
        "cap_tag": "In-Game Interface",
        "cap_txt": "AION 2 season mission tracker and weekly reward progression view.",
        "meta": [
            ("SEASON 2", "Dec 16, 2026"),
            ("NEW CLASS", "Brawler"),
            ("DAILY RESET", "07:00 UTC"),
            ("CHECKED", "Dec 26, 2026"),
        ],
        "insert_mode": "after_first_h1_parent_end",
    },
    "aion-2/daily-tracker/index.html": {
        "insert_mode": "after_first_h1_parent_end",
        "kicker": "AION 2 // Reset Schedule &amp; Checklist",
        "img": "/assets/aion-2/duty-daily-reset-ui.webp",
        "alt": "AION 2 Duty interface with daily reset timer and world map",
        "cap_tag": "In-Game Interface",
        "cap_txt": "AION 2 Duty panel highlighting daily missions, map location, and reward drops.",
        "meta": [
            ("DAILY", "07:00 UTC"),
            ("WEEKLY", "Wed 07:00 UTC"),
            ("STORAGE", "Local Browser"),
            ("CHECKED", "Dec 26, 2026"),
        ],
    },
    "desktop-pension-squad/index.html": {
        "wrap": True,
        "kicker": "Desktop Pension Squad // Hub &amp; Field Guide",
        "img": "/assets/dps/heroes-roster-ui.webp",
        "alt": "Desktop Pension Squad heroes roster and squad formation screen",
        "cap_tag": "In-Game Interface",
        "cap_txt": "Desktop Pension Squad roster overview covering core classes and progression.",
        "meta": [
            ("CLIENT", "v1.0.12"),
            ("WIKI ENTRIES", "408"),
            ("EARLY ACCESS", "Nov 11, 2026"),
            ("CHECKED", "Dec 26, 2026"),
        ],
        "insert_mode": "after_first_h1_parent_end",
    },
    "desktop-pension-squad/fuse-salvage-calculator/index.html": {
        "kicker": "Desktop Pension Squad // Workshop Odds Ledger",
        "img": "/assets/dps/workshop-fuse-ui.webp",
        "alt": "Desktop Pension Squad Workshop equipment fusion interface",
        "cap_tag": "Workshop View",
        "cap_txt": "Workshop fusion slot layout for 9-to-1 same-tier equipment upgrades.",
        "meta": [
            ("VERIFIED", "Client v1.0.12"),
            ("ODDS TABLE", "v1.0.9 (Unchanged)"),
            ("RULE", "9 → 1 Fusion"),
            ("CHECKED", "Dec 26, 2026"),
        ],
        "insert_mode": "after_first_h1_parent_end",
    },
    "desktop-pension-squad/supply-rush-calculator/index.html": {
        "kicker": "Desktop Pension Squad // Supply Rush Planner",
        "img": "/assets/dps/stages-progress-ui.webp",
        "alt": "Desktop Pension Squad stage progress and Supply Rush route screen",
        "cap_tag": "Routes &amp; Stages",
        "cap_txt": "Stage progression overview leading to Stage 9 Supply Rush unlock and 16 routes.",
        "meta": [
            ("VERIFIED", "Client v1.0.12"),
            ("POINTS CAP", "720 (+10/hr)"),
            ("AUTO-COLLECT", "200s"),
            ("CHECKED", "Dec 26, 2026"),
        ],
        "insert_mode": "after_first_h1_parent_end",
    },
}


def build_hero_block(cfg):
    meta_html = "".join(f'<span><b>{k}</b>{v}</span>' for k, v in cfg["meta"])
    return (
        f'\n<!-- editorial-v3-hero:start -->\n'
        f'<div class="mg-v3-hero{" mg-wrap" if cfg.get("wrap") else ""}">'
        f'<p class="sec-label" style="margin:0 0 8px">{cfg["kicker"]}</p>'
        f'<div class="mg-v3-meta">{meta_html}</div>'
        f'<figure class="mg-v3-plate"><div class="mg-v3-frame">'
        f'<img src="{cfg["img"]}" alt="{cfg["alt"]}" width="1200" height="457" loading="eager">'
        f'</div><figcaption><b>{cfg["cap_tag"]}</b><span>{cfg["cap_txt"]}</span></figcaption></figure>'
        f'</div>\n'
        f'<!-- editorial-v3-hero:end -->\n'
    )


def apply_page(rel_path, cfg):
    p = ROOT / rel_path
    if not p.exists():
        print("MISSING:", rel_path)
        return
    html = p.read_text(encoding="utf-8")

    # 1. Remove any prior injected link/block for idempotency
    html = re.sub(r'<link rel="stylesheet" href="/assets/editorial-v3\.css[^"]*">\s*', "", html)
    html = re.sub(r'\s*<!-- editorial-v3-hero:start -->.*?<!-- editorial-v3-hero:end -->\s*', "\n", html, flags=re.S)

    # 2. Inject stylesheet right before </head>
    html = html.replace("</head>", f"{CSS_LINK}\n</head>", 1)

    # 3. Insert editorial hero plate inside <main> cleanly after the page's hero/header
    hero_block = build_hero_block(cfg)
    main_m = re.search(r"<main[^>]*>", html)
    if not main_m:
        print("NO MAIN:", rel_path)
        return
    start_pos = main_m.end()
    after_main = html[start_pos:]

    inserted = False
    if cfg["insert_mode"] == "after_first_h1_parent_end":
        # Find closing </section> or </header> containing the first <h1>
        m_h1 = re.search(r"</h1>", after_main)
        if m_h1:
            tail = after_main[m_h1.end():]
            m_close = re.search(r"</(?:section|header)>", tail)
            if m_close:
                idx = start_pos + m_h1.end() + m_close.end()
                html = html[:idx] + hero_block + html[idx:]
                inserted = True
    if not inserted:
        # Fallback: directly after first </h1> + optional following <p>...</p>
        m_h1 = re.search(r"</h1>(?:\s*<p[^>]*>.*?</p>)?", after_main, flags=re.S)
        if m_h1:
            idx = start_pos + m_h1.end()
            html = html[:idx] + hero_block + html[idx:]
            inserted = True

    if not inserted:
        html = html[:start_pos] + hero_block + html[start_pos:]

    html = sweep_body_legacy(html)
    p.write_text(html, encoding="utf-8")
    print("styled v3:", rel_path)


COLOR_MAP = {
    "#e11d48": "#9F1239", "#f43f5e": "#9F1239", "#be123c": "#9F1239",
    "#fff1f2": "#F3E6E8", "#fff5f6": "#F3E6E8", "#ffe4e6": "#F3E6E8", "#fecdd3": "#9F1239",
    "#0d9488": "#0F766E", "#0c706c": "#0F766E",
    "#ccfbf1": "#EFE9DD", "#ecfdf5": "#EFE9DD", "#f0fdfa": "#EFE9DD", "#d1fae5": "#EFE9DD",
    "#64748b": "#6D6458", "#475569": "#6D6458", "#94a3b8": "#6D6458",
    "#334155": "#4A433B", "#1e293b": "#181512", "#0f172a": "#181512",
    "#cbd5e1": "#CEC5B7", "#e2e8f0": "#CEC5B7", "#eef2f6": "#DED6C8",
    "#f8fafc": "#EFE9DD", "#f3f6fa": "#F7F3EC", "#f1f5f9": "#EFE9DD",
    "#e8d2b0": "#CEC5B7",
}
_HEX_RE = re.compile("|".join(re.escape(k) for k in COLOR_MAP), re.I)
_BR_RE = re.compile(r"(border-radius\s*:\s*)([^;}]+)", re.I)


def sweep_body_legacy(html):
    b_idx = html.find("<body")
    if b_idx == -1:
        return html
    head, body = html[:b_idx], html[b_idx:]

    def clean_css_chunk(css):
        css = _BR_RE.sub(r"\g<1>0", css)
        css = _HEX_RE.sub(lambda m: COLOR_MAP[m.group(0).lower()], css)
        return css

    # Clean <style>...</style> blocks inside <body>
    body = re.sub(
        r"(<style[^>]*>)(.*?)(</style>)",
        lambda m: m.group(1) + clean_css_chunk(m.group(2)) + m.group(3),
        body,
        flags=re.S | re.I,
    )
    # Clean inline style="..." attributes inside <body>
    body = re.sub(
        r'(style=")([^"]*)(")',
        lambda m: m.group(1) + clean_css_chunk(m.group(2)) + m.group(3),
        body,
        flags=re.I,
    )
    return head + body


def main():
    for rel_path, cfg in CONFIGS.items():
        apply_page(rel_path, cfg)
    print("editorial v3 rollout complete (EN only)")


if __name__ == "__main__":
    main()
