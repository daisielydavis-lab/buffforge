#!/usr/bin/env python3
"""BuffForge static site generator (shell pages only).

Regenerate:  cd <repo root> && python3 scripts/build.py
It reads data/site.json and writes: index.html, ru/index.html,
about/index.html, ru/about/index.html, aion-2/index.html, ru/aion-2/index.html,
gta-6/index.html, ru/gta-6/index.html, 404.html, sitemap.xml, robots.txt,
_headers, _redirects.

Tool pages are hand-written static HTML that share assets/site.css and the
same shell markup (see scripts/shell.py); the AION 2 tracker was re-skinned
from its original by scripts/transform_legacy.py, which preserves its
JavaScript verbatim. The GTA 6 Wanted Level & Evidence Helper is built by
scripts/build_wanted_level.py.

To add a game: add it to data/site.json (games + tools), re-run this script,
then add the tool pages. No HTML copy-paste needed for home / hubs.
"""
import json
import os
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import (EDITOR_NAME, EDITOR_URL, BASE, EMAIL, GAMES, REVIEWED_EN, REVIEWED_RU, breadcrumb_jsonld,
                   crumbs_html, footer_html, head, header_html, org_website_jsonld, page)
from art import (AION_COVER, AION_FEATURE, DPS_COVER, DPS_FEATURE,
                 GTA_COVER, GTA_FEATURE, POE2_COVER, POE2_FEATURE,
                 ROB_COVER, ROB_FEATURE)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

with open(os.path.join(ROOT, "data", "site.json"), encoding="utf-8") as f:
    SITE = json.load(f)

GAMES_DATA = {g["id"]: g for g in SITE["games"]}
TOOLS = SITE["tools"]
GUIDES = SITE.get("guides", [])


def tools_for(game_id):
    return [t for t in TOOLS if t["game"] == game_id]


def guides_for(game_id, lang):
    """Live guides for this game in this language only.

    data/site.json "guides" is the hidden list. An entry with "langs"
    is omitted from the other language, so a RU-only guide never
    appears on the EN hub.
    """
    found = []
    for g in GUIDES:
        if g.get("game") != game_id:
            continue
        if g.get("status", "live") != "live":
            continue
        langs = g.get("langs")
        if langs is not None and lang not in langs:
            continue
        if lang not in (g.get("title") or {}):
            continue
        found.append(g)
    return found


def guide_slug(guide, lang):
    slug = guide["slug"]
    if isinstance(slug, dict):
        return slug[lang]
    return slug


def guide_url(lang, guide):
    base = "" if lang == "en" else "/ru"
    return "%s/%s/%s/" % (base, guide["game"], guide_slug(guide, lang))


def featured_for(lang):
    feats = [t for t in TOOLS
             if t["status"] == "live" and t.get("featured", {}).get(lang)]
    feats.sort(key=lambda t: (t.get("featuredOrder", {}).get(lang) is None,
                              t.get("featuredOrder", {}).get(lang) or 99))
    return feats[:4]


def game_order(lang):
    games = list(SITE["games"])
    games.sort(key=lambda g: g.get("homeOrder", {}).get(lang, 99))
    return games


def tool_slug(tool, lang):
    slug = tool["slug"]
    if isinstance(slug, dict):
        return slug[lang]
    return slug


def tool_url(lang, tool):
    base = "" if lang == "en" else "/ru"
    return "%s/%s/%s/" % (base, tool["game"], tool_slug(tool, lang))


def badge(lang, tool):
    if tool["status"] == "pre-launch":
        label = "Unverified" if lang == "en" else "Не проверено"
        return '<span class="badge prelaunch">%s</span>' % label
    label = "Live" if lang == "en" else "Доступно"
    return '<span class="badge live">%s</span>' % label


def game_anchor(lang, game):
    if lang == "en":
        return "%s tools and guides" % game["name"][lang]
    return "инструменты и гайды по %s" % game["name"][lang]


# ---------------------------------------------------------------- home
HOME_COPY = {
    "en": {
        "title": "BuffForge — Game Tools, Trackers & Calculators",
        "desc": "Free game tools, trackers and calculators, organized by game. Every number cites its source and review date. No login, no ads.",
        "h1": "Game Tools, Trackers & Calculators",
        "lede": "BuffForge is a free collection of game tools, trackers and calculators. Every number cites a public source and a review date. There is no login and no advertising. Tools are organized by game: open a game to find its trackers, checkers and (when we have sourced figures) guides. BuffForge is an independent fan project, not affiliated with any publisher. Written guides are added only when we can source the numbers — today the live work is the tools.",
        "kicker": "Sourced, dated, by game",
        "primary": "Browse featured tools",
        "chips": ["Public sources only", "Review dates on every figure", "No login, no ads"],
        "secondary": "How we check our numbers",
        "featured_h": "Featured tools",
        "featured_label": "Featured",
        "featured_sub": "Discover calculators, trackers, and checkers that help you plan ahead, track progress, and make better in-game decisions.",
        "games_h": "Explore games",
        "games_label": "Explore games",
        "games_intro": "Find dedicated game hubs with calculators, trackers, and checkers — all organized by game.",
        "how_h": "How we check every number",
        "how_label": "The method",
        "faq_h": "Frequently asked questions",
        "faq_label": "Questions",
        "faq": [
            ("I play MMOs — which tools are actually useful?", "The ones that track what resets. In AION 2, daily duties reset at 07:00 UTC and weekly duties every Wednesday — miss a reset and that day is gone. The AION 2 tracker on this site lists your duties and counts down to each reset, so you can see what is still open before you log off."),
            ("I play idle games — how do I stop wasting items?", "Check the odds and plan your stock before you commit. In Desktop Pension Squad, nine items go into one fusion and the game never shows the odds. Official notes checked 20 Dec 2026 are v1.0.11. The calculator still uses the verified v1.0.9 Workshop table (build 27112704); fusion rates are unchanged in v1.0.10/v1.0.11. It shows the pre-v1.0.8 diff (Epic→Legendary jumped to 80.00%, Legendary→Immortal to 50.00%) and includes an Upgrade Planner. Soul prices stay blank until you type them."),
            ("I play single-player games — what should I check?", "Four things: disk space, unlock time, edition, and console. GTA 6 has been out since 19 Nov 2026. This site has a 212 GB free-space check, the unlock time by store region, Standard vs Ultimate at US prices, and a console check — official figures only."),
            ("What about FPS games?", "The tools FPS players ask for most are a sensitivity converter, a crosshair overlay, and an FPS/ping monitor — they keep your aim consistent and tell you whether a bad round is you or your connection. BuffForge does not list one yet: we only add tools whose numbers can be sourced and checked."),
            ("How do you check numbers?", "Public sources only. Every tool shows its data version, sources, and review date. Corrections are welcome — see About."),
        ],
        "open": "Open the tool",
        "trust": [
            ("Public sources only", "Numbers come from official notes, official or well-sourced wikis, and public APIs. We never invent odds."),
            ("Versioned and dated", "Every tool shows its data version, sources, and review date. Early-access figures can change."),
            ("Tell us when we are wrong", "If we get a number wrong, tell us. We correct it."),
        ],
        "reviewed": "Data reviewed Nov 13, 2026",
    },
    "ru": {
        "title": "BuffForge — игровые инструменты, трекеры и калькуляторы",
        "desc": "Бесплатные игровые инструменты, трекеры и калькуляторы. У каждой цифры — источник и дата проверки. Без регистрации и рекламы.",
        "h1": "Игровые инструменты, трекеры и калькуляторы",
        "lede": "BuffForge — бесплатные игровые инструменты, трекеры и калькуляторы. У каждой цифры есть открытый источник и дата проверки. Регистрации и рекламы нет. Инструменты сгруппированы по играм: откройте игру, чтобы найти трекеры, проверки и — когда появятся проверенные цифры — гайды. BuffForge — независимый фанатский проект, не связанный с издателями. Текстовые гайды выходят только после проверки цифр; сейчас в центре — сами инструменты.",
        "kicker": "С источником и датой, по играм",
        "primary": "К избранным инструментам",
        "chips": ["Только открытые источники", "Дата проверки у каждой цифры", "Без регистрации и рекламы"],
        "secondary": "Как мы проверяем цифры",
        "featured_h": "Избранные инструменты",
        "featured_label": "Избранное",
        "featured_sub": "Калькуляторы, трекеры и проверки, которые помогают планировать заранее, следить за прогрессом и принимать лучшие решения в игре.",
        "games_h": "Обзор игр",
        "games_label": "По играм",
        "games_intro": "Хабы по играм с калькуляторами, трекерами и проверками — всё собрано по играм.",
        "how_h": "Как мы проверяем каждую цифру",
        "how_label": "Метод",
        "faq_h": "Частые вопросы",
        "faq_label": "Вопросы",
        "faq": [
            ("Играю в MMO — какие инструменты правда полезны?", "Те, что следят за сбросами. В AION 2 ежедневные задания сбрасываются в 10:00 по Москве, еженедельные — в среду в 10:00: пропустил сброс — и день потерян. Трекер на этом сайте показывает ваши задания и считает время до каждого сброса, так что перед выходом из игры видно, что ещё не сделано."),
            ("Играю в idle-игры — как не тратить предметы зря?", "Проверяйте шансы и планируйте запас до слияния. В Desktop Pension Squad девять предметов уходят в одно слияние, а игра шансы не показывает. Официальные заметки на 20 декабря 2026 — v1.0.11. Калькулятор по-прежнему использует проверенную таблицу Workshop v1.0.9 (сборка 27112704); шансы слияния в v1.0.10/v1.0.11 не менялись. Он показывает разницу с версией до v1.0.8 (Epic→Legendary теперь 80.00%, Legendary→Immortal — 50.00%) и включает планировщик цели. Цена Soul пустая, пока вы её не введёте."),
            ("Играю в одиночные игры — что проверить?", "Четыре вещи: место на диске, время открытия, издание и консоль. GTA 6 вышла 19 ноября 2026 года. На сайте есть проверка минимума 212 ГБ, время открытия по региону магазина, Standard и Ultimate по ценам США и проверка консоли — только официальные цифры."),
            ("А что с FPS-играми?", "Чаще всего игроки в FPS просят конвертер чувствительности, прицел-оверлей и монитор FPS и пинга: они держат прицеливание стабильным и показывают, виноваты ли вы или соединение. На BuffForge такого инструмента пока нет: мы добавляем только то, чьи цифры можно подтвердить и проверить."),
            ("Как вы проверяете цифры?", "Только открытые источники. У каждого инструмента видны версия, источники и дата проверки. Исправления приветствуются — см. «О проекте»."),
        ],
        "open": "Открыть",
        "trust": [
            ("Только открытые источники", "Цифры берутся из официальных заметок, проверяемых вики и открытых API. Мы не выдумываем шансы."),
            ("С версией и датой", "У каждого инструмента видны версия данных, источники и дата проверки. Цифры раннего доступа могут измениться."),
            ("Напишите, если мы ошиблись", "Если цифра неверна — напишите. Мы исправим."),
        ],
        "reviewed": "Данные проверены 13 ноября 2026 года",
    },
}


ARROW_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
             'stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')

GAME_CLS = {"desktop-pension-squad": "dps", "aion-2": "aion", "gta-6": "gta",
            "rob-run": "rob", "path-of-exile-2": "poe", "dawn-of-war-4": "poe", "silver-palace": "aion"}
FEATURE_ART = {"desktop-pension-squad": DPS_FEATURE, "aion-2": AION_FEATURE,
               "gta-6": GTA_FEATURE, "rob-run": ROB_FEATURE,
               "path-of-exile-2": POE2_FEATURE, "dawn-of-war-4": POE2_FEATURE, "silver-palace": AION_FEATURE}
COVER_ART = {"desktop-pension-squad": DPS_COVER, "aion-2": AION_COVER,
             "gta-6": GTA_COVER, "rob-run": ROB_COVER,
             "path-of-exile-2": POE2_COVER, "dawn-of-war-4": POE2_COVER, "silver-palace": AION_COVER}
# Publishers already named in the footer. Official art needs a visible credit.
ART_OWNER = {
    "desktop-pension-squad": "storytaco",
    "aion-2": "NCSOFT",
    "gta-6": "Rockstar Games",
    "rob-run": "Kefir",
    "path-of-exile-2": "Grinding Gear Games",
    "dawn-of-war-4": "Games Workshop / Deep Silver",
    "silver-palace": "Elementa Games",
}
GSUB = {
    "desktop-pension-squad": {"en": "Steam — Free to play", "ru": "Steam — бесплатно"},
    "aion-2": {"en": "Global servers — 1&nbsp;live tool", "ru": "Глобальные серверы — 1&nbsp;инструмент"},
    "gta-6": {"en": "PS5 and Xbox Series&nbsp;— out since 19&nbsp;Nov&nbsp;2026", "ru": "PS5 и Xbox Series&nbsp;— вышла 19&nbsp;ноября&nbsp;2026"},
    "rob-run": {"en": "Steam Early Access — free", "ru": "Ранний доступ Steam — бесплатно"},
    "path-of-exile-2": {"en": "Steam — 1.0 live since 11&nbsp;Dec&nbsp;2026", "ru": "Steam — 1.0 вышла 11&nbsp;декабря&nbsp;2026"},
    "dawn-of-war-4": {"en": "Steam — out since 3&nbsp;Dec&nbsp;2026", "ru": "Steam — вышла 3&nbsp;декабря&nbsp;2026"},
    "silver-palace": {"en": "PC / PS5 / Mobile — out since 14&nbsp;Dec&nbsp;2026", "ru": "ПК / PS5 / Моб. — вышла 14&nbsp;декабря&nbsp;2026"},
}
PLANNED_HOME = {
    "desktop-pension-squad": {
        "en": "A craft-odds calculator and a drop finder are planned, after their tables are checked. There is no engraving planner here.",
        "ru": "Калькулятор крафта и поиск дропа — в планах, после проверки таблиц. Планировщика рун на сайте нет."},
}
GO_LABELS = {
    "dps-fuse-salvage-calculator": {"en": "Open the calculator", "ru": "Открыть калькулятор"},
    "dps-supply-rush-calculator": {"en": "Plan Supply Rush", "ru": "Открыть планировщик"},
    "aion-2-daily-tracker": {"en": "Open the tracker", "ru": "Открыть трекер"},
    "gta-6-storage-check": {"en": "Open the checker", "ru": "Открыть проверку"},
    "gta-6-launch-countdown": {"en": "Open the countdown", "ru": "Открыть отсчёт"},
    "silver-palace-pity-calculator": {"en": "Open pity calculator", "ru": "Открыть калькулятор"},
    "silver-palace-safe-codes": {"en": "Search 36 safe codes", "ru": "Найти код сейфа"},
}
ICONS = {
    "dps-fuse-salvage-calculator": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>',
    "dps-supply-rush-calculator": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M13 2 3 14h7l-1 8 10-12h-7l1-8z"/></svg>',
    "dps-wiki-search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
    "aion-2-daily-tracker": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "gta-6-launch-countdown": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
    "gta-6-storage-check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 12H2M16 6H2M16 18H2"/><rect x="16" y="4" width="6" height="4" rx="1"/><rect x="16" y="16" width="6" height="4" rx="1"/></svg>',
    "gta-6-editions": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3 4 8v8l8 5 8-5V8l-8-5z"/><path d="M12 13V3M4 8l8 5 8-5"/></svg>',
    "gta-6-compatibility": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 10h.01M10 10h4"/></svg>',
    "gta-6-wanted-evidence-helper": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
    "gta-6-ps5-frame-interpolation": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="6" width="11" height="8" rx="1.5"/><rect x="10" y="10" width="11" height="8" rx="1.5"/></svg>',
    "rob-run-federal-raid-countdown": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "rob-run-loot-profit-calculator": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h10"/></svg>',
    "rob-run-squad-loot-splitter": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="8" cy="9" r="2.2"/><circle cx="16" cy="9" r="2.2"/><path d="M4.5 18c.6-2.2 2.2-3.2 3.5-3.2s2.9 1 3.5 3.2M12.5 18c.6-2.2 2.2-3.2 3.5-3.2s2.9 1 3.5 3.2"/></svg>',
    "rob-run-server-status": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="6" rx="1"/><rect x="3" y="14" width="18" height="6" rx="1"/><path d="M7 7h.01M7 17h.01M12 7h6"/></svg>',
    "rob-run-wipe-planner": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4a3 3 0 0 1 6 0M9 11l2 2 4-4"/></svg>',
    "rob-run-kak-ubrat-lagi": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19V5"/><path d="M4 19h16"/><path d="M8 16V11"/><path d="M12 16V7"/><path d="M16 16v-6"/></svg>',
    "poe2-launch-countdown": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
    "poe2-class-selector": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="8" r="3.5"/><path d="M5 20c1-3.5 3.5-5 7-5s6 1.5 7 5"/></svg>',
    "poe2-resistance-calculator": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
    "dow4-last-stand-xp-calculator": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 20V10M18 20V4M6 20v-4"/></svg>',
    "silver-palace-pity-calculator": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>',
    "silver-palace-safe-codes": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>',
    "poe2-campaign-checklist": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4a3 3 0 0 1 6 0M9 11l2 2 4-4"/></svg>',
}
CHIP_ICONS = [
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
]

# Hero preview card (prototype): a light device mock showing the three live
# tools. Static copy — the numbers are the same figures the tools show.
HERO_VISUAL = {
    "en": (
        '<div class="hero-visual" aria-hidden="true"><div class="device">'
        '<div class="device-bar"><i></i><i></i><i></i><span>buffforge.com — fuse calculator</span></div>'
        '<div class="mini"><div class="lab">Desktop Pension Squad <b>LIVE</b></div>'
        '<div class="big">v1.0.11 <small>fusion table unchanged</small></div>'
        '<p class="note">Official client v1.0.11. Fusion odds remain the verified v1.0.9 Workshop table across all 10 brackets, plus pre-v1.0.8 diff and Upgrade Planner. Soul prices stay user-entered.</p>'
        '<div class="odds-row"><div class="odds-pill"><em>Epic → Leg.</em><strong>80.00%</strong></div>'
        '<div class="odds-pill"><em>Leg. → Imm.</em><strong>50.00%</strong></div>'
        '<div class="odds-pill"><em>9 items →</em><strong>1 fuse</strong></div></div></div>'
        '<div class="mini"><div class="lab">AION 2 daily reset <b>07:00 UTC</b></div>'
        '<div class="big">Live <small>countdown · local ticks</small></div>'
        '<p class="note">Duties clear themselves at reset. Stored in this browser only.</p></div>'
        '<div class="mini"><div class="lab">GTA 6 storage <b>212 GB</b></div>'
        '<div class="big">Check <small>free space vs PlayStation figure</small></div>'
        '<div class="bar"><span></span></div>'
        '<p class="note">Official minimum free space. Out since 19 Nov 2026.</p></div>'
        '</div></div>'
    ),
    "ru": (
        '<div class="hero-visual" aria-hidden="true"><div class="device">'
        '<div class="device-bar"><i></i><i></i><i></i><span>buffforge.com — калькулятор слияния</span></div>'
        '<div class="mini"><div class="lab">Desktop Pension Squad <b>LIVE</b></div>'
        '<div class="big">v1.0.11 <small>таблица слияния без изменений</small></div>'
        '<p class="note">Официальный клиент v1.0.11. Шансы слияния остаются проверенной таблицей Workshop v1.0.9 по всем 10 диапазонам, плюс сравнение с до v1.0.8 и планировщик цели. Цены Soul вводит игрок.</p>'
        '<div class="odds-row"><div class="odds-pill"><em>Epic → Leg.</em><strong>80.00%</strong></div>'
        '<div class="odds-pill"><em>Leg. → Imm.</em><strong>50.00%</strong></div>'
        '<div class="odds-pill"><em>9 шт. →</em><strong>1 слияние</strong></div></div></div>'
        '<div class="mini"><div class="lab">AION 2, ежедневный сброс <b>07:00 UTC</b></div>'
        '<div class="big">Live <small>таймер · локальные отметки</small></div>'
        '<p class="note">Отметки сбрасываются сами. Хранятся только в этом браузере.</p></div>'
        '<div class="mini"><div class="lab">GTA 6, место на диске <b>212 GB</b></div>'
        '<div class="big">Check <small>свободное место и цифра PlayStation</small></div>'
        '<div class="bar"><span></span></div>'
        '<p class="note">Официальный минимум свободного места. Вышла 19 ноября 2026.</p></div>'
        '</div></div>'
    ),
}


def featured_card(lang, tool, feature=False):
    c = HOME_COPY[lang]
    game = GAMES_DATA[tool["game"]]
    cls = GAME_CLS[tool["game"]]
    title = (tool.get("cardTitle") or {}).get(lang) or tool["title"][lang]
    blurb = (tool.get("cardBlurb") or {}).get(lang) or tool["blurb"][lang]
    go = GO_LABELS.get(tool["id"], {}).get(lang, c["open"])
    if tool["status"] == "live":
        status = "Live" if lang == "en" else "Доступно"
    else:
        status = "Unverified" if lang == "en" else "Не проверено"
    extra = " fcard-feature" if feature else ""
    return (
        '<a class="fcard%s" href="%s">'
        '<div class="fcard-media %s"><div class="art">%s</div></div>'
        '<div class="fcard-body"><div class="tag %s">%s &middot; %s</div>'
        '<h3>%s</h3><p>%s</p>'
        '<span class="go">%s %s</span></div></a>'
        % (extra, tool_url(lang, tool), cls, FEATURE_ART[tool["game"]],
           cls, game["name"][lang], status, title, blurb, go, ARROW_SVG)
    )


def tool_row(lang, t):
    open_l = "Open" if lang == "en" else "Открыть"
    return (
        '<a class="tool-row" href="%s">'
        '<span class="tool-ico" aria-hidden="true">%s</span>'
        '<span><span class="t-name">%s %s</span>'
        '<span class="t-blurb">%s</span></span>'
        '<span class="t-go">%s %s</span></a>'
        % (tool_url(lang, t),
           ICONS.get(t["id"], ICONS["dps-fuse-salvage-calculator"]),
           t["title"][lang], badge(lang, t), t["blurb"][lang], open_l, ARROW_SVG)
    )


def game_block(lang, game):
    c = HOME_COPY[lang]
    tools = tools_for(game["id"])
    rows = "".join(tool_row(lang, t) for t in tools)
    hub = game["hub"] if "hub" in game else {"en": "/%s/" % game["slug"], "ru": "/ru/%s/" % game["slug"]}
    planned = PLANNED_HOME.get(game["id"], {}).get(lang, "")
    planned_html = '<p class="planned">%s</p>' % planned if planned else ""
    short = GAMES[game["id"]].get("short", game["name"][lang])
    return (
        '<article class="game-panel" id="%s">'
        '<div class="game-cover %s"><div class="art">%s</div>'
        '<div class="gname">%s</div><div class="gsub">%s</div></div>'
        '<div class="game-body"><div class="head"><h3>%s</h3>'
        '<a class="view-all" href="%s">%s %s</a></div>'
        '<p class="tagline">%s</p>%s%s</div></article>'
        % (game["slug"], GAME_CLS[game["id"]], COVER_ART[game["id"]],
           short, GSUB[game["id"]][lang], game["name"][lang],
           hub[lang], game_anchor(lang, game), ARROW_SVG,
           game["tagline"][lang], rows, planned_html)
    )


def home_page(lang):
    import html as _html
    import json as _json

    c = HOME_COPY[lang]
    is_ru = (lang == "ru")
    prefix = "/ru" if is_ru else ""

    live_tools = [t for t in TOOLS if t.get("status") == "live"]
    live_guides = [
        g for g in GUIDES
        if g.get("status") == "live"
        and (g.get("langs") is None or lang in g.get("langs"))
        and lang in (g.get("title") or {})
    ]

    preferred_order = ["silver-palace", "path-of-exile-2", "aion-2", "desktop-pension-squad", "rob-run", "gta-6", "dawn-of-war-4"]
    games_sorted = sorted(
        game_order(lang),
        key=lambda g: preferred_order.index(g["id"]) if g["id"] in preferred_order else 99
    )

    ui = {
        "en": {
            "crest": "BuffForge Gaming Portal",
            "crest_live": "● 1.0 LIVE",
            "h1": 'Game Tools, Trackers &amp; <em>Calculators</em>',
            "sub": "Live timers, calculators, and verified guides organized by game — zero ads, zero logins, every figure backed by a public source.",
            "search_ph": "Search tools and guides (PoE 2, resistance, wipe, fuse, GTA 6)...",
            "search_btn": "Search",
            "m_poe": "PoE 2 1.0 Launch",
            "m_tools": "Live Tools",
            "m_guides": "Guides",
            "m_aion": "AION 2 Reset",
            "spot_hd": "Featured Spotlight",
            "chart_hd": "PoE 2 1.0 · 26 Ascendancies",
            "chart_note": "Breakdown of all 26 Path of Exile 2 1.0 ascendancies across attribute archetypes, including Duelist and Shadow.",
            "lb_hd": "Top Tools & Guides",
            "sc_h": "What's Inside BuffForge",
            "sc_sub": "Click any tool on the left to preview its live focus and jump straight in.",
            "sc_open": "Open tool →",
            "lab_q_hd": "Quick Matcher · Pick Your PoE 2 1.0 Starter",
            "lab_q_p": "Pick your preferred combat feel for an instant 1.0 class match:",
            "lab_g_hd": "Quick Check · GTA 6 Console Free Space",
            "lab_g_p": "Slide your console free space (PlayStation 212 GB minimum):",
            "dir_h": "Browse All Tools & Guides",
            "dir_sub": "Filter by game or type — every page is free and requires no login.",
            "all_games": "All games",
            "t_all": "All", "t_tools": "Tools", "t_guides": "Guides",
            "k_tool": "Tool", "k_guide": "Guide",
            "open_short": "Open ↗", "read_short": "Read ↗",
            "no_hits": "No matching tools or guides.",
            "reset_btn": "Show all items",
            "gta_ok": "Ready to install — comfortable headroom above 230 GB.",
            "gta_warn": "Meets the 212 GB minimum, but tight for patches (230 GB+ recommended).",
            "gta_bad": "Not enough space — free up at least {need} GB to meet 212 GB.",
        },
        "ru": {
            "crest": "Игровой портал BuffForge",
            "crest_live": "● 1.0 ВЫШЛА",
            "h1": 'Игровые инструменты, трекеры и <em>калькуляторы</em>',
            "sub": "Живые таймеры, калькуляторы и гайды по играм — без рекламы и регистрации, каждая цифра подтверждена открытым источником.",
            "search_ph": "Поиск по инструментам и гайдам (PoE 2, вайп, слияние, GTA 6)...",
            "search_btn": "Найти",
            "m_poe": "Релиз PoE 2 1.0",
            "m_tools": "Инструментов",
            "m_guides": "Гайдов",
            "m_aion": "Сброс AION 2",
            "spot_hd": "В фокусе · Карусель",
            "chart_hd": "PoE 2 1.0 · 26 восхождений",
            "chart_note": "Распределение всех 26 восхождений Path of Exile 2 1.0 по характеристикам, включая Дуэлянта и Тень.",
            "lb_hd": "Популярные инструменты",
            "sc_h": "Что внутри BuffForge",
            "sc_sub": "Нажмите на любой инструмент слева, чтобы посмотреть детали и перейти к нему.",
            "sc_open": "Открыть →",
            "lab_q_hd": "Быстрый подбор · Старт в PoE 2 1.0",
            "lab_q_p": "Выберите удобный стиль боя для рекомендации класса в 1.0:",
            "lab_g_hd": "Быстрая проверка · Место под GTA 6",
            "lab_g_p": "Укажите свободное место на консоли (минимум PlayStation 212 ГБ):",
            "dir_h": "Все инструменты и гайды",
            "dir_sub": "Фильтруйте по игре или типу — всё бесплатно и без входа.",
            "all_games": "Все игры",
            "t_all": "Всё", "t_tools": "Инструменты", "t_guides": "Гайды",
            "k_tool": "Инструмент", "k_guide": "Гайд",
            "open_short": "Открыть ↗", "read_short": "Читать ↗",
            "no_hits": "Ничего не найдено.",
            "reset_btn": "Показать всё",
            "gta_ok": "Места достаточно — есть запас свыше 230 ГБ.",
            "gta_warn": "Проходит минимум 212 ГБ, но впритык для патчей (лучше 230+ ГБ).",
            "gta_bad": "Не хватает места — освободите минимум {need} ГБ до порога 212 ГБ.",
        },
    }[lang]

    # Top Game Switcher Strip
    gtabs_html = "".join(
        '<a class="v3-gtab%s" href="%s/%s/"><img src="/assets/games/%s-cover.jpg" alt="">%s</a>'
        % (" active" if i == 0 else "", prefix, g["slug"], g["slug"], g["name"][lang])
        for i, g in enumerate(games_sorted)
    )
    gstrip_html = (
        '<div class="v3-gstrip-wrap"><div class="v3-gstrip">'
        '<div class="v3-gtabs">%s</div>'
        '<div class="v3-gstrip-meta"><span>PoE 2 1.0: <b data-live="poe-short">--d --h</b></span></div>'
        '</div></div>' % gtabs_html
    )

    # Centered Bright Hero
    search_svg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
    hero_html = (
        '<section class="v3-hero">'
        '<img class="v3-hero-art" src="/assets/games/path-of-exile-2-wide.jpg" alt="%s">'
        '<div class="v3-hero-in">'
        '<div class="v3-crest"><img src="/assets/games/path-of-exile-2-cover.jpg" alt="">'
        '<span>%s</span><span class="live">%s</span></div>'
        '<h1>%s</h1><p class="v3-hero-sub">%s</p>'
        '<div class="v3-search-wrap"><div class="v3-search">%s'
        '<input id="v3-q" type="search" placeholder="%s" autocomplete="off" aria-label="%s">'
        '<button id="v3-q-btn" type="button">%s</button></div>'
        '<div class="v3-search-drop" id="v3-drop"></div></div>'
        '<div class="v3-metrics">'
        '<a class="v3-mpill" href="%s/path-of-exile-2/launch-countdown/"><span>%s</span><strong class="hot" data-live="poe-short">--d --h --m</strong></a>'
        '<a class="v3-mpill" href="#games"><span>%s</span><strong>%d</strong></a>'
        '<a class="v3-mpill" href="#games"><span>%s</span><strong>%d</strong></a>'
        '<a class="v3-mpill" href="%s/aion-2/daily-tracker/"><span>%s</span><strong data-live="aion-daily">--:--:--</strong></a>'
        '</div>'
        '<p class="art-credit">%s</p>'
        '</div></section>'
        % (("Официальный арт Path of Exile 2" if is_ru else "Path of Exile 2 official key art"),
           ui["crest"], ui["crest_live"], ui["h1"], ui["sub"],
           search_svg, ui["search_ph"], ui["search_ph"], ui["search_btn"],
           prefix, ui["m_poe"], ui["m_tools"], len(live_tools),
           ui["m_guides"], len(live_guides), prefix, ui["m_aion"],
           ("Официальные изображения © Grinding Gear Games, Rockstar Games, Kefir, storytaco и NCSOFT."
            if is_ru else
            "Official art © Grinding Gear Games, Rockstar Games, Kefir, storytaco and NCSOFT.")))

    # ExitLag-style Continuous Game Cover Marquee
    mq_cards = []
    for g in games_sorted:
        tc = len(tools_for(g["id"]))
        gc = len(guides_for(g["id"], lang))
        badge_txt = ("%dT · %dG" % (tc, gc)) if gc else ("%d %s" % (tc, ("Tool" if tc == 1 else "Tools") if not is_ru else "инстр."))
        mq_cards.append(
            '<a class="v3-mq-card" href="%s/%s/"><img src="/assets/games/%s-wide.jpg" alt="%s" loading="lazy">'
            '<div class="v3-mq-b"><strong>%s</strong><span>%s</span></div></a>'
            % (prefix, g["slug"], g["slug"], _html.escape(g["name"][lang], quote=True), g["name"][lang], badge_txt)
        )
    mq_html = '<div class="v3-marquee" aria-label="Games"><div class="v3-mq-track">%s%s</div></div>' % ("".join(mq_cards), "".join(mq_cards))

    # Bento Row: Spotlight Carousel + Data Distribution Bar Chart + Ranked Top Tools Leaderboard
    spots = [
        {
            "img": "/assets/games/path-of-exile-2-wide.jpg",
            "alt": "Официальный арт Path of Exile 2" if is_ru else "Path of Exile 2 official key art",
            "credit": "© Grinding Gear Games",
            "tag": "PILLAR GUIDE" if not is_ru else "ПОЛНЫЙ ГАЙД",
            "t": "Path of Exile 2 1.0 Full Release Guide (Dec 11)" if not is_ru else "Гайд по релизу Path of Exile 2 1.0 (11 декабря)",
            "d": "All 10 classes & 26 ascendancies, Duelist & Shadow, Acts 5–6, Conquerors league, and EA wipe rules." if not is_ru else "Все 10 классов и 26 восхождений, Дуэлянт и Тень, акты 5–6, лига Conquerors и правила переноса.",
            "u": "%s/path-of-exile-2/1-0-full-release-guide/" % prefix,
        },
        {
            "img": "/assets/rob-run/lag-hero.webp",
            "alt": "Ограбление в ROB RUN: игрок с сумкой у стойки, в углу мини-карта." if is_ru else "A heist in ROB RUN: a player with a bag at the counter, mini-map in the corner.",
            "credit": "© Kefir",
            "tag": "FIELD GUIDE" if not is_ru else "ПРАКТИКА",
            "t": "ROB RUN Lag & High Ping Guide" if not is_ru else "ROB RUN: как убрать лаги и высокий пинг",
            "d": "EU region routing, free fixes to try first, and how game boosters differ in real matches." if not is_ru else "Регион EU, что сделать бесплатно и чем отличаются ускорители на практике.",
            "u": "%s/rob-run/%s/" % (prefix, "kak-ubrat-lagi" if is_ru else "lag-and-high-ping"),
        },
        {
            "img": "/assets/games/gta-6-wide.jpg",
            "alt": "Официальный арт GTA 6" if is_ru else "GTA 6 official key art",
            "credit": "© Rockstar Games",
            "tag": "TECH GUIDE" if not is_ru else "ГАЙД PS5",
            "t": "GTA 6 60 FPS on PS5 via Remote Play" if not is_ru else "60 FPS в GTA 6 на PS5 через Remote Play",
            "d": "No native 60 FPS mode on PS5 — how a free Windows frame-interpolation app smooths PC play." if not is_ru else "На PS5 нет режима 60 FPS — как бесплатная программа на Windows сглаживает картинку.",
            "u": "%s/gta-6/60-fps-ps5/" % prefix,
        },
    ]

    chart_bars = [
        ("STR / DEX", 5, 83),
        ("DEX / INT", 5, 83),
        ("DEX", 5, 83),
        ("INT", 6, 100),
        ("STR", 3, 50),
        ("STR / INT", 2, 33),
    ]
    bars_html = "".join(
        '<div class="v3-bar-row"><span>%s</span><div class="v3-bar-track"><div class="v3-bar-fill" style="width:%d%%"></div></div><b>%d</b></div>'
        % (lbl, pct, val) for lbl, val, pct in chart_bars
    )

    lb_items = [
        ("#1", "/assets/games/path-of-exile-2-cover.jpg", "PoE 2 1.0 Full Guide" if not is_ru else "Гайд PoE 2 1.0", "Path of Exile 2", "NEW", "%s/path-of-exile-2/1-0-full-release-guide/" % prefix),
        ("#2", "/assets/games/desktop-pension-squad-cover.jpg", "DPS Fuse Calculator V2" if not is_ru else "Калькулятор слияния DPS V2", "v1.0.11 client · fusion odds unchanged" if not is_ru else "Клиент v1.0.11 · шансы слияния без изменений", "v1.0.11", "%s/desktop-pension-squad/fuse-salvage-calculator/" % prefix),
        ("#3", "/assets/games/rob-run-cover.jpg", "ROB RUN Wipe Planner" if not is_ru else "Планировщик вайпа ROB RUN", "7-day Federal Raid" if not is_ru else "Облава раз в 7 дней", "7D", "%s/rob-run/wipe-planner/" % prefix),
        ("#4", "/assets/games/gta-6-cover.jpg", "GTA 6 Storage Check" if not is_ru else "Проверка места GTA 6", "PS5 & Xbox Series X|S", "212 GB", "%s/gta-6/storage-check/" % prefix),
    ]
    lb_html = "".join(
        '<a class="v3-lb-item" href="%s"><span class="v3-rank">%s</span><img src="%s" alt="" loading="lazy">'
        '<span><strong>%s</strong><small>%s</small></span><span class="v3-lb-tag">%s</span></a>'
        % (u, r, img, t, s, tag) for r, img, t, s, tag, u in lb_items
    )

    bento_html = (
        '<section id="bf-recent-bar" style="display:none;margin:0 0 20px"><div style="padding:12px 16px;border-radius:14px;background:#fff;border:1px solid var(--line,#e2e8f0);box-shadow:0 2px 8px rgba(15,23,42,.04);display:flex;align-items:center;justify-content:space-between;gap:12px"><div style="flex:1;min-width:0;display:flex;flex-wrap:wrap;align-items:center;gap:8px"><span style="font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:var(--accent,#e11d48);white-space:nowrap" id="bf-recent-lbl"></span><div id="bf-recent-links" style="display:flex;flex-wrap:wrap;gap:8px"></div></div><button type="button" id="bf-recent-clear" style="flex-shrink:0;background:none;border:none;color:var(--muted,#64748b);font-size:12px;font-weight:600;cursor:pointer;text-decoration:underline;padding:4px 2px;white-space:nowrap"></button></div></section><script>(function(){try{var lang=location.pathname.indexOf("/ru/")===0?"ru":"en";var raw=JSON.parse(localStorage.getItem("bf_recent_tools_v1")||"[]");if(!Array.isArray(raw))return;var items=raw.filter(function(x){return x&&x.l===lang;}).slice(0,4);if(!items.length)return;var bar=document.getElementById("bf-recent-bar"),box=document.getElementById("bf-recent-links"),lbl=document.getElementById("bf-recent-lbl"),clr=document.getElementById("bf-recent-clear");if(!bar||!box)return;lbl.textContent=lang==="ru"?"Недавно открытые:":"Recently used:";clr.textContent=lang==="ru"?"Очистить":"Clear";box.innerHTML=items.map(function(x){return \'<a href="\'+x.p+\'" style="display:inline-flex;align-items:center;padding:5px 11px;border-radius:999px;background:#f8fafc;border:1px solid #cbd5e1;font-size:13px;font-weight:600;color:#0f172a;text-decoration:none">\'+x.t+\' \u2192</a>\';}).join("");bar.style.display="block";clr.addEventListener("click",function(){localStorage.removeItem("bf_recent_tools_v1");bar.style.display="none";});}catch(e){}})();</script><section class="v3-bento" id="featured">'
        '<article class="v3-card"><div class="v3-card-hd"><h2>%s</h2><span class="sub" id="v3-sidx">01 / 03</span></div>'
        '<div class="v3-spot-media"><img id="v3-simg" src="%s" alt="%s"><span class="v3-spot-tag" id="v3-stag">%s</span>'
        '<span class="v3-img-credit" id="v3-scredit">%s</span>'
        '<div class="v3-spot-nav"><button type="button" id="v3-sprev" aria-label="Prev">‹</button><button type="button" id="v3-snext" aria-label="Next">›</button></div></div>'
        '<div class="v3-spot-body"><div><h3 id="v3-stitle">%s</h3><p id="v3-sdesc">%s</p></div>'
        '<div class="v3-spot-foot"><div class="v3-dots" id="v3-dots">'
        '<button class="v3-dot active" type="button" data-si="0" aria-label="1"></button>'
        '<button class="v3-dot" type="button" data-si="1" aria-label="2"></button>'
        '<button class="v3-dot" type="button" data-si="2" aria-label="3"></button>'
        '</div><a class="v3-link" id="v3-slink" href="%s">%s</a></div></div></article>'
        '<article class="v3-card"><div class="v3-card-hd"><h2>%s</h2><span class="sub">DATA</span></div>'
        '<div class="v3-chart-body"><div class="v3-bars">%s</div><p class="v3-chart-note">%s</p></div></article>'
        '<article class="v3-card"><div class="v3-card-hd"><h2>%s</h2><span class="sub">RANKED</span></div>'
        '<div class="v3-lb">%s</div></article>'
        '</section>'
        % (ui["spot_hd"], spots[0]["img"], _html.escape(spots[0]["alt"], quote=True), spots[0]["tag"], spots[0]["credit"], spots[0]["t"], spots[0]["d"], spots[0]["u"], ui["read_short"],
           ui["chart_hd"], bars_html, ui["chart_note"], ui["lb_hd"], lb_html)
    )

    # Interactive "What's Inside" Split Showcase
    sc_items = [
        {
            "tab": "01. PoE 2 Class Selector" if not is_ru else "01. Подборщик классов PoE 2",
            "badge": "PoE 2",
            "desc": "Match your combat style across Early Access classes & 1.0 Duelist/Shadow." if not is_ru else "Подбор класса по стилю игры с учётом Дуэлянта и Тени из 1.0.",
            "img": "/assets/games/path-of-exile-2-wide.jpg",
            "alt": "Официальный арт Path of Exile 2" if is_ru else "Path of Exile 2 official key art",
            "credit": "© Grinding Gear Games",
            "ov_t": "PoE 2 Class Selector · 10 Classes" if not is_ru else "Подборщик классов PoE 2 · 10 классов",
            "ov_s": "Reviewed 2026-11-26 · No login" if not is_ru else "Проверено 26.11.2026 · Без входа",
            "chips": ["Melee / Ranged / Minion", "1.0 Duelist & Shadow"] if not is_ru else ["Ближний / Дальний / Призыв", "Дуэлянт и Тень 1.0"],
            "u": "%s/path-of-exile-2/class-selector/" % prefix,
        },
        {
            "tab": "02. PoE 2 Resistance Calculator" if not is_ru else "02. Калькулятор резистов PoE 2",
            "badge": "PoE 2",
            "desc": "Compare uncapped gear swaps and campaign penalties without double-counting." if not is_ru else "Расчёт сопротивлений и замены вещей с учётом штрафов кампании.",
            "img": "/assets/games/path-of-exile-2-wide.jpg",
            "alt": "Официальный арт Path of Exile 2" if is_ru else "Path of Exile 2 official key art",
            "credit": "© Grinding Gear Games",
            "ov_t": "PoE 2 Resistance Calculator" if not is_ru else "Калькулятор сопротивлений PoE 2",
            "ov_s": "Fire / Cold / Lightning / Chaos caps" if not is_ru else "Капы огня, холода, молнии и хаоса",
            "chips": ["Campaign penalties", "Instant gear swap diff"] if not is_ru else ["Штрафы кампании", "Сравнение замены вещей"],
            "u": "%s/path-of-exile-2/resistance-calculator/" % prefix,
        },
        {
            "tab": "03. ROB RUN Wipe & Lag Suite" if not is_ru else "03. ROB RUN: вайп и лаги",
            "badge": "ROB RUN",
            "desc": "7-day Federal Raid countdown, wipe checklist, jail calculator & EU ping guide." if not is_ru else "Таймер облавы, чек-лист вайпа, калькулятор срока и гайд по пингу.",
            "img": "/assets/rob-run/lag-hero.webp",
            "alt": "Ограбление в ROB RUN: игрок с сумкой у стойки, в углу мини-карта." if is_ru else "A heist in ROB RUN: a player with a bag at the counter, mini-map in the corner.",
            "credit": "© Kefir",
            "ov_t": "ROB RUN Wipe Planner & Lag Guide" if not is_ru else "Планировщик вайпа и гайд по лагам",
            "ov_s": "Kefir official FAQ & real EU tests" if not is_ru else "Официальный FAQ Kefir и тесты EU",
            "chips": ["7-day raid cycle", "EU low-ping fixes"] if not is_ru else ["Цикл 7 дней", "Оптимизация EU пинга"],
            "u": "%s/rob-run/wipe-planner/" % prefix,
        },
        {
            "tab": "04. GTA 6 Storage & 60 FPS" if not is_ru else "04. GTA 6: место и 60 FPS",
            "badge": "GTA 6",
            "desc": "Check the official 212 GB PlayStation minimum and Remote Play 60 FPS setup." if not is_ru else "Проверка официального минимума 212 ГБ и настройка 60 FPS на ПК.",
            "img": "/assets/games/gta-6-wide.jpg",
            "alt": "Официальный арт GTA 6" if is_ru else "GTA 6 official key art",
            "credit": "© Rockstar Games",
            "ov_t": "GTA 6 Storage Check & 60 FPS Guide" if not is_ru else "Проверка места GTA 6 и 60 FPS",
            "ov_s": "Out since 19 Nov 2026 · PS5 / Xbox" if not is_ru else "Вышла 19 ноя 2026 · PS5 / Xbox",
            "chips": ["212 GB minimum check", "PS5 Remote Play 60 FPS"] if not is_ru else ["Минимум 212 ГБ", "Remote Play 60 FPS"],
            "u": "%s/gta-6/storage-check/" % prefix,
        },
    ]
    sc_tabs_html = "".join(
        '<button class="v3-sc-tab%s" type="button" data-sc="%d"><div class="v3-sc-top"><strong>%s</strong><span class="v3-sc-badge">%s</span></div><p>%s</p></button>'
        % (" active" if i == 0 else "", i, it["tab"], it["badge"], it["desc"])
        for i, it in enumerate(sc_items)
    )
    showcase_html = (
        '<div class="v3-sec-hd"><div><p class="sec-label">SHOWCASE</p><h2>%s</h2><p>%s</p></div></div>'
        '<section class="v3-showcase">'
        '<div class="v3-sc-tabs" id="v3-sc-tabs">%s</div>'
        '<div class="v3-sc-stage"><div class="v3-sc-img"><img id="v3-sc-img" src="%s" alt="%s">'
        '<span class="v3-img-credit" id="v3-sc-credit">%s</span>'
        '<div class="v3-sc-ov"><div><strong id="v3-sc-ovt">%s</strong><span id="v3-sc-ovs">%s</span></div>'
        '<span class="badge live">LIVE</span></div></div>'
        '<div class="v3-sc-foot"><div class="v3-sc-chips" id="v3-sc-chips">%s</div>'
        '<a class="btn btn-primary" id="v3-sc-cta" href="%s">%s</a></div></div>'
        '</section>'
        % (ui["sc_h"], ui["sc_sub"], sc_tabs_html, sc_items[0]["img"],
           _html.escape(sc_items[0]["alt"], quote=True), sc_items[0]["credit"],
           sc_items[0]["ov_t"], sc_items[0]["ov_s"],
           "".join('<span class="v3-sc-chip">%s</span>' % ch for ch in sc_items[0]["chips"]),
           sc_items[0]["u"], ui["sc_open"])
    )

    # Interactive Mini-Lab (PoE 2 Quick Class Matcher + GTA 6 Storage Slider)
    q_opts = [
        ("melee", "⚔️ Agile Melee / Swords" if not is_ru else "⚔️ Быстрый ближний бой / Мечи"),
        ("assassin", "🗡️ Stealth / Daggers & Traps" if not is_ru else "🗡️ Кинжалы и ловушки"),
        ("ranged", "🏹 Fast Ranged / Clear Speed" if not is_ru else "🏹 Дальний бой и скорость"),
        ("safe", "🛡️ Tanky / Beginner-Friendly" if not is_ru else "🛡️ Танковость и простота"),
    ]
    q_map = {
        "melee": ("<strong>Pick: Duelist (New in 1.0)</strong> — Swords, parries, and fluid melee mobility." if not is_ru else "<strong>Выбор: Дуэлянт (новинка 1.0)</strong> — мечи, парирование и высокая мобильность."),
        "assassin": ("<strong>Pick: Shadow (New in 1.0)</strong> — Daggers, traps, and high-crit stealth bursts." if not is_ru else "<strong>Выбор: Тень (новинка 1.0)</strong> — кинжалы, ловушки и взрывной крит-урон."),
        "ranged": ("<strong>Pick: Ranger or Mercenary</strong> — Top-tier kiting and ranged clear speed." if not is_ru else "<strong>Выбор: Охотница или Наёмник</strong> — быстрая зачистка на дистанции."),
        "safe": ("<strong>Pick: Warrior or Witch</strong> — High armor slams or minion meat-shields." if not is_ru else "<strong>Выбор: Воин или Ведьма</strong> — максимальная выживаемость для старта."),
    }
    lab_html = (
        '<section class="v3-lab-grid">'
        '<article class="v3-card"><div class="v3-card-hd"><h2>%s</h2><span class="sub">INTERACTIVE</span></div>'
        '<div class="v3-lab-body"><p style="margin:0 0 8px;font-size:15px;color:var(--body)">%s</p>'
        '<div class="v3-qopts" id="v3-qopts">%s</div>'
        '<div class="v3-qres" id="v3-qres">%s</div></div></article>'
        '<article class="v3-card"><div class="v3-card-hd"><h2>%s</h2><span class="sub">212 GB MIN</span></div>'
        '<div class="v3-lab-body"><div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:8px">'
        '<span style="font-size:15px;color:var(--body)">%s</span>'
        '<strong id="v3-gval" style="font-family:var(--mono);font-size:20px;color:var(--ink)">240 GB</strong></div>'
        '<input id="v3-grng" type="range" min="100" max="400" step="5" value="240" style="width:100%%;accent-color:#E11D48;cursor:pointer;margin:6px 0 14px">'
        '<div class="v3-qres" id="v3-gres">%s</div></div></article>'
        '</section>'
        % (ui["lab_q_hd"], ui["lab_q_p"],
           "".join('<button class="v3-qbtn%s" type="button" data-q="%s">%s</button>' % (" active" if i == 0 else "", k, l) for i, (k, l) in enumerate(q_opts)),
           q_map["melee"], ui["lab_g_hd"], ui["lab_g_p"], ui["gta_ok"])
    )

    # Full Filterable Directory
    ordered_items = []
    for g in games_sorted:
        for gd in guides_for(g["id"], lang):
            ordered_items.append(("guide", g, gd))
        for tl in tools_for(g["id"]):
            if tl.get("status") == "live":
                ordered_items.append(("tool", g, tl))

    dir_cards, search_index = [], []
    for kind, g, item in ordered_items:
        href = guide_url(lang, item) if kind == "guide" else tool_url(lang, item)
        title = item["title"][lang] if kind == "guide" else ((item.get("cardTitle") or {}).get(lang) or item["title"][lang])
        blurb = item["blurb"][lang] if kind == "guide" else ((item.get("cardBlurb") or {}).get(lang) or item["blurb"][lang])
        rev = item.get("updated") or item.get("dataReviewed") or ""
        klbl = ui["k_guide"] if kind == "guide" else ui["k_tool"]
        albl = ui["read_short"] if kind == "guide" else ui["open_short"]
        qtxt = ("%s %s %s %s" % (g["name"][lang], title, blurb, klbl)).lower()
        search_index.append({"t": title, "g": g["name"][lang], "k": klbl, "u": href, "q": qtxt})
        dir_cards.append(
            '<a class="v3-dir-card" href="%s" data-game="%s" data-kind="%s" data-q="%s">'
            '<div><div class="v3-dir-top"><span class="v3-dir-game">%s</span><span class="v3-dir-kind">%s</span></div>'
            '<h3>%s</h3><p>%s</p></div>'
            '<div class="v3-dir-foot"><span>%s</span><b>%s</b></div></a>'
            % (href, g["id"], kind, _html.escape(qtxt, quote=True), g["name"][lang], klbl, title, blurb, rev, albl)
        )

    pills = ['<button class="v3-pill active" type="button" data-game="all">%s (%d)</button>' % (ui["all_games"], len(ordered_items))]
    for g in games_sorted:
        cnt = len([x for x in ordered_items if x[1]["id"] == g["id"]])
        pills.append('<button class="v3-pill" type="button" data-game="%s">%s (%d)</button>' % (g["id"], g["name"][lang], cnt))

    dir_html = (
        '<section id="games"><div class="v3-sec-hd"><div><p class="sec-label">DIRECTORY</p><h2>%s</h2><p>%s</p></div></div>'
        '<div class="v3-filter-bar"><div class="v3-pills">%s</div>'
        '<div class="v3-seg"><button class="v3-seg-btn active" type="button" data-kind="all">%s</button>'
        '<button class="v3-seg-btn" type="button" data-kind="tool">%s (%d)</button>'
        '<button class="v3-seg-btn" type="button" data-kind="guide">%s (%d)</button></div></div>'
        '<div class="v3-dir-grid">%s<div class="v3-dir-empty" id="v3-dir-empty"><p>%s</p>'
        '<button class="btn btn-secondary" type="button" id="v3-dir-reset">%s</button></div></div></section>'
        % (ui["dir_h"], ui["dir_sub"], "".join(pills), ui["t_all"], ui["t_tools"], len(live_tools),
           ui["t_guides"], len(live_guides), "".join(dir_cards), ui["no_hits"], ui["reset_btn"])
    )

    faq_items = "".join(
        '<details%s><summary><h3>%s</h3><span class="plus" aria-hidden="true">'
        '<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6">'
        '<path d="M6 1v10M1 6h10"/></svg></span></summary><p>%s</p></details>'
        % (" open" if i == 0 else "", q, a) for i, (q, a) in enumerate(c["faq"])
    )

    cfg = _json.dumps({
        "items": search_index, "spots": spots, "sc": sc_items, "qmap": q_map,
        "noHits": ui["no_hits"], "gtaOk": ui["gta_ok"], "gtaWarn": ui["gta_warn"], "gtaBad": ui["gta_bad"],
    }, ensure_ascii=False)

    script_html = (
        '<script>(function(){var C=%s,POE=Date.UTC(2026,11,11,19,0,0);'
        'function pad(n){return n<10?"0"+n:""+n;}'
        'function tick(){var now=Date.now(),d1=Math.max(0,POE-now);'
        'var liveLbl=location.pathname.indexOf("/ru/")===0?"Вышла":"Live";'
        'var p=d1<=0?liveLbl:(Math.floor(d1/86400000)+"d "+pad(Math.floor((d1%%86400000)/3600000))+"h "+pad(Math.floor((d1%%3600000)/60000))+"m");'
        'document.querySelectorAll("[data-live=poe-short]").forEach(function(e){e.textContent=p;});'
        'var dt=new Date(now),nxt=Date.UTC(dt.getUTCFullYear(),dt.getUTCMonth(),dt.getUTCDate(),7,0,0);if(nxt<=now)nxt+=86400000;'
        'var ad=nxt-now,as=pad(Math.floor(ad/3600000))+":"+pad(Math.floor((ad%%3600000)/60000))+":"+pad(Math.floor((ad%%60000)/1000));'
        'document.querySelectorAll("[data-live=aion-daily]").forEach(function(e){e.textContent=as;});}'
        'tick();setInterval(tick,1000);'
        'var si=0;function setS(i){si=(i+C.spots.length)%%C.spots.length;var s=C.spots[si];'
        'var simg=document.getElementById("v3-simg");simg.src=s.img;simg.alt=s.alt;'
        'document.getElementById("v3-scredit").textContent=s.credit;'
        'document.getElementById("v3-stag").textContent=s.tag;'
        'document.getElementById("v3-stitle").textContent=s.t;document.getElementById("v3-sdesc").textContent=s.d;'
        'document.getElementById("v3-slink").href=s.u;document.getElementById("v3-sidx").textContent="0"+(si+1)+" / 0"+C.spots.length;'
        'document.querySelectorAll("#v3-dots .v3-dot").forEach(function(d,k){d.classList.toggle("active",k===si);});}'
        'document.getElementById("v3-sprev").addEventListener("click",function(){setS(si-1);});'
        'document.getElementById("v3-snext").addEventListener("click",function(){setS(si+1);});'
        'document.querySelectorAll("#v3-dots .v3-dot").forEach(function(d){d.addEventListener("click",function(){setS(parseInt(d.getAttribute("data-si"),10));});});'
        'document.querySelectorAll("#v3-sc-tabs .v3-sc-tab").forEach(function(b){b.addEventListener("click",function(){'
        'var d=C.sc[parseInt(b.getAttribute("data-sc"),10)];'
        'document.querySelectorAll("#v3-sc-tabs .v3-sc-tab").forEach(function(x){x.classList.toggle("active",x===b);});'
        'var scimg=document.getElementById("v3-sc-img");scimg.src=d.img;scimg.alt=d.alt;'
        'document.getElementById("v3-sc-credit").textContent=d.credit;'
        'document.getElementById("v3-sc-ovt").textContent=d.ov_t;'
        'document.getElementById("v3-sc-ovs").textContent=d.ov_s;document.getElementById("v3-sc-cta").href=d.u;'
        r'document.getElementById("v3-sc-chips").innerHTML=d.chips.map(function(c){return "<span class=\"v3-sc-chip\">"+c+"</span>";}).join("");});});'
        'document.querySelectorAll("#v3-qopts .v3-qbtn").forEach(function(b){b.addEventListener("click",function(){'
        'document.querySelectorAll("#v3-qopts .v3-qbtn").forEach(function(x){x.classList.toggle("active",x===b);});'
        'document.getElementById("v3-qres").innerHTML=C.qmap[b.getAttribute("data-q")];});});'
        'var rng=document.getElementById("v3-grng"),gv=document.getElementById("v3-gval"),gr=document.getElementById("v3-gres");'
        'if(rng){rng.addEventListener("input",function(){var v=parseInt(rng.value,10);gv.textContent=v+" GB";'
        'if(v>=230){gr.style.background="#F0FDFA";gr.style.color="#115E59";gr.textContent=C.gtaOk;}'
        'else if(v>=212){gr.style.background="#FFFBEB";gr.style.color="#92400E";gr.textContent=C.gtaWarn;}'
        'else{gr.style.background="#FFF1F2";gr.style.color="#BE123C";gr.textContent=C.gtaBad.replace("{need}",212-v);}});}'
        'var cG="all",cK="all",cQ="",qi=document.getElementById("v3-q"),qd=document.getElementById("v3-drop");'
        'function applyD(){var vis=0;document.querySelectorAll(".v3-dir-card").forEach(function(el){'
        'var ok=(cG==="all"||el.getAttribute("data-game")===cG)&&(cK==="all"||el.getAttribute("data-kind")===cK)&&(!cQ||el.getAttribute("data-q").indexOf(cQ)!==-1);'
        'if(ok)vis++;el.classList.toggle("hidden",!ok);});'
        'var em=document.getElementById("v3-dir-empty");if(em)em.classList.toggle("show",vis===0);}'
        'document.querySelectorAll(".v3-pill").forEach(function(p){p.addEventListener("click",function(){cG=p.getAttribute("data-game");'
        'document.querySelectorAll(".v3-pill").forEach(function(x){x.classList.toggle("active",x===p);});applyD();});});'
        'document.querySelectorAll(".v3-seg-btn").forEach(function(b){b.addEventListener("click",function(){cK=b.getAttribute("data-kind");'
        'document.querySelectorAll(".v3-seg-btn").forEach(function(x){x.classList.toggle("active",x===b);});applyD();});});'
        'var rst=document.getElementById("v3-dir-reset");if(rst){rst.addEventListener("click",function(){cK="all";cQ="";if(qi)qi.value="";'
        'document.querySelectorAll(".v3-seg-btn").forEach(function(x){x.classList.toggle("active",x.getAttribute("data-kind")==="all");});applyD();});}'
        'function runQ(){var v=qi.value.trim().toLowerCase();cQ=v;applyD();if(!v){qd.classList.remove("open");qd.innerHTML="";return;}'
        'var hits=C.items.filter(function(i){return i.q.indexOf(v)!==-1;}).slice(0,7);'
        r'qd.innerHTML=hits.length?hits.map(function(h){return "<a class=\"v3-hit\" href=\""+h.u+"\"><span><strong>"+h.t+"</strong><small>"+h.g+" · "+h.k+"</small></span><span>↗</span></a>";}).join(""):("<div class=\"v3-hit\"><small>"+C.noHits+"</small></div>");'
        'qd.classList.add("open");}'
        'if(qi){qi.addEventListener("input",runQ);document.getElementById("v3-q-btn").addEventListener("click",runQ);'
        'document.addEventListener("click",function(e){if(!e.target.closest(".v3-search-wrap"))qd.classList.remove("open");});}'
        '})();</script>' % cfg
    )

    from home_v5 import render_v5_sections
    v5_html = render_v5_sections(lang, prefix)
    body = (
        '<main id="main">%s%s<div class="wrap">%s%s%s%s</div>'
        '<section class="faq wrap" id="faq"><p class="sec-label">%s</p><h2>%s</h2>%s</section>%s</main>'
        % (gstrip_html, hero_html, mq_html, bento_html, v5_html, dir_html,
           c["faq_label"], c["faq_h"], faq_items, script_html)
    )
    canon = "/" if lang == "en" else "/ru/"
    alt = {"en": "/", "ru": "/ru/"}
    return page(lang, c["title"], c["desc"], canon, alt, body, jsonld=org_website_jsonld(lang))

# ---------------------------------------------------------------- about
ABOUT_COPY = {
    "en": {
        "title": "About BuffForge — How We Check Our Numbers",
        "desc": "BuffForge is an independent fan project. We build small game tools from public sources only, show every data version and review date, and correct mistakes when readers report them.",
        "h1": "About BuffForge",
        "lede": "An independent fan project. Small tools, checked numbers, no noise.",
        "sections": [
            ("What BuffForge is",
             "BuffForge is a game-by-game tool site. For each game we build small tools — trackers, checkers, calculators — and short guides that answer one specific question. We start with one tool per game and expand only when real players use it."),
            ("What we do",
             "We use public sources only: official patch notes and announcements, official wikis, and public APIs. Every tool shows its data version, its sources, and the date it was last reviewed, so you can check our work."),
            ("What we do not do",
             "We do not datamine game files or reverse-engineer clients. We do not scrape or copy databases or images from Wowhead, Maxroll, Game8, or other sites. We do not publish numbers we have not verified — where sources disagree, we say so and tell you to confirm in-game. We do not write guides for buying games through other regions or bypassing regional restrictions."),
            ("How we check our numbers",
             "Official announcements first. Community trackers are cited as community sources, never presented as official statements. The Wanted helper was checked against the shipped game on 23 Nov 2026 and is labelled Live. If a number turns out to be wrong, we fix the page and update the review date."),
            ("Report a mistake",
             "Found a wrong number? Email <a href=\"mailto:%s\">%s</a> with the page URL and what is wrong. We correct verified mistakes and update the review date on the page." % (EMAIL, EMAIL)),
        ],
    },
    "ru": {
        "title": "О проекте BuffForge — как мы проверяем цифры",
        "desc": "BuffForge — независимый фанатский проект. Небольшие игровые инструменты только из открытых источников: у каждой цифры — версия данных и дата проверки, а ошибки мы исправляем по письмам читателей.",
        "h1": "О проекте BuffForge",
        "lede": "Независимый фанатский проект. Небольшие инструменты, проверенные цифры, без шума.",
        "sections": [
            ("Что такое BuffForge",
             "BuffForge — сайт инструментов, организованный по играм. Для каждой игры мы делаем небольшие инструменты — трекеры, проверки, калькуляторы — и короткие гайды, отвечающие на один конкретный вопрос. Начинаем с одного инструмента на игру и расширяемся, только когда им реально пользуются."),
            ("Что мы делаем",
             "Мы используем только открытые источники: официальные патчноуты и объявления, официальные вики и публичные API. У каждого инструмента указаны версия данных, источники и дата последней проверки — чтобы вы могли перепроверить нашу работу."),
            ("Чего мы не делаем",
             "Мы не разбираем файлы игры и не реверсим клиент. Мы не копируем базы данных и картинки с Wowhead, Maxroll, Game8 и других сайтов. Мы не публикуем непроверенные цифры: если источники расходятся, мы так и пишем и просим свериться в игре. Мы не пишем гайды о покупке игр через другие регионы и обходе региональных ограничений."),
            ("Как мы проверяем цифры",
             "Сначала — официальные объявления. Данные трекеров сообщества указываются как источники сообщества, а не как официальные заявления. Помощник по уликам сверен с вышедшей игрой 23 ноября 2026 и помечен «Доступно». Если цифра оказалась неверной, мы исправляем страницу и обновляем дату проверки."),
            ("Сообщить об ошибке",
             "Нашли неверную цифру? Напишите на <a href=\"mailto:%s\">%s</a>: укажите ссылку на страницу и что именно неверно. Подтверждённые ошибки мы исправляем и обновляем дату проверки на странице." % (EMAIL, EMAIL)),
            ("Почему есть русская версия",
             "Официальный глобальный сайт AION 2 по русскому адресу перенаправляет на английскую версию, поэтому наши русские страницы написаны под вопросы русскоязычных игроков — а не как перевод английских."),
        ],
    },
}


# About UI strings for the demo-style About layout (hero, statement,
# three pillars, method, principles, contact). ABOUT_COPY (Title / H1 /
# lede / description / section texts) is unchanged; the new layout reuses
# those section texts (see the mapping in about_page) and adds only
# chrome strings here. No new facts: the statement and method paragraphs
# are the user-supplied demo copy, translated for RU.
ABOUT_UI = {
    "en": {
        "eyebrow": "About BuffForge",
        "art_title": "Everything in one game hub",
        "art_cards": [
            ("▦", "Interactive tools", "Plan, compare, calculate"),
            ("◇", "Practical guides", "Clear answers, when sources allow"),
            ("▤", "Game knowledge", "Structured references, in progress"),
        ],
        "cta_hubs": "Explore game hubs ↗",
        "cta_how": "How it works ↓",
        "statement_kicker": "Why we are building it",
        "statement_h": "A home for the useful side of gaming.",
        "statement_p": ("Game information is often scattered across spreadsheets, forum replies, "
                        "wikis, videos, and disconnected tools. BuffForge is designed around a simpler "
                        "idea: start with a game, then bring its most useful resources together in a "
                        "consistent, easy-to-navigate home."),
        "offer_kicker": "Built around real player needs",
        "offer_h": "Three ways to find your answer",
        "offer_sub": "Each game hub can combine the right mix of interactive tools and reference content.",
        "offers": [
            {"icon": "▦", "title": "Tools & calculators",
             "body": ("Small, focused utilities that help you work something out instead of reading "
                      "through a long explanation. Every tool shows its data version, its sources, and "
                      "the date it was last reviewed, so you can check our work."),
             "items": "CALCULATORS · TRACKERS · COMPARISONS",
             "status": "Live", "cls": "live", "note": None},
            {"icon": "▤", "title": "Game wiki",
             "body": ("Organized reference pages for characters, weapons, skills, locations, systems "
                      "and other game-specific details — built only from verified sources."),
             "items": "CHARACTERS · BUILDS · DATABASES",
             "status": "Live", "cls": "live",
             "note": "DPS Wiki Search is live; additional game wikis are added only when data can be verified."},
            {"icon": "◇", "title": "Guides & explainers",
             "body": ("Clear, searchable articles for common questions, game mechanics, setup, "
                      "and troubleshooting."),
             "items": "HOW-TOS · WALKTHROUGHS · FAQS",
             "status": "Live", "cls": "live",
             "note": None},
        ],
        "method_kicker": "How BuffForge works",
        "method_h": "One game. One connected hub.",
        "method_p": ("Instead of treating every article and calculator as an isolated page, "
                     "BuffForge groups resources by game. That makes it easier to move between a "
                     "quick answer and a practical tool without starting your search over."),
        "method_label": "GAME-FIRST STRUCTURE",
        "method_steps": [
            ("Choose a game", "Start at a dedicated hub for the title you play."),
            ("Find the right resource", "Explore the tools and reference content."),
            ("Use it and keep exploring", "Move naturally between related answers, calculators and references."),
        ],
        "principles_kicker": "Our approach",
        "principles_h": "Useful by design",
        "principles_sub": "The principles we want every BuffForge game hub to follow.",
        "principles": [
            ("01 / CLARITY", "Answers before noise",
             "Readable layouts, focused tools and sensible navigation, without burying the information people came to find."),
            ("02 / ACCURACY", "Separate facts from estimates",
             "Official announcements first. Community trackers are cited as community sources, never presented as official statements. If a number turns out to be wrong, we fix the page and update the review date."),
            ("03 / RELEVANCE", "Built for each game",
             "Different games need different utilities. The hub structure stays familiar, while the content reflects real gameplay needs. We start with one tool per game and expand only when real players use it."),
        ],
        "affil": ("BuffForge is an independent fan project and is not affiliated with NCSOFT, "
                  "Rockstar Games, Take-Two Interactive, detailgames, storytaco, Kefir, or Grinding Gear Games."),
        "cta_kicker": "Help us make it better",
        "cta_h": "Have a useful tool idea?",
        "cta_p": ("We're interested in problems that could be solved with a small calculator, "
                  "a clearer reference page, or a better game guide."),
        "cta_report": "Report a mistake ↗",
        "cta_suggest": "Suggest a tool ↗",
        "report_subject": "Wrong number on BuffForge",
        "suggest_subject": "Suggest a tool for BuffForge",
    },
    "ru": {
        "eyebrow": "О проекте BuffForge",
        "art_title": "Всё в одном хабе игры",
        "art_cards": [
            ("▦", "Интерактивные инструменты", "Планируйте, сравнивайте, считайте"),
            ("◇", "Практичные гайды", "Понятные ответы, когда есть источники"),
            ("▤", "Знания об игре", "Структурированные справки — в работе"),
        ],
        "cta_hubs": "Смотреть хабы игр ↗",
        "cta_how": "Как это работает ↓",
        "statement_kicker": "Зачем мы это строим",
        "statement_h": "Дом для полезной стороны игр.",
        "statement_p": ("Информация об играх часто разбросана по таблицам, ответам на форумах, вики, "
                        "видео и разрозненным инструментам. В основе BuffForge — простая идея: начать "
                        "с игры и собрать её самые полезные ресурсы в одном удобном месте."),
        "offer_kicker": "С учётом реальных нужд игроков",
        "offer_h": "Три способа найти ответ",
        "offer_sub": "Каждый хаб игры сочетает интерактивные инструменты и справочные материалы.",
        "offers": [
            {"icon": "▦", "title": "Инструменты и калькуляторы",
             "body": ("Небольшие точные утилиты, которые помогают посчитать и проверить, а не читать "
                      "длинное объяснение. У каждого инструмента указаны версия данных, источники и "
                      "дата последней проверки — чтобы вы могли перепроверить нашу работу."),
             "items": "КАЛЬКУЛЯТОРЫ · ТРЕКЕРЫ · СРАВНЕНИЯ",
             "status": "Доступно", "cls": "live", "note": None},
            {"icon": "▤", "title": "Вики по игре",
             "body": ("Упорядоченные справки по персонажам, оружию, навыкам, локациям, системам "
                      "и другим деталям игры — только по проверенным источникам."),
             "items": "ПЕРСОНАЖИ · СБОРКИ · БАЗЫ ДАННЫХ",
             "status": "Доступно", "cls": "live",
             "note": "Поиск по вики DPS уже работает; новые разделы вики добавляются только после проверки данных."},
            {"icon": "◇", "title": "Гайды и объяснения",
             "body": ("Понятные статьи с ответами на частые вопросы, по механикам игры, настройке "
                      "и решению проблем."),
             "items": "КАК СДЕЛАТЬ · ПРОХОЖДЕНИЯ · ВОПРОСЫ",
             "status": "Доступно", "cls": "live",
             "note": None},
        ],
        "method_kicker": "Как работает BuffForge",
        "method_h": "Одна игра. Один связанный хаб.",
        "method_p": ("Вместо того чтобы держать каждую статью и калькулятор отдельной страницей, "
                     "BuffForge группирует ресурсы по играм. Так проще переходить от быстрого ответа "
                     "к практичному инструменту, не начиная поиск заново."),
        "method_label": "СТРУКТУРА «СНАЧАЛА ИГРА»",
        "method_steps": [
            ("Выберите игру", "Начните с хаба игры, в которую играете."),
            ("Найдите нужный ресурс", "Изучите инструменты и справочные материалы."),
            ("Пользуйтесь и изучайте дальше", "Свободно переходите между ответами, калькуляторами и справками."),
        ],
        "principles_kicker": "Наш подход",
        "principles_h": "Польза по замыслу",
        "principles_sub": "Принципы, которым следует каждый хаб BuffForge.",
        "principles": [
            ("01 / ЯСНОСТЬ", "Сначала ответы, потом шум",
             "Понятная вёрстка, точные инструменты и удобная навигация — информация, за которой пришли, не теряется в шуме."),
            ("02 / ТОЧНОСТЬ", "Факты отдельно, оценки отдельно",
             "Сначала — официальные объявления. Данные трекеров сообщества указываются как источники сообщества, а не как официальные заявления. Если цифра оказалась неверной, мы исправляем страницу и обновляем дату проверки."),
            ("03 / АКТУАЛЬНОСТЬ", "Под каждую игру",
             "Разным играм нужны разные инструменты. Структура хаба привычна, а содержимое отражает реальные нужды игроков. Начинаем с одного инструмента на игру и расширяемся, только когда им реально пользуются."),
        ],
        "affil": ("BuffForge — независимый фанатский проект, не связанный с NCSOFT, "
                  "Rockstar Games, Take-Two Interactive, detailgames, storytaco, Kefir и Grinding Gear Games."),
        "cta_kicker": "Помогите сделать лучше",
        "cta_h": "Есть идея полезного инструмента?",
        "cta_p": ("Нам интересны задачи, которые можно решить небольшим калькулятором, "
                  "более понятной справкой или хорошим гайдом."),
        "cta_report": "Сообщить об ошибке ↗",
        "cta_suggest": "Предложить инструмент ↗",
        "report_subject": "Неверная цифра на BuffForge",
        "suggest_subject": "Предложение инструмента для BuffForge",
    },
}


def about_page(lang):
    c = ABOUT_COPY[lang]
    ui = ABOUT_UI[lang]
    # Existing ABOUT_COPY section texts, reused (indices match the list):
    # [0] What BuffForge is -> hero paragraph; [2] What we do not do ->
    # its own section; [4] Report a mistake -> contact note;
    # [5] RU-only "Почему есть русская версия" -> RU page only.
    # "What we do" and "How we check our numbers" are distilled into the
    # Tools offer card and the Accuracy principle (see ABOUT_UI).
    what = c["sections"][0][1]
    notdo_h, notdo_p = c["sections"][2]
    report_p = c["sections"][4][1]
    ru_only = c["sections"][5] if lang == "ru" and len(c["sections"]) > 5 else None
    n_live = len([t for t in TOOLS if t["status"] == "live"])
    n_games = len(SITE["games"])
    home_url = "/" if lang == "en" else "/ru/"

    art_cards = "".join(
        '<div class="about-art-card %s"><div class="about-art-symbol">%s</div>'
        '<h3>%s</h3><p>%s</p></div>' % (cls, sym, t, s)
        for cls, (sym, t, s) in zip(("one", "two", "three"), ui["art_cards"]))
    hero = (
        '<section class="about-hero"><div class="about-intro">'
        '<p class="about-eyebrow">%s</p><h1>%s</h1>'
        '<p class="about-lede">%s</p><p class="about-para">%s</p>'
        '<div class="about-cta-row"><a class="btn btn-primary" href="%s">%s</a>'
        '<a class="btn btn-secondary" href="#how-it-works">%s</a></div></div>'
        '<div class="about-art" style="padding:0;overflow:hidden;display:flex;align-items:center;justify-content:center;background:#eef4f6">'
        '<img src="/assets/about/about-hero-forge.webp" alt="%s" width="1120" height="840" style="display:block;width:100%%;height:100%%;object-fit:cover">'
        '</div></section>'
        % (ui["eyebrow"], c["h1"], c["lede"], what, home_url,
           ui["cta_hubs"], ui["cta_how"],
           ("Иллюстрация BuffForge: наковальня с интерактивными виджетами для игр" if lang == "ru" else "BuffForge editorial illustration: glowing forge anvil surrounded by interactive gaming tool widgets"))
    )
    statement = (
        '<section class="about-statement"><div><p class="about-eyebrow">%s</p>'
        '<h2>%s</h2></div><p>%s</p></section>'
        % (ui["statement_kicker"], ui["statement_h"], ui["statement_p"])
    )

    def offer_card(o):
        if o["note"] is None:
            note = ("%d live tools · %d games" % (n_live, n_games) if lang == "en"
                    else "%d инструментов · %d игры" % (n_live, n_games))
        else:
            note = o["note"]
        return (
            '<article class="about-offer-card"><span class="about-status %s">%s</span>'
            '<div class="about-offer-icon">%s</div><h3>%s</h3><p>%s</p>'
            '<p class="about-status-note">%s</p>'
            '<div class="about-item-list">%s</div></article>'
            % (o["cls"], o["status"], o["icon"], o["title"], o["body"], note, o["items"]))
    offers = "".join(offer_card(o) for o in ui["offers"])
    offer_sec = (
        '<section class="about-section" id="what-we-build"><div class="about-sec-top"><div>'
        '<p class="about-eyebrow">%s</p><h2>%s</h2><p class="about-sub">%s</p></div></div>'
        '<div class="about-offer-grid">%s</div></section>'
        % (ui["offer_kicker"], ui["offer_h"], ui["offer_sub"], offers)
    )

    steps = "".join(
        '<div class="about-method-step"><span class="about-stepnum">%02d</span>'
        '<div><h3>%s</h3><p>%s</p></div></div>' % (i + 1, t, p)
        for i, (t, p) in enumerate(ui["method_steps"]))
    method = (
        '<section class="about-section" id="how-it-works"><div class="about-method">'
        '<div class="about-method-left"><p class="about-eyebrow">%s</p><h2>%s</h2><p>%s</p>'
        '<span class="about-label">%s</span></div>'
        '<div class="about-method-list">%s</div></div></section>'
        % (ui["method_kicker"], ui["method_h"], ui["method_p"], ui["method_label"], steps)
    )

    prins = "".join(
        '<div class="about-principle"><span>%s</span><h3>%s</h3><p>%s</p></div>' % (k, t, p)
        for k, t, p in ui["principles"])
    principles = (
        '<section class="about-section" id="principles"><div class="about-sec-top"><div>'
        '<p class="about-eyebrow">%s</p><h2>%s</h2><p class="about-sub">%s</p></div></div>'
        '<div class="about-principles">%s</div></section>'
        % (ui["principles_kicker"], ui["principles_h"], ui["principles_sub"], prins)
    )

    notdo_sec = (
        '<section class="about-section"><div class="prose"><h2 class="about-h2">%s</h2>'
        '<p>%s</p></div></section>' % (notdo_h, notdo_p)
    )
    ru_sec = ""
    if ru_only:
        ru_sec = (
            '<section class="about-section"><div class="prose"><h2 class="about-h2">%s</h2>'
            '<p>%s</p></div></section>' % ru_only)

    report_mailto = "mailto:%s?subject=%s" % (EMAIL, quote(ui["report_subject"]))
    suggest_mailto = "mailto:%s?subject=%s" % (EMAIL, quote(ui["suggest_subject"]))
    cta = (
        '<section class="about-cta" id="contact"><div>'
        '<p class="about-eyebrow">%s</p><h2>%s</h2><p>%s</p>'
        '<p class="about-contact-note">%s</p></div>'
        '<div class="about-cta-btns"><a class="btn btn-primary" href="%s">%s</a>'
        '<a class="btn btn-secondary" href="%s">%s</a></div></section>'
        % (ui["cta_kicker"], ui["cta_h"], ui["cta_p"], report_p,
           suggest_mailto, ui["cta_suggest"], report_mailto, ui["cta_report"])
    )

    cl_url = "/changelog/" if lang == "en" else "/ru/changelog/"
    if lang == "en":
        editor_sec = (
            '<style>.about-ed-grid{display:grid;grid-template-columns:1.25fr 1fr;gap:28px;align-items:center;background:#fff;border:1px solid var(--line,#e2e8f0);border-left:4px solid var(--accent,#e11d48);border-radius:16px;padding:26px 28px}.about-ed-art{border-radius:14px;overflow:hidden;background:#f8fafc;border:1px solid var(--line,#e2e8f0)}.about-ed-art img{display:block;width:100%%;height:auto}@media(max-width:860px){.about-ed-grid{grid-template-columns:1fr;padding:20px}}</style><section class="about-section" id="editor"><div class="about-ed-grid"><div class="prose" style="max-width:none;margin:0">'
            '<p class="about-eyebrow">Who Runs BuffForge</p>'
            '<h2 class="about-h2" style="margin-top:4px">Hi, I\u2019m %s</h2>'
            '<p>I\u2019m a PC gamer who enjoys exploring game mechanics, discovering hidden content, and finding smarter ways to progress through games. '
            'I started BuffForge around a simple idea: spend less time digging through scattered spreadsheets, guides, and complicated game data, and more time actually playing.</p>'
            '<p>Rather than simply publishing more static articles, I try to turn useful gaming information into interactive tools players can actually use:</p>'
            '<ul style="margin:10px 0 14px;padding-left:20px;line-height:1.7">'
            '<li>Interactive gaming tools and calculators</li>'
            '<li>Character builds and game mechanics</li>'
            '<li>Achievement and progression resources</li>'
            '<li>Loot, rewards, and resource optimization</li>'
            '<li>Practical guides for both new and experienced players</li>'
            '</ul>'
            '<p>I\u2019m continually exploring new games, checking patch changes in our <a href="%s">Data Verification &amp; Update Changelog</a>, '
            'and sharing discoveries, walkthroughs, and gameplay tips on <a href="%s" target="_blank" rel="me noopener">Medium (@chloequinn.games)</a>. '
            'If you spot an outdated number or have an idea for a useful tool, reach out anytime at <a href="mailto:%s">%s</a>. Happy gaming!</p></div>'
            '<div class="about-ed-art"><img src="/assets/about/about-chloe-desk.webp" alt="Isometric PC gamer desk illustration with dual monitors, mechanical keyboard, headphones, and coffee mug" width="1120" height="840" loading="lazy"></div>'
            '</div></section>'
            % (EDITOR_NAME, cl_url, EDITOR_URL, EMAIL, EMAIL)
        )
    else:
        editor_sec = (
            '<style>.about-ed-grid{display:grid;grid-template-columns:1.25fr 1fr;gap:28px;align-items:center;background:#fff;border:1px solid var(--line,#e2e8f0);border-left:4px solid var(--accent,#e11d48);border-radius:16px;padding:26px 28px}.about-ed-art{border-radius:14px;overflow:hidden;background:#f8fafc;border:1px solid var(--line,#e2e8f0)}.about-ed-art img{display:block;width:100%%;height:auto}@media(max-width:860px){.about-ed-grid{grid-template-columns:1fr;padding:20px}}</style><section class="about-section" id="editor"><div class="about-ed-grid"><div class="prose" style="max-width:none;margin:0">'
            '<p class="about-eyebrow">Кто ведёт BuffForge</p>'
            '<h2 class="about-h2" style="margin-top:4px">Привет, я %s</h2>'
            '<p>Я ПК-игрок, которому нравится разбираться в игровых механиках, находить скрытый контент и искать более удобные способы прохождения. '
            'Идея BuffForge проста: тратить меньше времени на разрозненные таблицы, гайды и сложные формулы — и больше времени на саму игру.</p>'
            '<p>Вместо того чтобы просто публиковать очередные статичные статьи, я стараюсь превращать полезную игровую информацию в интерактивные инструменты:</p>'
            '<ul style="margin:10px 0 14px;padding-left:20px;line-height:1.7">'
            '<li>Интерактивные игровые инструменты и калькуляторы</li>'
            '<li>Билды персонажей и разбор механик</li>'
            '<li>Чек-листы достижений и прогресса</li>'
            '<li>Оптимизация добычи, наград и ресурсов</li>'
            '<li>Практические гайды для новичков и опытных игроков</li>'
            '</ul>'
            '<p>Все проверки патчей фиксируются в <a href="%s">журнале обновлений и проверок данных</a>, а заметками, находками и разборами я делюсь на '
            '<a href="%s" target="_blank" rel="me noopener">Medium (@chloequinn.games)</a>. '
            'Если заметите устаревшую цифру или захотите предложить идею для инструмента — пишите на <a href="mailto:%s">%s</a>. Удачной игры!</p></div>'
            '<div class="about-ed-art"><img src="/assets/about/about-chloe-desk.webp" alt="Изометрическая иллюстрация рабочего места ПК-игрока с двумя мониторами, механической клавиатурой и наушниками" width="1120" height="840" loading="lazy"></div>'
            '</div></section>'
            % (EDITOR_NAME, cl_url, EDITOR_URL, EMAIL, EMAIL)
        )
    body = (
        '<main id="main" class="wrap">%s%s%s%s%s%s%s%s%s<p class="about-affil">%s</p>%s</main>'
        % (crumbs_html(lang, [(c["h1"], None)]),
           hero, statement, offer_sec, method, principles, notdo_sec, ru_sec,
           editor_sec, ui["affil"], cta)
    )
    canon = "/about/" if lang == "en" else "/ru/about/"
    alt = {"en": "/about/", "ru": "/ru/about/"}
    jl = [
        breadcrumb_jsonld(lang, [(("Home" if lang == "en" else "Главная"),
                                  "/" if lang == "en" else "/ru/"), (c["h1"], canon)]),
        {
            "@context": "https://schema.org", "@type": "AboutPage",
            "name": c["h1"], "description": c["desc"], "url": BASE + canon, "inLanguage": lang,
            "mainEntity": {
                "@type": "Organization", "name": "BuffForge", "url": BASE, "email": EMAIL,
                "sameAs": [EDITOR_URL],
                "founder": {
                    "@type": "Person", "name": EDITOR_NAME, "url": EDITOR_URL,
                    "sameAs": [EDITOR_URL],
                },
            },
        },
    ]
    return page(lang, c["title"], c["desc"], canon, alt, body, jsonld=jl)


# ---------------------------------------------------------------- hubs
HUB_COPY = {
    "desktop-pension-squad": {
        "en": {
            "title": "Desktop Pension Squad Tools (v1.0.11) — BuffForge",
            "desc": "Desktop Pension Squad tools: v1.0.11 client notes, fusion calculator with Upgrade Planner, pre-v1.0.8 odds diff, Soul comparison, Supply Rush planner, and fan wiki search.",
            "h1": "Desktop Pension Squad tools and guides",
            "lede": "Desktop Pension Squad is a free Steam Early Access idle RPG. Official notes checked 20 Dec 2026 are v1.0.11. Nine items go into one fusion, and the game does not show the odds. The Fusion Calculator still uses the verified v1.0.9 Workshop table (Steam build 27112704, read 9 Dec 2026): fusion rates are unchanged in v1.0.10 and v1.0.11. Epic → Legendary (Lv. 20–30+) is 80.00%, and Legendary → Immortal (Lv. 30–40+) is 50.00%, with Great Success unchanged. Soul salvage values remain user-entered (never fabricated). v1.0.11 added Gear Slot Enhancement and removed low-stage EXP and Soul penalties.",
            "tools_h": "Tools", "guides_h": "Guides",
        },
        "ru": {
            "title": "Desktop Pension Squad: инструменты и гайды (клиент v1.0.11) — BuffForge",
            "desc": "Инструменты Desktop Pension Squad: заметки клиента v1.0.11, калькулятор слияния с планировщиком цели, сравнением с версией до v1.0.8, разбором на Soul, планировщик Supply Rush и поиск по вики.",
            "h1": "Инструменты и гайды по Desktop Pension Squad",
            "lede": "Desktop Pension Squad — бесплатная idle-RPG в раннем доступе Steam. Официальные заметки на 20 декабря 2026 — v1.0.11. Девять предметов уходят в одно слияние, и игра шансы не показывает. Калькулятор слияния по-прежнему использует проверенную таблицу Workshop v1.0.9 (сборка Steam 27112704, сверка 9 декабря 2026): шансы слияния в v1.0.10 и v1.0.11 не менялись. Epic → Legendary (ур. 20–30+) — 80.00%, Legendary → Immortal (ур. 30–40+) — 50.00% при неизменном Great Success. Цены Soul по-прежнему вводятся игроком вручную. В v1.0.11 добавили усиление слотов снаряжения и сняли штрафы EXP и Soul на низких этапах.",
            "tools_h": "Инструменты", "guides_h": "Гайды",
        },
    },
    "aion-2": {
        "en": {
            "title": "AION 2 tools and guides — BuffForge",
            "desc": "AION 2 global server tools and guides: daily and weekly reset tracker (07:00 UTC), World Market 20% tax calculator, and Season 2 Brawler notes.",
            "h1": "AION 2 tools and guides",
            "lede": "AION 2 runs on daily and weekly resets — miss one and a day of duties is gone. The tracker on this hub lists the global servers' duties and counts down to the 07:00 UTC daily reset and the Wednesday weekly reset, so you can see at a glance what is still open and how long you have left. Tick duties off as you finish them; your checkmarks stay in your browser. Reset times cite public sources and a review date.",
            "tools_h": "Tools", "guides_h": "Guides",
        },
        "ru": {
            "title": "AION 2: трекер и гайды, сброс 10:00 МСК — BuffForge",
            "desc": "Инструменты и гайды по AION 2: трекер ежедневных заданий, время сброса 10:00 МСК, чек-листы для глобальных серверов. Без регистрации и рекламы.",
            "h1": "Инструменты и гайды по AION 2",
            "lede": "В AION 2 всё завязано на ежедневные и еженедельные сбросы: пропустил — и день заданий потерян. Трекер на этой странице показывает задания глобальных серверов и считает время до сброса — ежедневно в 10:00 по Москве, еженедельно — в среду в 10:00, — чтобы сразу было видно, что ещё не сделано и сколько времени осталось. Отмечайте задания по мере выполнения: отметки хранятся в вашем браузере. Время сбросов указано с открытыми источниками и датой проверки.",
            "tools_h": "Инструменты", "guides_h": "Гайды",
        },
    },
    "gta-6": {
        "en": {
            "title": "GTA 6 tools and guides — BuffForge",
            "desc": "GTA 6 tools and guides: 212 GB free-space check, launch time by store region, Standard vs Ultimate, and console compatibility. Official public figures only. Out since 19 Nov 2026.",
            "h1": "GTA 6 tools and guides",
            "lede": "GTA 6 has been out since 19 Nov 2026 on PS5 and Xbox Series X|S. The questions now are practical: does your free space meet PlayStation’s 212 GB minimum, what time did your store region unlock, what does Ultimate include, and does your console run it? This hub answers those from official pages: a storage check, the unlock time by store region, Standard vs Ultimate, and a compatibility check. Standard $79.99 and Ultimate $99.99 are the US store prices, confirmed after launch. Xbox One has no native version; cloud play is live since 19 Nov 2026 — a separate $79.99 purchase, not in Game Pass, streams to Xbox consoles only. There is no announced PC version.",
            "tools_h": "Tools — official facts", "guides_h": "Guides",
        },
        "ru": {
            "title": "GTA 6: инструменты и гайды — BuffForge",
            "desc": "Инструменты и гайды по GTA 6: минимум 212 ГБ, время выхода по региону, издания и совместимость. Только официальные цифры. Игра вышла 19 ноября 2026 года.",
            "h1": "Инструменты и гайды по GTA 6",
            "lede": "GTA 6 вышла 19 ноября 2026 года на PS5 и Xbox Series X|S. Теперь вопросы практические: хватает ли свободного места до минимума PlayStation в 212 ГБ, во сколько открылся ваш регион магазина, что входит в Ultimate и запустится ли игра на вашей консоли. Здесь ответы по официальным страницам: проверка места, время открытия по региону, Standard и Ultimate и совместимость. Standard $79.99 и Ultimate $99.99 — цены магазина США, подтверждены после выхода. У Xbox One нет нативной версии; облачная игра работает с 19 ноября 2026 года — отдельная покупка $79.99, не входит в Game Pass, трансляция только на консоли Xbox. Версия для ПК не анонсирована.",
            "tools_h": "Инструменты — официальные данные", "guides_h": "Гайды",
        },
    },
    "rob-run": {
        "en": {
            "title": "ROB RUN tools and guides — BuffForge",
            "desc": "ROB RUN tools: Federal Raid countdown, loot and squad calculators, and official Steam server announcements. Not a live EU or East US probe. Free Early Access on Steam since 4 Nov 2026.",
            "h1": "ROB RUN tools and guides",
            "lede": "ROB RUN is Kefir’s free Early Access game on Steam, out since 4 Nov 2026. Seven days after a server opens, the Federal Raid wipes plots, bases, weapons and cash. Time that raid, total a haul, or split it with your squad. On 1 Dec 2026 Kefir opened restricted servers — 500 years of jail time or $17.99 in purchases, plus TPM 2.0 and Secure Boot — and did not change that seven-day raid. The server page requests Steam announcements. It does not measure EU or East US.",
            "tools_h": "Tools", "guides_h": "Guides",
        },
        "ru": {
            "title": "ROB RUN: инструменты и гайды — BuffForge",
            "desc": "Инструменты ROB RUN: отсчёт до Федеральной облавы, добыча, дележ и официальные объявления Steam. Это не проверка серверов EU и East US. Ранний доступ Steam с 4 ноября 2026 года.",
            "h1": "Инструменты и гайды по ROB RUN",
            "lede": "ROB RUN — бесплатная игра Kefir в раннем доступе Steam с 4 ноября 2026 года. Через семь дней после открытия сервера Федеральная облава обнуляет земли, базы, оружие и деньги. Здесь — отсчёт до облавы, расчёт добычи и дележ в отряде. 1 декабря 2026 Kefir открыла ограниченные серверы — 500 лет срока или $17.99 покупок, плюс TPM 2.0 и Secure Boot — и не меняла этот семидневный срок. Страница про вход запрашивает объявления Steam и не измеряет EU или East US.",
            "tools_h": "Инструменты", "guides_h": "Гайды",
        },
    },
    "path-of-exile-2": {
        "en": {
            "title": "Path of Exile 2 tools and guides — BuffForge",
            "desc": "Path of Exile 2 1.0 tools and guides: 10-class selector, 155 GB download estimate, resistance calculator (area-level penalty, Exposure −30%), and campaign reward tracker.",
            "h1": "Path of Exile 2 tools and guides",
            "lede": "Path of Exile 2 left Early Access on 11 Dec 2026 at 11:00 AM PST and is free to play. Realms closed at 11:00 PM PST on 10 Dec. Updated 12 Dec 2026: all 10 classes (Duelist and Shadow), Steam’s 155 GB storage figure, area-level resistance penalties, and a 25-row campaign checklist. The Beast’s weapon-set point is not counted.",
            "tools_h": "Tools", "guides_h": "Guides",
        },
        "ru": {
            "title": "Path of Exile 2: инструменты и гайды — BuffForge",
            "desc": "Инструменты и гайды по Path of Exile 2 1.0: подбор 10 классов, оценка загрузки 155 ГБ, калькулятор резистов (штраф по уровню зоны, Exposure −30%) и чек-лист кампании.",
            "h1": "Инструменты и гайды по Path of Exile 2",
            "lede": "Path of Exile 2 вышла из раннего доступа 11 декабря 2026 в 11:00 PST и бесплатна. Миры закрыли в 23:00 PST 10 декабря. Обновлено 12 декабря 2026: все 10 классов (Дуэлянт и Тень), 155 ГБ в Steam, штраф сопротивлений по уровню зоны и чек-лист из 25 наград. Очки The Beast не учтены.",
            "tools_h": "Инструменты", "guides_h": "Гайды",
        },
    },
    "silver-palace": {
        "en": {
            "title": "Silver Palace tools and guides — BuffForge",
            "desc": "Silver Palace 1.0 tools: Gacha & Hard Pity Calculator (100/80 pulls, Reactor Crystals) and All 36 Safe Codes Finder by district with local progress tracking. No login, no ads.",
            "h1": "Silver Palace tools and guides",
            "lede": "Silver Palace launched globally on 14 Dec 2026 on PC, PS5, iOS, and Android. Calculate exact pulls and Reactor Crystals for confirmed 100/80 hard pity, or search all 36 Challenger's Lockbox, Sewer, and Quest safe codes across Silvernia.",
            "tools_h": "Tools", "guides_h": "Guides",
        },
        "ru": {
            "title": "Silver Palace: инструменты и гайды — BuffForge",
            "desc": "Инструменты для Silver Palace 1.0: калькулятор жёсткого гаранта 100/80 и Кристаллов реактора, а также поиск всех 36 кодов сейфов по районам Сильвернии с трекером прогресса.",
            "h1": "Инструменты и гайды по Silver Palace",
            "lede": "Silver Palace вышла глобально 14 декабря 2026 года на ПК, PS5, iOS и Android с полной поддержкой русского языка. Рассчитайте точный остаток Кристаллов реактора до жёсткого гаранта 100/80 или найдите любой из 36 кодов сейфов Сильвернии.",
            "tools_h": "Инструменты", "guides_h": "Гайды",
        },
    },
    "dawn-of-war-4": {
        "en": {
            "title": "Dawn of War IV tools and guides — BuffForge",
            "desc": "Warhammer 40,000: Dawn of War IV tools: Last Stand XP & Level 1–30 Planner (251,010 XP max, 20 waves, 5 commanders). Verified patch 1.0.3 data. No login, no ads.",
            "h1": "Dawn of War IV tools and guides",
            "lede": "Warhammer 40,000: Dawn of War IV launched on Steam on 3 Dec 2026 with the 3-player co-op Last Stand mode. Plan your commander grind from level 1 to 30 across all five launch commanders and 20 survival waves using verified patch 1.0.3 XP tables.",
            "tools_h": "Tools", "guides_h": "Guides",
        },
        "ru": {
            "title": "Dawn of War IV: инструменты и гайды — BuffForge",
            "desc": "Инструменты по Warhammer 40,000: Dawn of War IV: калькулятор опыта Last Stand (1–30 ур., 251 010 XP, 20 волн, 5 командиров). Проверено на патче 1.0.3.",
            "h1": "Инструменты и гайды по Dawn of War IV",
            "lede": "Warhammer 40,000: Dawn of War IV вышла в Steam 3 декабря 2026 года с кооперативным режимом Last Stand на 3 игроков. Планируйте прокачку всех пяти стартовых командиров с 1 по 30 уровень по проверенным таблицам патча 1.0.3.",
            "tools_h": "Инструменты", "guides_h": "Гайды",
        },
    },
}


# Hub body copy. NOTE (2026-11-13, user rule): the "planned" and
# "other" lists below are data only — they are NOT rendered.
# A section appears on a hub only when it has real content;
# planned tools and other-game links are already covered by
# the tool grid and the site header/footer.
HUB_BODY = {
    "desktop-pension-squad": {
        "en": {
            "guides_h": "Guides",
            "guides_note": "No guides published yet. Guides appear here only when we can source the numbers — nothing is listed until then.",
            "planned_h": "Planned tools and guides",
            "planned": [
                "A craft odds calculator — once the craft table is verified from the game client.",
                "An engraving Soul planner and a drop finder — after their tables are verified.",
                "An offline rewards calculator — after its formula is verified.",
                "No codes page, and no guides for bypassing regional restrictions.",
            ],
            "faq_h": "Frequently asked questions",
            "faq": [
                ("How do I decide whether to fuse or salvage gear in Desktop Pension Squad?", "Nine unequipped items of the same category, rarity, and level bracket fuse into one item. Using the v1.0.9 probability table (unchanged in v1.0.11, checked Dec 20, 2026), Epic → Legendary is 80.00% (80.25% in Lv. 10–20) and Legendary → Immortal is 50.00% (50.17% in Lv. 20–30). Test your exact batch on the <a href=\"/desktop-pension-squad/fuse-salvage-calculator/\">Fuse or Salvage Calculator</a> and enter your own Soul sell prices (blank means unknown)."),
                ("How do Rush Points and Supply Rush work?", "Introduced in v1.0.10 and unlocked after clearing Stage 9 across 16 routes, Rush Points cap at 720 and regenerate at 10 per hour even offline. Each run costs 5 points for 4 guaranteed Gift Chests (deducted only when a boss dies). Plan overflow timing and Rudy (3,000 pts) on the <a href=\"/desktop-pension-squad/supply-rush-calculator/\">Supply Rush Calculator</a>."),
                ("Where can I look up DPS characters, skills, gear, and stages?", "Browse all 408 searchable entries in the <a href=\"/desktop-pension-squad/wiki/\">Desktop Pension Squad Wiki Search</a>, sourced from the public DPSquad Wiki extract alongside Steam Early Access notes (launched November 11, 2026)."),
            ],
            "other_h": "Other games on BuffForge",
            "other": [("AION 2 tools and guides", "/aion-2/"),
                      ("GTA 6 tools and guides", "/gta-6/")],
        },
        "ru": {
            "guides_h": "Гайды",
            "guides_note": "Гайдов пока нет. Гайды появятся здесь, только когда мы сможем проверить цифры, — до тех пор ничего не публикуется.",
            "planned_h": "Запланированные инструменты и гайды",
            "planned": [
                "Калькулятор шансов крафта — после проверки таблицы крафта по клиенту игры.",
                "Планировщик рун (Soul) и поиск дропа — после проверки их таблиц.",
                "Калькулятор наград за офлайн — после проверки формулы.",
                "Страницы кодов не будет, как и гайдов по обходу региональных ограничений.",
            ],
            "faq_h": "Частые вопросы",
            "faq": [
                ("Как работает слияние в Desktop Pension Squad?", "Слияние объединяет девять предметов одной редкости, категории и диапазона уровней в один предмет более высокой редкости. Итоговая редкость случайна, шансы указаны в калькуляторе. Сначала снимите предметы — экипированные предметы слить нельзя."),
                ("Откуда берутся шансы слияния?", "Все 10 диапазонов уровней взяты из таблицы Workshop на DPSquad Wiki для клиента v1.0.9, сборка Steam 27112704 (сверка 9 декабря 2026). Официальные заметки v1.0.10 и v1.0.11 эти шансы слияния не меняли. Калькулятор также показывает базовые шансы до v1.0.8 (клиент v1.0.2, сборка 26611958) рядом, чтобы вы видели точную разницу: Epic → Legendary вырос с 49.88% до 80.00% (ур. 20–30+), а Legendary → Immortal — с 33.28% до 50.00% (ур. 30–40+) при неизменном Great Success. Цены Soul по-прежнему вводятся вручную."),
                ("Desktop Pension Squad бесплатна?", "Да. Игра бесплатна в Steam (ранний доступ с 11 ноября 2026 года). Официального русского сервера нет; русский интерфейс в игре есть."),
            ],
            "other_h": "Другие игры на BuffForge",
            "other": [("инструменты и гайды по AION 2", "/ru/aion-2/"),
                      ("инструменты и гайды по GTA 6", "/ru/gta-6/")],
        },
    },
    "aion-2": {
        "en": {
            "reset_h": "Reset times for global servers",
            "reset": [
                ("Daily reset — 07:00 UTC", "The daily checklist clears at 07:00 UTC every day."),
                ("Weekly reset — Wednesday 07:00 UTC", "The weekly checklist clears every Wednesday at 07:00 UTC."),
            ],
            "guides_h": "Guides",
            "guides_note": "No guides published yet. Guides appear here only when we can source the numbers — nothing is listed until then.",
            "planned_h": "Planned tools and guides",
            "planned": [
                "Short explainers for the daily and weekly duties behind the tracker.",
                "Later, if sources allow: an Odyle Energy calculator and class starter guides.",
                "No tier-list ranking site, and no guides for bypassing regional restrictions.",
            ],
            "faq_h": "Frequently asked questions",
            "faq": [
                ("When do AION 2 global servers reset?", "Daily tasks reset every day at 07:00 UTC, and weekly tasks reset every Wednesday at 07:00 UTC. Check the live countdowns on the <a href=\"/aion-2/daily-tracker/\">AION 2 Daily &amp; Weekly Tracker</a>."),
                ("How does the World Market 20% sales tax work?", "Opened on November 25, 2026 for membership players with 10 daily listing slots, the World Market deducts a 20% sales tax. You keep 80% of the sale price (listing at 100,000 Kinah nets 80,000), so break-even is buy price ÷ 0.8 (+25% markup). Use the <a href=\"/aion-2/market-tax-calculator/\">AION 2 World Market Tax Calculator</a> for reverse pricing."),
                ("Where is my tracker checklist progress stored?", "Progress is saved only in your browser's local storage with no account sync. Clearing browser cache, using incognito mode, or switching devices clears your checkmarks."),
            ],
            "other_h": "Other games on BuffForge",
            "other": [("Desktop Pension Squad tools and guides", "/desktop-pension-squad/"),
                      ("GTA 6 tools and guides", "/gta-6/"),
                      ("BuffForge game tools and trackers", "/")],
        },
        "ru": {
            "reset_h": "Время сброса для глобальных серверов",
            "reset": [
                ("Ежедневный сброс — 10:00 МСК", "Список ежедневных заданий сбрасывается каждый день в 10:00 по Москве (07:00 UTC)."),
                ("Еженедельный сброс — среда, 10:00 МСК", "Список еженедельных заданий сбрасывается каждую среду в 10:00 по Москве (07:00 UTC)."),
            ],
            "guides_h": "Гайды",
            "guides_note": "Гайдов пока нет. Гайды появятся здесь, только когда мы сможем проверить цифры, — до тех пор ничего не публикуется.",
            "planned_h": "Запланированные инструменты и гайды",
            "planned": [
                "Короткие объяснения ежедневных и еженедельных заданий из трекера.",
                "Позже, если появятся источники: калькулятор эфирной энергии (Odyle Energy) и стартовые гайды по классам.",
                "Никаких рейтинговых tier list без источников и гайдов по обходу региональных ограничений.",
            ],
            "faq_h": "Частые вопросы",
            "faq": [
                ("Во сколько ежедневный сброс в AION 2?", "В 10:00 по Москве (07:00 UTC), каждый день."),
                ("Когда еженедельный сброс?", "В среду в 10:00 по Москве (07:00 UTC)."),
                ("AION 2 официально доступна в России?", "Нет. По данным на ноябрь 2026 года, официальная глобальная версия не распространяется в России и Беларуси: NC включает их в список стран с ограничениями. Русскоязычный интерфейс в глобальной версии есть, отдельного русского сервера нет. При этом ряд других стран СНГ входит в список обслуживаемых регионов. Никаких инструкций по обходу ограничений здесь нет."),
                ("Нужна ли регистрация?", "Нет. Трекер работает в браузере, а отметки сохраняются локально."),
            ],
            "other_h": "Другие игры на BuffForge",
            "other": [("инструменты и гайды по Desktop Pension Squad", "/ru/desktop-pension-squad/"),
                      ("инструменты и гайды по GTA 6", "/ru/gta-6/"),
                      ("игровые инструменты и трекеры BuffForge", "/ru/")],
        },
    },
    "gta-6": {
        "en": {
            "prelaunch_h": "Unverified tool",
            "prelaunch_note": "The Wanted Evidence Helper is still based on pre-release previews. It has not been checked against the shipped game.",
            "guides_h": "Guides",
            "guides_note": "No guides published yet. Guides appear here only when we can source the numbers — nothing is listed until then.",
            "planned_h": "Planned tools and guides",
            "planned": [
                "Storage, launch time, editions and compatibility stay tied to official pages.",
                "Gameplay guides only when we can cite official or verifiable sources.",
                "No PC spec table until Rockstar officially announces a PC version. No buying guides.",
            ],
            "faq_h": "Frequently asked questions",
            "faq": [
                ("How big is GTA 6?", "PlayStation lists a minimum of 212 GB free. Measured downloads are about 209.75 GB on PS5 and 209.86 GB on Xbox, installed at about 212 GB. Leave about 230 GB free. Use the storage check."),
                ("When did GTA 6 come out?", "19 Nov 2026, at local midnight in your store region. It is out. The launch-time page shows that midnight and the time since."),
                ("Standard or Ultimate — what is the difference?", "Standard $79.99 and Ultimate $99.99 are the US store prices, confirmed after launch. Other regions differ. The pre-order window closed at the end of 19 Nov 2026. See the editions page for the PlayStation Ultimate list."),
                ("Can I play GTA 6 on PC?", "There is no officially announced PC version, and no official PC system requirements. Do not trust spec tables you see online — they are not from Rockstar."),
                ("Can I play on PS4 or Xbox One?", "PS4: no. Xbox One: no native version. Cloud play is live since 19 Nov 2026: a separate $79.99 purchase, not in Game Pass, streams to Xbox consoles only."),
            ],
            "other_h": "Other games on BuffForge",
            "other": [("Desktop Pension Squad tools and guides", "/desktop-pension-squad/"),
                      ("AION 2 tools and guides", "/aion-2/"),
                      ("BuffForge game tools and trackers", "/")],
        },
        "ru": {
            "prelaunch_h": "Непроверенный инструмент",
            "prelaunch_note": "Помощник по уликам по-прежнему основан на предрелизных превью и не сверен с вышедшей игрой.",
            "guides_h": "Гайды",
            "guides_note": "Гайдов пока нет. Гайды появятся здесь, только когда мы сможем проверить цифры, — до тех пор ничего не публикуется.",
            "planned_h": "Запланированные инструменты и гайды",
            "planned": [
                "Место, время выхода, издания и совместимость остаются привязаны к официальным страницам.",
                "Гайды по игре — только когда можно сослаться на официальные или проверяемые источники.",
                "Таблицы системных требований для ПК — только после официального анонса ПК-версии. Гайдов по покупке не будет.",
            ],
            "faq_h": "Частые вопросы",
            "faq": [
                ("Сколько весит GTA 6?", "PlayStation указывает минимум 212 ГБ свободного места. Замеры загрузки: около 209,75 ГБ на PS5 и 209,86 ГБ на Xbox, после установки — около 212 ГБ. Оставьте около 230 ГБ свободными. Проверка — на странице места."),
                ("Когда вышла GTA 6?", "19 ноября 2026 года, в местную полночь региона магазина. Игра уже вышла. Страница времени выхода показывает эту полночь и сколько прошло."),
                ("Какие системные требования на ПК?", "Версия для ПК официально не анонсирована, официальных системных требований нет. Таблицы из интернета — не данные Rockstar, мы их не публикуем."),
                ("Можно ли играть на PS4 или Xbox One?", "PS4: нет. У Xbox One нет нативной версии. Облачная игра работает с 19 ноября 2026 года: отдельная покупка $79.99, не входит в Game Pass, трансляция только на консоли Xbox."),
                ("Можно ли купить GTA 6 в официальном магазине в России?", "По состоянию на ноябрь 2026 года купить игру в российском PlayStation Store или через Microsoft Store в России по официальным каналам нельзя."),
                ("Standard или Ultimate — в чём разница?", "Standard $79.99 и Ultimate $99.99 — цены магазина США, подтверждены после выхода. В других регионах цены другие. Окно предзаказа закрылось в конце 19 ноября 2026 года. Список Ultimate — на странице сравнения."),
            ],
            "other_h": "Другие игры на BuffForge",
            "other": [("инструменты и гайды по Desktop Pension Squad", "/ru/desktop-pension-squad/"),
                      ("инструменты и гайды по AION 2", "/ru/aion-2/"),
                      ("игровые инструменты и трекеры BuffForge", "/ru/")],
        },
    },
    "rob-run": {
        "en": {
            "guides_h": "Guides",
            "guides_intro": "If the client stays on the loading message after you press RUN, start with the <a href=\"/rob-run/waiting-for-server-response/\">connection checks</a>. Delay after you are already in the world is a <a href=\"/rob-run/lag-and-high-ping/\">different guide</a>.",
            "guides_note": "No guides published yet. Guides appear here only when we can source the numbers — nothing is listed until then.",
            "faq_h": "Frequently asked questions",
            "faq": [
                ("When is the Federal Raid?", "Seven days after that server opened. Servers launched on 4 Nov 2026 were raided on 11 Nov 2026 at 20:00 MSK (17:00 UTC). A server opened later keeps its own clock. Check your server on the <a href=\"/rob-run/federal-raid-countdown/\">Federal Raid countdown</a>."),
                ("What is wiped, and what stays?", "Plots, bases, weapons and cash are wiped and turned into <a href=\"/rob-run/jail-time-authority-calculator/\">jail time and authority</a>. Cosmetics, your name, tutorial progress, settings and accumulated jail time stay. The <a href=\"/rob-run/wipe-planner/\">Wipe Planner</a> lists each item. Source: Kefir’s Federal Raid FAQ."),
                ("Do the calculators know in-game prices?", "No. You type the cash amounts. This site is not connected to the game."),
                ("Is the ROB RUN EU server down right now?", "This site cannot say. The <a href=\"/rob-run/server-status/\">server-news page</a> requests official Steam announcements and still does not measure EU or East US. If the game stays on the loading message after you press RUN, use the <a href=\"/rob-run/waiting-for-server-response/\">connection checks</a>."),
            ],
        },
        "ru": {
            "guides_h": "Гайды",
            "guides_intro": "Если после кнопки RUN клиент остаётся на сообщении ожидания, начните с <a href=\"/ru/rob-run/waiting-for-server-response/\">проверок подключения</a>. Задержка, когда вы уже в мире, — <a href=\"/ru/rob-run/kak-ubrat-lagi/\">другой гайд</a>.",
            "guides_note": "Гайдов пока нет. Гайды появятся здесь, только когда мы сможем проверить цифры, — до тех пор ничего не публикуется.",
            "faq_h": "Частые вопросы",
            "faq": [
                ("Когда Федеральная облава?", "Через семь дней после открытия этого сервера. Серверы, запущенные 4 ноября 2026 года, прошли облаву 11 ноября в 20:00 МСК (17:00 UTC). У сервера, открытого позже, свой отсчёт. Проверьте свой сервер на странице <a href=\"/ru/rob-run/federal-raid-countdown/\">отсчёта до Федеральной облавы</a>."),
                ("Что обнуляется, а что остаётся?", "Земли, базы, оружие и деньги обнуляются и превращаются в <a href=\"/ru/rob-run/jail-time-authority-calculator/\">тюремный срок и авторитет</a>. Косметика, ник, прогресс обучения, настройки и накопленный срок остаются. Каждый предмет — в <a href=\"/ru/rob-run/wipe-planner/\">планировщике вайпа</a>. Источник — справка Kefir о Федеральной облаве."),
                ("Калькулятор знает игровые цены?", "Нет. Суммы вводите вы. Сайт к игре не подключён."),
                ("ROB RUN не работает — это сервер EU?", "Сайт так не отвечает. <a href=\"/ru/rob-run/server-ne-rabotaet/\">Страница про вход</a> запрашивает официальные объявления Steam и не измеряет EU или East US. Если после кнопки RUN игра остаётся на сообщении ожидания, откройте <a href=\"/ru/rob-run/waiting-for-server-response/\">проверки подключения</a>."),
            ],
        },
    },
    "path-of-exile-2": {
        "en": {
            "guides_h": "Guides",
            "guides_note": "No guides published yet. Guides appear here only when we can source the numbers — nothing is listed until then.",
            "faq_h": "Frequently asked questions",
            "faq": [
                ("When did Path of Exile 2 1.0 come out?", "It launched on 11 Dec 2026 at 11:00 AM PST, on every supported platform, and it is free to play. Realms closed at 11:00 PM PST on 10 Dec. Source: Steam Launch FAQ (7 Dec) and Content Update 1.0.0 (8 Dec 2026)."),
                ("Are these tools updated for 1.0?", "Yes, reviewed 12 Dec 2026. The class selector covers all 10 classes. The launch page uses Steam’s 155 GB figure. The checklist lists 25 rewards, including five from Acts 5–6. The Beast’s weapon-set point is not counted."),
                ("Which class should I start with?", "Start with the combat pattern you enjoy, not a damage ranking. The Class Selector matches all 10 classes (26 ascendancies), including Duelist (The Knight / The Master at Arms) and Shadow (Assassin / Infiltrator), by playstyle."),
                ("Do I need an account?", "No. The tools run in your browser; the campaign checklist saves locally."),
            ],
            "other_h": "Other games on BuffForge",
            "other": [("Desktop Pension Squad tools and guides", "/desktop-pension-squad/"),
                      ("AION 2 tools and guides", "/aion-2/"),
                      ("GTA 6 tools and guides", "/gta-6/"),
                      ("ROB RUN tools and guides", "/rob-run/")],
        },
        "ru": {
            "guides_h": "Гайды",
            "guides_note": "Гайдов пока нет. Гайды появятся здесь, только когда мы сможем проверить цифры, — до тех пор ничего не публикуется.",
            "faq_h": "Частые вопросы",
            "faq": [
                ("Когда вышла Path of Exile 2 1.0?", "11 декабря 2026 в 11:00 PST (19:00 UTC), бесплатно на всех платформах. Миры закрыли за 12 часов до этого (11 дек 07:00 UTC). Патчноуты Content Update 1.0.0 вышли 8 декабря 2026."),
                ("Инструменты обновлены под 1.0?", "Да, сверка 12 декабря 2026. Подборщик включает все 10 классов. Страница релиза считает загрузку по 155 ГБ из Steam. В чек-листе 25 наград, включая пять из актов 5–6. Очки The Beast не учтены."),
                ("С какого класса начать?", "С того стиля боя, который вам ближе. Подборщик сопоставляет все 10 классов (26 восхождений), включая Дуэлянта (The Knight / The Master at Arms) и Тень (Assassin / Infiltrator)."),
                ("Нужна ли регистрация?", "Нет. Инструменты работают в браузере, а чек-лист кампании сохраняется локально."),
            ],
            "other_h": "Другие игры на BuffForge",
            "other": [("инструменты и гайды по Desktop Pension Squad", "/ru/desktop-pension-squad/"),
                      ("инструменты и гайды по AION 2", "/ru/aion-2/"),
                      ("инструменты и гайды по GTA 6", "/ru/gta-6/"),
                      ("инструменты и гайды по ROB RUN", "/ru/rob-run/")],
        },
    },
    "silver-palace": {
        "en": {
            "guides_h": "Guides",
            "guides_note": "More Silver Palace 1.0 guides coming soon.",
            "faq_h": "Frequently asked questions",
            "faq": [
                ("What is the hard pity in Silver Palace 1.0?", "Limited-Time Repertoire guarantees the featured 5★ character within 100 pulls (16,000 Reactor Crystals). Limited-Time Monologue (Motive) and Standard banners guarantee a 5★ within 80 pulls (12,800 Crystals)."),
                ("How many safe codes are in Silver Palace?", "There are 36 verified safe codes across Silvernia: 26 street Challenger's Lockboxes, 4 in the Toroid Spine Sewers, 4 unmarked Quest safes, and 2 in city notes."),
                ("Does Silver Palace support Russian?", "Yes — Russian is one of the 12 official launch languages across PC, PS5, iOS, and Android."),
            ],
            "other_h": "Other games on BuffForge",
            "other": [("AION 2 tools and guides", "/aion-2/"), ("Path of Exile 2 tools and guides", "/path-of-exile-2/"), ("Desktop Pension Squad tools", "/desktop-pension-squad/")],
        },
        "ru": {
            "guides_h": "Гайды",
            "guides_note": "Гайды по Silver Palace 1.0 скоро появятся.",
            "faq_h": "Частые вопросы",
            "faq": [
                ("Какой жёсткий гарант в Silver Palace 1.0?", "Временный репертуар гарантирует лимитного 5★ персонажа за 100 круток (16 000 Кристаллов реактора), а Временный монолог (Мотив) и стандартные баннеры — за 80 круток (12 800 кристаллов)."),
                ("Сколько всего кодов сейфов в Silver Palace?", "На релизе 1.0 проверено 36 кодов: 26 Ящиков испытателя на улицах города, 4 сейфа в канализации Центрального тороида, 4 квестовых сейфа и 2 кода из записок."),
                ("Есть ли в Silver Palace русский язык?", "Да, русский входит в 12 официальных языков глобального релиза на ПК, PS5, iOS и Android."),
            ],
            "other_h": "Другие игры на BuffForge",
            "other": [("Инструменты и гайды AION 2", "/ru/aion-2/"), ("Инструменты и гайды Path of Exile 2", "/ru/path-of-exile-2/"), ("Инструменты Desktop Pension Squad", "/ru/desktop-pension-squad/")],
        },
    },
    "dawn-of-war-4": {
        "en": {
            "guides_h": "Guides",
            "guides_note": "No guides published yet.",
            "faq_h": "Frequently asked questions",
            "faq": [
                ("How much XP is needed for max level 30 in Last Stand?", "251,010 total XP per commander, verified across patch 1.0.3 community databases."),
                ("Which commanders are playable at launch?", "Five commanders: Cyrus (Captain), Ezrael (Chaplain), Gorgutz (Warboss), Thothmek (Chronomancer), and Potentia-Delta-9 (Technoarcheologist)."),
                ("How many waves are in Last Stand?", "20 survival waves. Clearing Wave 20 awards 5,100 base XP before match and gear bonuses."),
            ],
            "other_h": "Other games on BuffForge",
            "other": [("Path of Exile 2 tools and guides", "/path-of-exile-2/"), ("GTA 6 tools and guides", "/gta-6/"), ("ROB RUN tools and guides", "/rob-run/")],
        },
        "ru": {
            "guides_h": "Гайды",
            "guides_note": "Гайдов пока нет.",
            "faq_h": "Частые вопросы",
            "faq": [
                ("Сколько XP нужно для 30 уровня в Last Stand?", "251 010 XP на каждого командира (проверено по базам патча 1.0.3)."),
                ("Какие командиры доступны на старте?", "Пять командиров: Cyrus, Ezrael, Gorgutz, Thothmek и Potentia-Delta-9."),
                ("Сколько волн в режиме Last Stand?", "20 волн выживания; полная зачистка 20-й волны даёт 5 100 базового XP до бонусов."),
            ],
            "other_h": "Другие игры на BuffForge",
            "other": [("инструменты и гайды по Path of Exile 2", "/ru/path-of-exile-2/"), ("инструменты и гайды по GTA 6", "/ru/gta-6/"), ("инструменты и гайды по ROB RUN", "/ru/rob-run/")],
        },
    },
}


# ---------------------------------------------------------------- hub chrome
# Hub UI strings for the demo-style hub layout (hero, jump nav, section
# headings, explore, suggest). HUB_COPY (Title / H1 / lede / description)
# is SEO v2 copy and is NOT touched here.
HUB_UI = {
    "en": {
        "eyebrow": "BuffForge / Game hub",
        "cta_tools": "Explore tools",
        "cta_faq": "Quick answers",
        "jump_label": "On this page",
        "jump": [("Tools", "#tools"), ("Preview", "#preview"),
                 ("Search", "#explore"), ("FAQ", "#faq")],
        "tools_kicker": "Start here",
        "tools_h": "Popular tools",
        "tools_sub": "Quick, useful utilities — no account required.",
        "tools_more": "Browse everything",
        "open_tool": "Open tool \u2197",
        "preview_kicker": "Try it now",
        "preview_h": "Interactive tool preview",
        "explore_kicker": "Find what you need",
        "explore_h": "Explore the %s hub",
        "explore_sub": "Search across this hub's tools and questions.",
        "explore_label": "What are you looking for?",
        "explore_placeholder": "Search tools and questions...",
        "explore_search": "Search \u2197",
        "chip_all": "All",
        "chip_tools": "Tools",
        "chip_faq": "FAQ",
        "no_results": "No matching content. Try another keyword.",
        "suggest_kicker": "Community input",
        "suggest_h": "Missing a useful tool?",
        "suggest_p": "Have a calculator, checker or tracker idea? Tell us what you would like to see next.",
        "suggest_btn": "Suggest a tool \u2197",
        "suggest_subject": "Suggest a tool for ",
        "faq_kicker": "Quick answers",
        "side_kicker": "At a glance",
        "langs_meta": "Languages",
        "type_tool": "Tool",
        "type_faq": "FAQ",
        # Rendered only when this language has a guide in data/site.json.
        "guides_kicker": "Read next",
        "open_guide": "Open guide \u2197",
        "chip_guides": "Guides",
        "type_guide": "Guide",
    },
    "ru": {
        "eyebrow": "BuffForge / Игровой хаб",
        "cta_tools": "Смотреть инструменты",
        "cta_faq": "Быстрые ответы",
        "jump_label": "На этой странице",
        "jump": [("Инструменты", "#tools"), ("Превью", "#preview"),
                 ("Поиск", "#explore"), ("Вопросы", "#faq")],
        "tools_kicker": "Начните здесь",
        "tools_h": "Популярные инструменты",
        "tools_sub": "Полезные утилиты — без регистрации.",
        "tools_more": "Смотреть всё",
        "open_tool": "Открыть инструмент \u2197",
        "preview_kicker": "Попробуйте сейчас",
        "preview_h": "Интерактивный предпросмотр",
        "explore_kicker": "Найдите нужное",
        "explore_h": "Поиск по хабу %s",
        "explore_sub": "Поиск по инструментам и вопросам хаба.",
        "explore_label": "Что вы ищете?",
        "explore_placeholder": "Поиск по инструментам и вопросам...",
        "explore_search": "Найти \u2197",
        "chip_all": "Все",
        "chip_tools": "Инструменты",
        "chip_faq": "Вопросы",
        "no_results": "Ничего не найдено. Попробуйте другой запрос.",
        "suggest_kicker": "Мнение сообщества",
        "suggest_h": "Не хватает нужного инструмента?",
        "suggest_p": "Есть идея калькулятора, проверки или трекера? Расскажите, что хотели бы увидеть дальше.",
        "suggest_btn": "Предложить инструмент \u2197",
        "suggest_subject": "Suggest a tool for ",
        "faq_kicker": "Быстрые ответы",
        "side_kicker": "Кратко",
        "langs_meta": "Языка",
        "type_tool": "Инструмент",
        "type_faq": "Вопрос",
        "guides_kicker": "Коротко",
        "open_guide": "Открыть гайд \u2197",
        "chip_guides": "Гайды",
        "type_guide": "Гайд",
    },
}


# Hero stat card per game. Paragraphs are drawn only from the existing
# hub ledes (HUB_COPY) — no new facts.
HUB_HERO = {
    "gta-6": {
        "en": {
            "pill": "GAME HUB · LIVE",
            "h2": "Your GTA 6 workspace, all in one place.",
            "para": "Five tools built on official facts only: a storage check, a launch countdown, an editions comparison, a console compatibility check, and a wanted level helper. No PC version has been officially announced.",
            "wm": "wm-vi",
        },
        "ru": {
            "pill": "ИГРОВОЙ ХАБ · АКТИВЕН",
            "h2": "Ваш хаб GTA 6 — всё в одном месте.",
            "para": "Пять инструментов только по официальным цифрам: проверка места, обратный отсчёт, сравнение изданий, проверка совместимости и помощник по розыску. Версия для ПК официально не анонсирована.",
            "wm": "wm-vi",
        },
    },
    "aion-2": {
        "en": {
            "pill": "GAME HUB · LIVE",
            "h2": "Your AION 2 reset workspace, all in one place.",
            "para": "A daily and weekly tracker for the global servers: tick duties off and watch the countdown to the daily reset and the Wednesday weekly reset. Reset times cite public sources and a review date.",
            "wm": "wm-2",
        },
        "ru": {
            "pill": "ИГРОВОЙ ХАБ · АКТИВЕН",
            "h2": "Ваш хаб сбросов AION 2 — всё в одном месте.",
            "para": "Трекер ежедневных и еженедельных заданий для глобальных серверов: отмечайте задания и следите за отсчётом до сброса. Время сброса — с указанием открытых источников и даты проверки.",
            "wm": "wm-2",
        },
    },
    "desktop-pension-squad": {
        "en": {
            "pill": "GAME HUB · EARLY ACCESS",
            "h2": "Your DPS fusion workspace, all in one place.",
            "para": "Official client v1.0.11. Nine-item fusion odds remain the verified v1.0.9 table (build 27112704) across all 10 level brackets, with an Upgrade Planner, a pre-v1.0.8 diff, and a Soul comparison when you enter sell prices.",
            "wm": "wm-dps",
        },
        "ru": {
            "pill": "ИГРОВОЙ ХАБ · РАННИЙ ДОСТУП",
            "h2": "Ваш хаб слияний DPS — всё в одном месте.",
            "para": "Официальный клиент v1.0.11. Шансы слияния 9 предметов остаются проверенной таблицей v1.0.9 (сборка 27112704) по всем 10 диапазонам, плюс планировщик цели, сравнение с до v1.0.8 и разбор на Soul по введённым ценам.",
            "wm": "wm-dps",
        },
    },
    "rob-run": {
        "en": {
            "pill": "GAME HUB · EARLY ACCESS",
            "h2": "Your ROB RUN workspace, all in one place.",
            "para": "A Federal Raid countdown, a haul calculator, and a squad split. Cash figures are the ones you type. Server news is a separate page of Steam announcements, not a measurement of EU or East US.",
            "wm": "wm-rob",
        },
        "ru": {
            "pill": "ИГРОВОЙ ХАБ · РАННИЙ ДОСТУП",
            "h2": "Хаб ROB RUN — всё в одном месте.",
            "para": "Отсчёт до Федеральной облавы, калькулятор добычи и дележ в отряде. Суммы в деньгах вводите вы. Новости серверов — отдельная страница с объявлениями Steam, без замера EU или East US.",
            "wm": "wm-rob",
        },
    },
    "path-of-exile-2": {
        "en": {
            "pill": "GAME HUB · 1.0 LIVE",
            "h2": "Your Path of Exile 2 1.0 workspace, all in one place.",
            "para": "Launch info for the live 1.0 release, a class selector for all 10 classes, a resistance calculator, and a 25-row campaign checklist. Reviewed 12 Dec 2026.",
            "wm": "wm-poe",
        },
        "ru": {
            "pill": "ИГРОВОЙ ХАБ · 1.0",
            "h2": "Хаб Path of Exile 2 1.0 — всё в одном месте.",
            "para": "Информация о вышедшей 1.0, подборщик всех 10 классов, калькулятор сопротивлений и чек-лист из 25 наград. Сверка 12 декабря 2026.",
            "wm": "wm-poe",
        },
    },
    "silver-palace": {
        "en": {
            "pill": "GAME HUB · LAUNCHED DEC 14",
            "h2": "Your Silver Palace 1.0 pity &amp; Silvernia safe toolkit.",
            "para": "Confirmed 100/80 hard-pity &amp; Reactor Crystals calculator for all five banners plus a searchable database of all 36 Challenger's Lockbox, Sewer, and Quest safe codes.",
            "wm": "wm-aion",
        },
        "ru": {
            "pill": "ИГРОВОЙ ХАБ · РЕЛИЗ 14 ДЕК",
            "h2": "Инструменты для Silver Palace 1.0: гарант и все 36 сейфов.",
            "para": "Калькулятор жёсткого гаранта 100/80 и Кристаллов реактора по всем 5 баннерам, а также быстрый поиск всех 36 кодов сейфов Сильвернии по районам.",
            "wm": "wm-aion",
        },
    },
    "dawn-of-war-4": {
        "en": {
            "pill": "GAME HUB · LAUNCHED DEC 3",
            "h2": "Your Dawn of War IV Last Stand progression planner.",
            "para": "Full Level 1–30 XP table (251,010 max), Wave 1–20 base rewards, run & playtime estimator, and local progress tracking for all five launch commanders.",
            "wm": "wm-poe",
        },
        "ru": {
            "pill": "ИГРОВОЙ ХАБ · РЕЛИЗ 3 ДЕК",
            "h2": "Планировщик прокачки Last Stand в Dawn of War IV.",
            "para": "Полная таблица уровней 1–30 (251 010 XP), награды за 20 волн, расчёт забегов и локальное сохранение прогресса всех 5 командиров.",
            "wm": "wm-poe",
        },
    },
}


# Preview-section copy per game: right-column bullets (existing facts
# only) plus the mini-widget strings. "cta_tool" is the real tool page
# the widget's button opens.
HUB_PREVIEW = {
    "gta-6": {
        "en": {
            "side_h": "One game. Multiple useful checks.",
            "bullets": [
                ("Official facts only",
                 "Storage, launch time, editions and compatibility all cite official sources."),
                ("Out since 19 Nov 2026",
                 "PlayStation 5 and Xbox Series X|S. No announced PC version."),
                ("Wanted helper reviewed 20 Dec 2026",
                 "Dec 8 patch (PS5 01.003.001 / Xbox 1.0.3.1) fixed Wanted levels not applying correctly. No new star or Heat thresholds were published, so the steps are unchanged."),
            ],
            "widget_title": "Storage Space Calculator",
            "widget_small": "Enter your own figures · no assumed GTA 6 install size",
            "label_avail": "Available device storage (GB)",
            "label_req": "Required game storage (GB)",
            "result_remain": "Storage remaining after install",
            "result_need": "Additional storage needed",
            "note_ok": "Based on your custom inputs",
            "note_short": "Your entered requirement exceeds available space",
            "ps_note": "PlayStation lists at least 212 GB of free space for GTA 6 — enter 212 as the required size to check your console.",
            "cta": "Open the storage check",
            "cta_tool": "gta-6-storage-check",
            "hint": "Try \u201cstorage\u201d, \u201ccountdown\u201d, \u201ceditions\u201d or \u201ccompatibility\u201d.",
        },
        "ru": {
            "side_h": "Одна игра. Несколько полезных проверок.",
            "bullets": [
                ("Только официальные цифры",
                 "Место, время выхода, издания и совместимость — всё с указанием официальных источников."),
                ("Вышла 19 ноября 2026",
                 "PlayStation 5 и Xbox Series X|S. Версия для ПК не анонсирована."),
                ("Помощник по уликам сверен 20 декабря 2026",
                 "Патч 8 декабря (PS5 01.003.001 / Xbox 1.0.3.1) исправил неверное применение уровней розыска. Новых порогов звёзд или Heat не публиковали, шаги не менялись."),
            ],
            "widget_title": "Калькулятор места на диске",
            "widget_small": "Введите свои цифры · размер установки не подставляется",
            "label_avail": "Свободное место на устройстве (ГБ)",
            "label_req": "Нужно игре (ГБ)",
            "result_remain": "Останется после установки",
            "result_need": "Нужно освободить ещё",
            "note_ok": "По вашим цифрам",
            "note_short": "Требуемый размер больше свободного места",
            "ps_note": "PlayStation указывает: для GTA 6 нужно не менее 212 ГБ — введите 212 в поле «Нужно игре», чтобы проверить свою консоль.",
            "cta": "Открыть проверку места",
            "cta_tool": "gta-6-storage-check",
            "hint": "Попробуйте «место», «отсчёт», «издания» или «совместимость».",
        },
    },
    "aion-2": {
        "en": {
            "side_h": "One tracker. Every reset covered.",
            "bullets": [
                ("Daily reset 07:00 UTC",
                 "Every day — 10:00 Moscow time."),
                ("Weekly reset Wednesday 07:00 UTC",
                 "Every Wednesday — 10:00 Moscow time."),
                ("No account, saved locally",
                 "The tracker runs in your browser and saves your checkmarks locally."),
            ],
            "widget_title": "Daily Reset Countdown",
            "widget_small": "Live · next reset 07:00 UTC",
            "meta_prefix": "Resets 07:00 UTC daily · your time: ",
            "meta_pending": "Resets 07:00 UTC daily · your time: —",
            "weekly_line": "Weekly reset: Wednesday 07:00 UTC.",
            "cta": "Open the tracker",
            "cta_tool": "aion-2-daily-tracker",
            "hint": "Try \u201ctracker\u201d, \u201creset\u201d or \u201cweekly\u201d.",
        },
        "ru": {
            "side_h": "Один трекер. Все сбросы учтены.",
            "bullets": [
                ("Ежедневный сброс — 10:00 МСК",
                 "Каждый день, 07:00 UTC."),
                ("Еженедельный сброс — среда, 10:00 МСК",
                 "Каждую среду, 07:00 UTC."),
                ("Без регистрации, отметки локально",
                 "Трекер работает в браузере, а отметки сохраняются локально."),
            ],
            "widget_title": "Отсчёт до ежедневного сброса",
            "widget_small": "Вживую · следующий сброс в 10:00 МСК",
            "meta_prefix": "Сброс в 10:00 МСК (07:00 UTC) каждый день · ваше время: ",
            "meta_pending": "Сброс в 10:00 МСК (07:00 UTC) каждый день · ваше время: —",
            "weekly_line": "Еженедельный сброс: среда, 10:00 МСК (07:00 UTC).",
            "cta": "Открыть трекер",
            "cta_tool": "aion-2-daily-tracker",
            "hint": "Попробуйте «трекер», «сброс» или «еженедельный».",
        },
    },
    "desktop-pension-squad": {
        "en": {
            "side_h": "One calculator. Every fusion answered.",
            "bullets": [
                ("v1.0.11 client · v1.0.9 odds table (build 27112704)",
                 "Epic → Legendary (Lv. 20–30+) jumped from 49.88% to 80.00%, and Legendary → Immortal (Lv. 30–40+) jumped from 33.28% to 50.00%."),
                ("New Upgrade Planner inside",
                 "Pick a target confidence (50%–99%) to see exact items and fusions needed — e.g., 18 Epic Lv. 20–30 items reach 96.10% for Legendary+."),
                ("Soul prices stay user-entered",
                 "Blank means unknown, never fabricated. Enter your own in-game sell values to compare EV."),
            ],
            "widget_title": "Fusion Preview",
            "widget_small": "v1.0.11 client · v1.0.9 table (build 27112704) · Epic Lv. 20–30",
            "label_items": "How many Epic items do you have?",
            "stat_fusions": "Complete fusions",
            "leftover_init": "0 leftover items",
            "leftover_one": "1 leftover item",
            "leftover_many": "{n} leftover items",
            "stat_per": "Legendary+ per fuse",
            "stat_per_sub": "80.00% Leg. + 0.25% Imm. (was 50.13%)",
            "stat_atleast": "At least one Legendary+",
            "stat_atleast_sub": "across your fusions",
            "stat_expected": "Expected Legendary+ hits",
            "stat_expected_sub": "average, not a guarantee",
            "source_note": "Verified Epic Lv. 20–30 row from DPSquad Wiki Workshop table (client v1.0.9, Steam build 27112704, read 9 Dec 2026; unchanged in v1.0.11): 19.75% Epic, 80.00% Legendary, 0.25% Immortal. Independent rolls, no pity.",
            "cta": "Open the calculator",
            "cta_tool": "dps-fuse-salvage-calculator",
            "hint": "Try \u201cfuse\u201d, \u201csalvage\u201d or \u201codds\u201d.",
        },
        "ru": {
            "side_h": "Один калькулятор. Все слияния посчитаны.",
            "bullets": [
                ("Клиент v1.0.11 · таблица шансов v1.0.9 (сборка 27112704)",
                 "Epic → Legendary (ур. 20–30+) вырос с 49.88% до 80.00%, а Legendary → Immortal (ур. 30–40+) — с 33.28% до 50.00%."),
                ("Внутри — новый планировщик цели",
                 "Выберите целевой шанс (50%–99%), чтобы узнать точное число предметов — например, 18 Epic ур. 20–30 дают 96.10% на Legendary+."),
                ("Цены Soul вводятся вручную",
                 "Пустое поле — неизвестно, без выдуманных цен. Введите свои цены продажи для сравнения EV."),
            ],
            "widget_title": "Предпросмотр слияния",
            "widget_small": "Клиент v1.0.11 · таблица v1.0.9 (сборка 27112704) · Epic, ур. 20–30",
            "label_items": "Сколько у вас предметов Epic?",
            "stat_fusions": "Полных слияний",
            "leftover_init": "Остаток: 0 шт.",
            "leftover_one": "Остаток: 1 шт.",
            "leftover_many": "Остаток: {n} шт.",
            "stat_per": "Legendary+ за одно слияние",
            "stat_per_sub": "80.00% Leg. + 0.25% Imm. (было 50.13%)",
            "stat_atleast": "Хотя бы один Legendary+",
            "stat_atleast_sub": "по вашим слияниям",
            "stat_expected": "Ожидаемо Legendary+",
            "stat_expected_sub": "в среднем, без гарантии",
            "source_note": "Проверенная строка Epic ур. 20–30 из таблицы Workshop на DPSquad Wiki (клиент v1.0.9, сборка Steam 27112704, сверка 9 декабря 2026; без изменений в v1.0.11): 19.75% Epic, 80.00% Legendary, 0.25% Immortal. Независимые попытки, без гаранта.",
            "cta": "Открыть калькулятор",
            "cta_tool": "dps-fuse-salvage-calculator",
            "hint": "Попробуйте «слияние», «разбор» или «шансы».",
        },
    },
    "rob-run": {
        "en": {
            "side_h": "Calculators use your numbers.",
            "bullets": [
                ("Free Early Access since 4 Nov 2026",
                 "Steam app 4262460. Developed and published by Kefir."),
                ("Federal Raid every 7 days",
                 "Counted from that server’s own opening, not one global clock."),
                ("You type the cash",
                 "No symbol and no price list — Kefir’s FAQ calls it cash."),
            ],
            "widget_title": "Haul minus costs",
            "widget_small": "Example only · you enter both numbers",
            "label_haul": "Haul (cash)",
            "label_cost": "Gear and costs (cash)",
            "result_net": "Net",
            "note": "Not a live price. The full calculator is on the next page.",
            "cta": "Open the calculator",
            "cta_tool": "rob-run-loot-profit-calculator",
            "hint": "Try “raid”, “loot”, “split” or “server”.",
        },
        "ru": {
            "side_h": "Калькуляторы считают ваши цифры.",
            "bullets": [
                ("Бесплатный ранний доступ с 4 ноября 2026",
                 "Steam, приложение 4262460. Разработчик и издатель — Kefir."),
                ("Федеральная облава каждые 7 дней",
                 "Отсчёт идёт от открытия вашего сервера, а не от одной даты на всех."),
                ("Деньги вводите вы",
                 "Символа валюты и прайса нет — в справке Kefir это просто деньги."),
            ],
            "widget_title": "Добыча минус расходы",
            "widget_small": "Только пример · обе цифры ваши",
            "label_haul": "Добыча (деньги)",
            "label_cost": "Снаряжение и расходы (деньги)",
            "result_net": "Итог",
            "note": "Это не живая цена. Полный калькулятор — на следующей странице.",
            "cta": "Открыть калькулятор",
            "cta_tool": "rob-run-loot-profit-calculator",
            "hint": "Попробуйте «облава», «добыча», «делёж» или «сервер».",
        },
    },
    "path-of-exile-2": {
        "en": {
            "side_h": "One game. Launch day covered.",
            "bullets": [
                ("1.0 launched 11 Dec 2026, 11:00 AM PST",
                 "Free to play. Realms closed 11:00 PM PST on 10 Dec. Steam FAQ, 7 Dec 2026."),
                ("10 classes at 1.0",
                 "Eight Early Access classes plus Shadow and Duelist."),
                ("Updated 12 Dec 2026 · Content Update 1.0.0",
                 "Steam lists 155 GB. Exposure −30%, 6 Charm Slots, and Acts 5–6 rewards on the checklist."),
            ],
            "widget_title": "1.0 is live",
            "widget_small": "11 Dec 2026, 11:00 AM PST · free to play",
            "days_one": "day",
            "days_few": "days",
            "days_many": "days",
            "until_suffix": "until 11:00 AM PST",
            "live_label": "Live",
            "released": "Launched 11 Dec 2026, 11:00 AM PST (3:00 AM, 12 Dec, Beijing).",
            "cta": "Open launch info",
            "cta_tool": "poe2-launch-countdown",
            "hint": "Try “countdown”, “class”, “resistance” or “checklist”.",
        },
        "ru": {
            "side_h": "Одна игра. День выхода учтён.",
            "bullets": [
                ("1.0 вышла 11 декабря 2026, 11:00 PST",
                 "Игра бесплатная. Миры закрыли в 23:00 PST 10 декабря. Steam FAQ, 7 декабря 2026."),
                ("10 классов в 1.0",
                 "Восемь классов раннего доступа плюс Тень и Дуэлянт."),
                ("Обновлено 12 дек 2026 · Content Update 1.0.0",
                 "В Steam 155 ГБ. Exposure −30%, 6 амулетов и награды актов 5–6 в чек-листе."),
            ],
            "widget_title": "1.0 уже вышла",
            "widget_small": "11 декабря 2026, 11:00 PST · бесплатно",
            "days_one": "день",
            "days_few": "дня",
            "days_many": "дней",
            "until_suffix": "до 11:00 PST",
            "live_label": "Вышла",
            "released": "Запуск 11 декабря 2026, 11:00 PST (3:00 12 декабря по Пекину).",
            "cta": "Открыть информацию о релизе",
            "cta_tool": "poe2-launch-countdown",
            "hint": "Попробуйте «отсчёт», «класс», «сопротивления» или «чек-лист».",
        },
    },
    "silver-palace": {
        "en": {
            "side_h": "Two launch essentials. Zero invented soft-pity guesses.",
            "bullets": [
                ("100 / 80 Hard Pity Math", "Exact pulls and Reactor Crystals across all 5 launch 1.0 banners (Limited Character, Motive, Standard, Debut)."),
                ("All 36 Safe Codes Verified", "Filter every street lockbox, Toroid Spine Sewer safe, Quest safe, and note code with 1-click copy."),
                ("Local Progress Saving", "Check off opened safes and save your banner pity counts privately in your browser."),
            ],
            "widget_title": "Silver Palace 1.0 Pity &amp; Safes",
            "widget_small": "100/80 hard pity · 36 verified safe codes",
            "cta": "Open Pity Calculator",
            "cta_tool": "silver-palace-pity-calculator",
            "hint": "Try “pity”, “100”, “safe”, “0004” or “sewers”.",
        },
        "ru": {
            "side_h": "Два главных инструмента релиза. Без выдуманного софт-пити.",
            "bullets": [
                ("Точный жёсткий гарант 100 / 80", "Расчёт круток и Кристаллов реактора для всех 5 баннеров 1.0 (Репертуар, Монолог, Стандарт, Новичок)."),
                ("Все 36 кодов сейфов Сильвернии", "Поиск по районам, канализации, квестам и запискам с копированием пароля в 1 клик."),
                ("Локальный трекер прогресса", "Отмечайте открытые сейфы и сохраняйте счётчик круток прямо в браузере."),
            ],
            "widget_title": "Гарант 100/80 и все 36 сейфов",
            "widget_small": "Релиз 1.0 · EN + RU база данных",
            "cta": "Открыть калькулятор гаранта",
            "cta_tool": "silver-palace-pity-calculator",
            "hint": "Попробуйте «гарант», «сейфы», «0004» или «канализация».",
        },
    },
    "dawn-of-war-4": {
        "en": {
            "side_h": "One mode. Every level threshold checked.",
            "bullets": [
                ("251,010 XP to Level 30", "Verified level 1–30 thresholds across patch 1.0.3 community databases."),
                ("5 Launch Commanders", "Separate local progression tracking for Cyrus, Ezrael, Gorgutz, Thothmek & Potentia-Delta-9."),
                ("20 Survival Waves", "Base wave milestones from 100 XP (Wave 1) to 5,100 XP (Wave 20 full clear)."),
            ],
            "widget_title": "Last Stand XP & Level Planner",
            "widget_small": "Patch 1.0.3 · 30 levels · 20 waves",
            "cta": "Open the XP calculator",
            "cta_tool": "dow4-last-stand-xp-calculator",
            "hint": "Try “XP”, “level 30”, “wave 20” or “commanders”.",
        },
        "ru": {
            "side_h": "Один режим. Все пороги уровней проверены.",
            "bullets": [
                ("251 010 XP до 30 уровня", "Сверено по открытым базам патча 1.0.3."),
                ("5 стартовых командиров", "Отдельный локальный трекер для Cyrus, Ezrael, Gorgutz, Thothmek и Potentia-Delta-9."),
                ("20 волн выживания", "Базовые награды от 100 XP (1 волна) до 5 100 XP (20 волна)."),
            ],
            "widget_title": "Калькулятор опыта Last Stand",
            "widget_small": "Патч 1.0.3 · 30 уровней · 20 волн",
            "cta": "Открыть калькулятор XP",
            "cta_tool": "dow4-last-stand-xp-calculator",
            "hint": "Попробуйте «XP», «30 уровень», «20 волна» или «командиры».",
        },
    },
}


def tool_by_id(tool_id):
    for t in TOOLS:
        if t["id"] == tool_id:
            return t
    raise KeyError(tool_id)


HUB_GUIDE_COVERS = {
    "silver-palace-pc-fps-stutter-guide": "/assets/silver-palace/keyart-launch.webp",
    "poe2-1-0-full-release-guide": "/assets/games/path-of-exile-2-wide.jpg",
    "gta-6-ps5-frame-interpolation": "/assets/games/gta-6-wide.jpg",
    "rob-run-kak-ubrat-lagi": "/assets/rob-run/lag-hero.webp",
    "rob-run-failed-to-enter-location": "/assets/rob-run/fel-hero.webp",
    "rob-run-restricted-servers": "/assets/games/rob-run-wide.jpg",
}


def hub_card(lang, game, t):
    import html as _html
    ui = HUB_UI[lang]
    cls = GAME_CLS.get(game["id"], "dps")
    rev = t.get("updated") or t.get("dataReviewed") or ""
    rev_html = '<span class="hub-tool-rev">%s</span>' % rev if rev else ""
    q = _html.escape((t["title"][lang] + " " + t["blurb"][lang]).lower(), quote=True)
    return (
        '<a class="hub-tool %s" href="%s" data-hub-q="%s">'
        '<div class="hub-tool-top"><span class="hub-tool-ico" aria-hidden="true">%s</span>%s</div>'
        '<h3>%s</h3><p>%s</p>'
        '<span class="hub-tool-bottom">%s<span>%s</span></span></a>'
        % (cls, tool_url(lang, t), q,
           ICONS.get(t["id"], ICONS["dps-fuse-salvage-calculator"]), rev_html,
           t["title"][lang], t["blurb"][lang], badge(lang, t), ui["open_tool"])
    )


def guide_card(lang, g):
    import html as _html
    ui = HUB_UI[lang]
    cover = HUB_GUIDE_COVERS.get(g.get("id", ""), "/assets/games/%s-wide.jpg" % g["game"])
    cover_alt = (g.get("coverAlt") or {}).get(lang) or g["title"][lang]
    upd = g.get("updated") or ""
    upd_html = '<span class="hub-tool-rev">%s</span>' % upd if upd else ""
    return (
        '<a class="hub-guide-card" href="%s">'
        '<div class="hub-guide-cover"><img src="%s" alt="%s" loading="lazy"></div>'
        '<div class="hub-guide-body">'
        '<div><div class="hub-tool-top">%s%s</div>'
        '<h3>%s</h3><p>%s</p></div>'
        '<span class="hub-tool-bottom"><span>%s</span><span>%s</span></span></div></a>'
        % (guide_url(lang, g), cover, _html.escape(cover_alt, quote=True),
           badge(lang, g), upd_html,
           g["title"][lang], g["blurb"][lang],
           "Guide" if lang == "en" else "Гайд", ui["open_guide"])
    )


def preview_widget_gta(lang, ui, pv):
    t = tool_by_id(pv["cta_tool"])
    return (
        '<div class="hub-calc"><div class="hub-calc-head">'
        '<div class="hub-calc-icon" aria-hidden="true">%s</div>'
        '<div><h3>%s</h3><small>%s</small></div></div>'
        '<div class="hub-form-row">'
        '<div class="hub-field"><label for="hub-avail">%s</label>'
        '<input id="hub-avail" type="number" min="0" value="250"></div>'
        '<div class="hub-field"><label for="hub-req">%s</label>'
        '<input id="hub-req" type="number" min="0" value="200"></div></div>'
        '<div class="hub-result" id="hub-result"><div>'
        '<span id="hub-result-label">%s</span>'
        '<div class="hub-note" id="hub-result-note">%s</div></div>'
        '<strong id="hub-result-value">50 GB</strong></div>'
        '<p class="hub-note">%s</p>'
        '<p style="margin-top:16px"><a class="btn btn-primary" href="%s">%s %s</a></p></div>'
        % (ICONS["gta-6-storage-check"], pv["widget_title"], pv["widget_small"],
           pv["label_avail"], pv["label_req"], pv["result_remain"], pv["note_ok"],
           pv["ps_note"], tool_url(lang, t), pv["cta"], ARROW_SVG)
    )


def preview_widget_aion(lang, ui, pv):
    t = tool_by_id(pv["cta_tool"])
    return (
        '<div class="hub-calc"><div class="hub-calc-head">'
        '<div class="hub-calc-icon" aria-hidden="true">%s</div>'
        '<div><h3>%s</h3><small>%s</small></div></div>'
        '<div class="countdown-big" id="hub-daily-count">--:--:--</div>'
        '<p class="hub-note" id="hub-daily-meta">%s</p>'
        '<p class="hub-note">%s</p>'
        '<p style="margin-top:16px"><a class="btn btn-primary" href="%s">%s %s</a></p></div>'
        % (ICONS["aion-2-daily-tracker"], pv["widget_title"], pv["widget_small"],
           pv["meta_pending"], pv["weekly_line"], tool_url(lang, t), pv["cta"], ARROW_SVG)
    )


def preview_widget_dps(lang, ui, pv):
    t = tool_by_id(pv["cta_tool"])
    # Verified v1.0.9 (build 27112704) odds for Epic input, Lv. 20-30:
    # Epic 19.75 / Legendary 80.00 / Immortal 0.25 (Legendary+ = 80.25%).
    rows = (
        '<div class="outcome-row"><div class="outcome-meta">'
        '<span class="rarity-label"><span class="rarity-dot" style="--swatch: var(--r-epic)"></span>Epic</span>'
        '<strong>19.75%</strong></div>'
        '<div class="meter"><div class="meter-inner" style="--pct: 19.75%; --swatch: var(--r-epic)"></div></div></div>'
        '<div class="outcome-row"><div class="outcome-meta">'
        '<span class="rarity-label"><span class="rarity-dot" style="--swatch: var(--r-legendary)"></span>Legendary</span>'
        '<strong>80.00%</strong></div>'
        '<div class="meter"><div class="meter-inner" style="--pct: 80.00%; --swatch: var(--r-legendary)"></div></div></div>'
        '<div class="outcome-row"><div class="outcome-meta">'
        '<span class="rarity-label"><span class="rarity-dot" style="--swatch: var(--r-immortal)"></span>Immortal</span>'
        '<strong>0.25%</strong></div>'
        '<div class="meter"><div class="meter-inner" style="--pct: 0.25%; --swatch: var(--r-immortal)"></div></div></div>'
    )
    return (
        '<div class="hub-calc"><div class="hub-calc-head">'
        '<div class="hub-calc-icon" aria-hidden="true">%s</div>'
        '<div><h3>%s</h3><small>%s</small></div></div>'
        '<div class="hub-field"><label for="hub-items">%s</label>'
        '<input id="hub-items" type="number" min="0" value="18"></div>'
        '<div class="stats" style="margin-top:16px">'
        '<div class="stat"><em>%s</em><strong id="hub-fusions">2</strong>'
        '<span id="hub-leftover">%s</span></div>'
        '<div class="stat"><em>%s</em><strong>80.25%%</strong><span>%s</span></div>'
        '<div class="stat"><em>%s</em><strong id="hub-atleast">96.10%%</strong><span>%s</span></div>'
        '<div class="stat"><em>%s</em><strong id="hub-expected">1.61</strong><span>%s</span></div>'
        '</div>'
        '<div class="outcomes" style="margin-top:16px">%s</div>'
        '<p class="hub-note">%s</p>'
        '<p style="margin-top:16px"><a class="btn btn-primary" href="%s">%s %s</a></p></div>'
        % (ICONS["dps-fuse-salvage-calculator"], pv["widget_title"], pv["widget_small"],
           pv["label_items"],
           pv["stat_fusions"], pv["leftover_init"],
           pv["stat_per"], pv["stat_per_sub"],
           pv["stat_atleast"], pv["stat_atleast_sub"],
           pv["stat_expected"], pv["stat_expected_sub"],
           rows, pv["source_note"], tool_url(lang, t), pv["cta"], ARROW_SVG)
    )


def preview_widget_rob(lang, ui, pv):
    t = tool_by_id(pv["cta_tool"])
    return (
        '<div class="hub-calc"><div class="hub-calc-head">'
        '<div class="hub-calc-icon" aria-hidden="true">%s</div>'
        '<div><h3>%s</h3><small>%s</small></div></div>'
        '<div class="hub-form-row">'
        '<div class="hub-field"><label for="hub-haul">%s</label>'
        '<input id="hub-haul" type="number" value="120000" inputmode="decimal"></div>'
        '<div class="hub-field"><label for="hub-cost">%s</label>'
        '<input id="hub-cost" type="number" value="23000" inputmode="decimal"></div></div>'
        '<div class="hub-result" id="hub-result"><span id="hub-net-label">%s</span>'
        '<strong id="hub-net">97000</strong></div>'
        '<p class="hub-note">%s</p>'
        '<p style="margin-top:16px"><a class="btn btn-primary" href="%s">%s %s</a></p></div>'
        % (ICONS["rob-run-loot-profit-calculator"], pv["widget_title"], pv["widget_small"],
           pv["label_haul"], pv["label_cost"], pv["result_net"], pv["note"],
           tool_url(lang, t), pv["cta"], ARROW_SVG)
    )


def preview_widget_poe2(lang, ui, pv):
    t = tool_by_id(pv["cta_tool"])
    return (
        '<div class="hub-calc"><div class="hub-calc-head">'
        '<div class="hub-calc-icon" aria-hidden="true">%s</div>'
        '<div><h3>%s</h3><small>%s</small></div></div>'
        '<div class="countdown-big" id="hub-poe2-count">--</div>'
        '<p class="hub-note" id="hub-poe2-meta">%s</p>'
        '<p style="margin-top:16px"><a class="btn btn-primary" href="%s">%s %s</a></p></div>'
        % (ICONS["poe2-launch-countdown"], pv["widget_title"], pv["widget_small"],
           pv["until_suffix"], tool_url(lang, t), pv["cta"], ARROW_SVG)
    )


def preview_side(lang, ui, pv):
    items = "".join(
        '<div class="hub-side-item"><div class="hub-bullet-icon" aria-hidden="true">%s</div>'
        '<div><strong>%s</strong><span>%s</span></div></div>'
        % (CHIP_ICONS[i], title, sub)
        for i, (title, sub) in enumerate(pv["bullets"]))
    return (
        '<div class="hub-side"><p class="sec-label">%s</p>'
        '<h3 class="hub-side-h">%s</h3><div class="hub-side-list">%s</div></div>'
        % (ui["side_kicker"], pv["side_h"], items)
    )


# ---------------------------------------------------------------- hub JS
# Search is shared by all hubs; each widget script is per game. Tokens
# __ENTRIES__ / __SEARCH_STR__ / __WIDGET_STR__ are replaced with JSON
# in hub_js() — the JS itself is never %-formatted.
HUB_SEARCH_JS = """
(function () {
  var ENTRIES = __ENTRIES__;
  var STR = __SEARCH_STR__;
  var box = document.getElementById('hub-search');
  var results = document.getElementById('hub-results');
  var chips = document.querySelectorAll('.hub-chip');
  var filter = 'all';
  function render() {
    var q = box.value.trim().toLowerCase();
    var hits = ENTRIES.filter(function (e) {
      if (filter !== 'all' && e.type !== filter) return false;
      if (!q) return filter !== 'all';
      return (e.name + ' ' + e.key).toLowerCase().indexOf(q) !== -1;
    });
    if (!q && filter === 'all') {
      results.classList.remove('visible');
      results.innerHTML = '';
      return;
    }
    results.innerHTML = hits.length
      ? hits.map(function (e) {
          return '<a class="hub-result-item" href="' + e.href + '"><b>' +
            e.name + '</b><span>' +
            (e.type === 'tool' ? STR.tool : STR.faq) + ' \\u2192</span></a>';
        }).join('')
      : '<div class="hub-result-item">' + STR.noResults + '</div>';
    results.classList.add('visible');
  }
  box.addEventListener('input', render);
  document.getElementById('hub-search-btn').addEventListener('click', render);
  chips.forEach(function (btn) {
    btn.addEventListener('click', function () {
      chips.forEach(function (x) { x.classList.remove('selected'); });
      btn.classList.add('selected');
      filter = btn.getAttribute('data-filter');
      render();
      box.focus();
    });
  });
  document.querySelectorAll('.hub-jump a').forEach(function (a) {
    a.addEventListener('click', function () {
      document.querySelectorAll('.hub-jump a').forEach(function (x) { x.classList.remove('active'); });
      a.classList.add('active');
    });
  });
})();
"""

# Storage widget: two editable inputs, available minus required.
# Same result logic as the storage-check tool (remaining / additional
# needed); no install size is assumed — both figures come from the visitor.
HUB_WIDGET_GTA = """
(function () {
  var STR = __WIDGET_STR__;
  var avail = document.getElementById('hub-avail');
  var req = document.getElementById('hub-req');
  var box = document.getElementById('hub-result');
  var label = document.getElementById('hub-result-label');
  var note = document.getElementById('hub-result-note');
  var value = document.getElementById('hub-result-value');
  function fmt(n) {
    return n.toLocaleString(STR.locale, {maximumFractionDigits: 2});
  }
  function recalc() {
    var a = Math.max(0, Number(avail.value) || 0);
    var b = Math.max(0, Number(req.value) || 0);
    var diff = a - b;
    if (diff >= 0) {
      label.textContent = STR.remain;
      note.textContent = STR.noteOk;
      value.textContent = fmt(diff) + ' GB';
      value.style.color = '';
      box.classList.remove('short');
    } else {
      label.textContent = STR.need;
      note.textContent = STR.noteShort;
      value.textContent = fmt(-diff) + ' GB';
      value.style.color = 'var(--warm)';
      box.classList.add('short');
    }
  }
  avail.addEventListener('input', recalc);
  req.addEventListener('input', recalc);
  recalc();
})();
"""

# AION 2 widget: live countdown to the next daily reset. Same computation
# as the tracker (nextDailyReset, 07:00 UTC) — copied verbatim, not
# re-derived.
HUB_WIDGET_AION = """
(function () {
  var STR = __WIDGET_STR__;
  function nextDailyReset(now) {
    var d = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate(), 7, 0, 0, 0));
    if (d.getTime() <= now.getTime()) d.setUTCDate(d.getUTCDate() + 1);
    return d;
  }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function fmt(ms) {
    if (ms < 0) ms = 0;
    var s = Math.floor(ms / 1000);
    var h = Math.floor(s / 3600);
    var m = Math.floor((s % 3600) / 60);
    var sec = s % 60;
    return pad(h) + '<span class="unit">h</span>' + pad(m) + '<span class="unit">m</span>' + pad(sec) + '<span class="unit">s</span>';
  }
  var countEl = document.getElementById('hub-daily-count');
  var metaEl = document.getElementById('hub-daily-meta');
  var lastTarget = 0;
  function tick() {
    var now = new Date();
    var nd = nextDailyReset(now);
    countEl.innerHTML = fmt(nd.getTime() - now.getTime());
    if (nd.getTime() !== lastTarget) {
      lastTarget = nd.getTime();
      try {
        metaEl.textContent = STR.metaPrefix + nd.toLocaleString(undefined, {hour: 'numeric', minute: '2-digit', timeZoneName: 'short'});
      } catch (e) {
        metaEl.textContent = STR.metaPrefix + nd.toLocaleString();
      }
    }
  }
  tick();
  setInterval(tick, 1000);
})();
"""

# DPS widget: verified v1.0.9 (build 27112704) Epic, Lv. 20-30.
# P = 0.8025 is Legendary+ (80.00% Legendary + 0.25% Immortal; 19.75% Epic).
# fusions = floor(items / 9);
# at-least-one = 1 - (1 - p)^n; expected = n * p. Same math as the
# calculator (independent rolls, no pity).
HUB_WIDGET_DPS = """
(function () {
  var STR = __WIDGET_STR__;
  var P = 0.8025;
  var itemsEl = document.getElementById('hub-items');
  var fusionsEl = document.getElementById('hub-fusions');
  var leftoverEl = document.getElementById('hub-leftover');
  var atleastEl = document.getElementById('hub-atleast');
  var expectedEl = document.getElementById('hub-expected');
  function pct(x) { return x >= 99.995 ? '100%' : x.toFixed(2) + '%'; }
  function recalc() {
    var n = Math.max(0, Math.floor(Number(itemsEl.value) || 0));
    var fusions = Math.floor(n / 9);
    var left = n - fusions * 9;
    var atLeast = fusions > 0 ? (1 - Math.pow(1 - P, fusions)) * 100 : 0;
    var expected = fusions * P;
    fusionsEl.textContent = fusions;
    leftoverEl.textContent = left === 1 ? STR.leftoverOne : STR.leftoverMany.replace('{n}', left);
    atleastEl.textContent = pct(atLeast);
    expectedEl.textContent = expected.toFixed(2);
  }
  itemsEl.addEventListener('input', recalc);
  recalc();
})();
"""

# ROB RUN hub preview: haul minus costs. Both numbers are the visitor's.
# Empty fields count as zero. No currency symbol.
HUB_WIDGET_ROB = """
(function () {
  var STR = __WIDGET_STR__;
  var haul = document.getElementById('hub-haul');
  var cost = document.getElementById('hub-cost');
  var value = document.getElementById('hub-net');
  var box = document.getElementById('hub-result');
  function num(el) {
    var n = parseFloat(el.value);
    return isFinite(n) ? n : 0;
  }
  function fmt(n) {
    return n.toLocaleString(STR.locale, {maximumFractionDigits: 2});
  }
  function recalc() {
    var net = num(haul) - num(cost);
    value.textContent = fmt(net);
    if (net < 0) box.classList.add('short');
    else box.classList.remove('short');
  }
  haul.addEventListener('input', recalc);
  cost.addEventListener('input', recalc);
  recalc();
})();
"""


HUB_WIDGET_POE2 = """
(function () {
  var STR = __WIDGET_STR__;
  var start = new Date('2026-12-11T11:00:00-08:00');
  var countEl = document.getElementById('hub-poe2-count');
  var metaEl = document.getElementById('hub-poe2-meta');
  function plural(n, forms) {
    var m = Math.abs(n) % 100, d = m % 10;
    if (m > 10 && m < 20) return forms[2];
    if (d > 1 && d < 5) return forms[1];
    if (d === 1) return forms[0];
    return forms[2];
  }
  function tick() {
    var now = new Date();
    if (now < start) {
      var d = Math.max(0, Math.ceil((start - now) / 86400000));
      countEl.textContent = d;
      metaEl.textContent = d + ' ' + plural(d, [STR.daysOne, STR.daysFew, STR.daysMany]) + ' ' + STR.untilSuffix;
    } else {
      countEl.textContent = STR.liveLabel;
      metaEl.textContent = STR.released;
    }
  }
  tick();
  setInterval(tick, 60000);
})();
"""


def hub_js(game_id, lang):
    ui = HUB_UI[lang]
    pv = HUB_PREVIEW[game_id][lang]
    b = HUB_BODY[game_id][lang]
    entries = []
    for t in tools_for(game_id):
        entries.append({"name": t["title"][lang], "key": t["blurb"][lang],
                        "href": tool_url(lang, t), "type": "tool"})
    page_guides = guides_for(game_id, lang)
    for g in page_guides:
        entries.append({"name": g["title"][lang], "key": g["blurb"][lang],
                        "href": guide_url(lang, g), "type": "guide"})
    for q, a in b["faq"]:
        entries.append({"name": q, "key": a, "href": "#faq", "type": "faq"})
    payload = {"noResults": ui["no_results"],
               "tool": ui["type_tool"],
               "faq": ui["type_faq"]}
    template = HUB_SEARCH_JS
    # Label "Гайд" only on hubs that actually list a guide. Other hubs
    # keep the original script byte-for-byte.
    if page_guides:
        payload["guide"] = ui["type_guide"]
        template = template.replace(
            "(e.type === 'tool' ? STR.tool : STR.faq)",
            "(e.type === 'tool' ? STR.tool : (e.type === 'guide' ? STR.guide : STR.faq))")
    search_str = json.dumps(payload, ensure_ascii=False)
    js = template.replace("__ENTRIES__", json.dumps(entries, ensure_ascii=False))
    js = js.replace("__SEARCH_STR__", search_str)
    if game_id == "gta-6":
        wstr = json.dumps({"remain": pv["result_remain"], "need": pv["result_need"],
                           "noteOk": pv["note_ok"], "noteShort": pv["note_short"],
                           "locale": "en-US" if lang == "en" else "ru-RU"},
                          ensure_ascii=False)
        js += HUB_WIDGET_GTA.replace("__WIDGET_STR__", wstr)
    elif game_id == "aion-2":
        wstr = json.dumps({"metaPrefix": pv["meta_prefix"]}, ensure_ascii=False)
        js += HUB_WIDGET_AION.replace("__WIDGET_STR__", wstr)
    elif game_id == "rob-run":
        wstr = json.dumps({"locale": "en-US" if lang == "en" else "ru-RU"},
                          ensure_ascii=False)
        js += HUB_WIDGET_ROB.replace("__WIDGET_STR__", wstr)
    elif game_id == "path-of-exile-2":
        wstr = json.dumps({"daysOne": pv["days_one"], "daysFew": pv["days_few"],
                           "daysMany": pv["days_many"],
                           "untilSuffix": pv["until_suffix"],
                           "liveLabel": pv["live_label"],
                           "released": pv["released"]},
                          ensure_ascii=False)
        js += HUB_WIDGET_POE2.replace("__WIDGET_STR__", wstr)
    elif game_id in ("dawn-of-war-4", "silver-palace"):
        pass
    else:
        wstr = json.dumps({"leftoverOne": pv["leftover_one"],
                           "leftoverMany": pv["leftover_many"]}, ensure_ascii=False)
        js += HUB_WIDGET_DPS.replace("__WIDGET_STR__", wstr)
    js += """
(function(){
  var qf = document.getElementById('hub-tool-filter');
  if (qf) {
    qf.addEventListener('input', function(){
      var v = qf.value.trim().toLowerCase();
      document.querySelectorAll('#tools .hub-tool').forEach(function(c){
        var hay = c.getAttribute('data-hub-q') || c.textContent.toLowerCase();
        c.classList.toggle('hub-hidden', !!v && hay.indexOf(v) === -1);
      });
    });
  }
  var navLinks = Array.prototype.slice.call(document.querySelectorAll('.hub-jump a[href^="#"]'));
  if (navLinks.length && 'IntersectionObserver' in window) {
    var obs = new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        if (e.isIntersecting) {
          var id = '#' + e.target.id;
          navLinks.forEach(function(a){ a.classList.toggle('active', a.getAttribute('href') === id); });
        }
      });
    }, { rootMargin: '-20% 0px -65% 0px' });
    navLinks.forEach(function(a){
      var sec = document.querySelector(a.getAttribute('href'));
      if (sec) obs.observe(sec);
    });
  }
})();
"""
    return "<script>\n" + js + "\n</script>"


def tools_meta_label(lang, n):
    # Stat-card label must agree with the count: "1 Tool" / "5 Tools";
    # Russian: 1 инструмент, 2–4 инструмента, 5+ инструментов.
    if lang == "en":
        return "Tool" if n == 1 else "Tools"
    if n == 1:
        return "Инструмент"
    if n in (2, 3, 4):
        return "Инструмента"
    return "Инструментов"


def hub_page(game_id, lang):
    import html as _html
    c = HUB_COPY[game_id][lang]
    b = HUB_BODY[game_id][lang]
    ui = HUB_UI[lang]
    hero = HUB_HERO[game_id][lang]
    pv = HUB_PREVIEW[game_id][lang]
    game = GAMES_DATA[game_id]
    tools = tools_for(game_id)
    guides = guides_for(game_id, lang)
    hub_path = "/%s/" % game_id if lang == "en" else "/ru/%s/" % game_id
    alt = {"en": "/%s/" % game_id, "ru": "/ru/%s/" % game_id}
    home_label = "Home" if lang == "en" else "Главная"
    home_path = "/" if lang == "en" else "/ru/"
    short = GAMES[game_id]["short"]

    # Hero: eyebrow + H1 + lede (SEO v2 copy, unchanged) + CTAs, and the
    # stat card (status pill, per-game line, honest paragraph, real stats).
    # A Guides jump is added only when this language has a guide.
    jump_items = list(ui["jump"])
    if guides:
        jump_items.insert(1, (b["guides_h"], "#guides"))
    jump = "".join(
        '<a href="%s">%s</a>' % (href, label) for label, href in jump_items)
    gcls = GAME_CLS.get(game_id, "dps")
    cover_img = "/assets/games/%s-wide.jpg" % game["slug"]
    thumb_img = "/assets/games/%s-cover.jpg" % game["slug"]
    prefix = "" if lang == "en" else "/ru"
    sw_order = [("silver-palace", "Silver Palace"), ("path-of-exile-2", "Path of Exile 2"), ("aion-2", "AION 2"), ("desktop-pension-squad", "DPS"), ("rob-run", "ROB RUN"), ("gta-6", "GTA 6"), ("dawn-of-war-4", "Dawn of War IV")]
    gtabs = "".join(
        '<a class="v3-gtab%s" href="%s/%s/"><img src="/assets/games/%s-cover.jpg" alt="">%s</a>'
        % (" active" if gid == game_id else "", prefix, gid, gid, lbl)
        for gid, lbl in sw_order
    )
    guides_cta = ""
    if guides:
        g_btn = ("Read %s" % ("1.0 Guide" if game_id == "path-of-exile-2" else b["guides_h"])) if lang == "en" else ("Гайд по 1.0" if game_id == "path-of-exile-2" else "Гайды")
        guides_cta = '<a class="v3-mpill" style="background:var(--coral);color:#FFF;border-color:var(--coral)" href="%s"><strong style="color:#FFF">%s →</strong></a>' % (guide_url(lang, guides[0]), g_btn)
    guides_pill = ""
    if guides:
        g_lbl = ("Guide" if len(guides) == 1 else "Guides") if lang == "en" else ("Гайд" if len(guides) == 1 else "Гайда")
        guides_pill = '<a class="v3-mpill" href="#guides"><span>%s</span><strong>%d</strong></a>' % (g_lbl, len(guides))

    hero_alt = (("Официальный арт: %s" if lang == "ru" else "%s official key art")
                % game["name"][lang])
    art_credit = "© " + ART_OWNER[game_id]
    hero_html = (
        '<div class="v3-gstrip-wrap"><div class="v3-gstrip"><div class="v3-gtabs">%s</div></div></div>'
        '<section class="v3-hub-hero">'
        '<img class="v3-hub-hero-bg" src="%s" alt="%s">'
        '<div class="v3-hub-hero-grid">'
        '<div class="v3-hub-hero-left">'
        '<div class="v3-crest"><img src="%s" alt=""><span>%s</span><span class="live">● %s</span></div>'
        '<h1>%s</h1><p class="v3-hero-sub">%s</p>'
        '<div class="v3-metrics">'
        '<a class="v3-mpill" href="#tools"><span>%s</span><strong class="hot">%d</strong></a>'
        '%s'
        '<span class="v3-mpill"><span>%s</span><strong>2</strong></span>'
        '%s'
        '</div></div>'
        '<div class="v3-hub-hero-artcard">'
        '<img src="%s" alt="%s">'
        '<div class="v3-hub-hero-artcap"><strong>%s</strong><span>LIVE</span></div>'
        '<p class="art-credit">%s</p>'
        '</div>'
        '</div></section>'
        '<nav class="v3-hub-subnav" aria-label="%s"><div class="v3-hub-subnav-in">%s</div></nav>'
        % (gtabs, cover_img, _html.escape(hero_alt, quote=True),
           thumb_img, game["name"][lang], hero["pill"],
           c["h1"], c["lede"],
           tools_meta_label(lang, len(tools)), len(tools),
           guides_pill, ui["langs_meta"], guides_cta,
           cover_img, _html.escape(hero_alt, quote=True), game["name"][lang],
           art_credit,
           ui["jump_label"], jump)
    )

    # Tools: one card per real tool page (live + pre-launch in one grid).
    # The GTA 6 pre-launch note still appears exactly once, under the grid.
    cards = "".join(hub_card(lang, game, t) for t in tools)
    note = ""
    if any(t["status"] == "pre-launch" for t in tools) and b.get("prelaunch_note"):
        note = '<p class="intro-note">%s</p>' % b["prelaunch_note"]
    qfilter_html = ""
    if len(tools) >= 4:
        qf_ph = ("Filter %s tools..." % short) if lang == "en" else ("Фильтр инструментов %s..." % short)
        qfilter_html = (
            '<div class="hub-quick-filter">'
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
            '<input id="hub-tool-filter" type="search" placeholder="%s" aria-label="%s"></div>'
            % (qf_ph, qf_ph)
        )
    tools_html = (
        '<section class="hub-section" id="tools">'
        '<div class="hub-sec-head"><div><p class="sec-label">%s</p>'
        '<h2>%s</h2><p class="hub-sub">%s</p></div>'
        '<a class="hub-more" href="#explore">%s %s</a></div>'
        '%s<div class="hub-tools">%s</div>%s</section>'
        % (ui["tools_kicker"], ui["tools_h"], ui["tools_sub"],
           ui["tools_more"], ARROW_SVG, qfilter_html, cards, note)
    )

    # Preview: one real working mini-widget + honest bullets. The AION 2
    # reset facts live here now (no standalone Reset section).
    if game_id == "gta-6":
        widget = preview_widget_gta(lang, ui, pv)
    elif game_id == "aion-2":
        widget = preview_widget_aion(lang, ui, pv)
    elif game_id == "rob-run":
        widget = preview_widget_rob(lang, ui, pv)
    elif game_id == "path-of-exile-2":
        widget = preview_widget_poe2(lang, ui, pv)
    elif game_id == "silver-palace":
        _t = tool_by_id(pv["cta_tool"])
        _t2 = tool_by_id("silver-palace-safe-codes")
        widget = (
            '<div class="hub-calc"><div class="hub-calc-head">'
            '<div class="hub-calc-icon" aria-hidden="true">%s</div>'
            '<div><h3>%s</h3><small>%s</small></div></div>'
            '<div class="countdown-big">100 / 80 · 36</div>'
            '<p class="hub-note">%s</p>'
            '<p style="margin-top:16px;display:flex;flex-wrap:wrap;gap:10px">'
            '<a class="btn btn-primary" href="%s">%s %s</a>'
            '<a class="btn btn-secondary" href="%s">%s</a></p></div>'
            % (ICONS["silver-palace-pity-calculator"], pv["widget_title"], pv["widget_small"],
               "Hard pity: 100 Character / 80 Motive · All 36 Safe Codes indexed" if lang == "en" else "Жёсткий гарант: 100 персонаж / 80 мотив · Все 36 кодов сейфов",
               tool_url(lang, _t), pv["cta"], ARROW_SVG,
               tool_url(lang, _t2), "All 36 Safe Codes" if lang == "en" else "Все 36 кодов сейфов")
        )
    elif game_id == "dawn-of-war-4":
        _t = tool_by_id(pv["cta_tool"])
        widget = (
            '<div class="hub-calc"><div class="hub-calc-head">'
            '<div class="hub-calc-icon" aria-hidden="true">%s</div>'
            '<div><h3>%s</h3><small>%s</small></div></div>'
            '<div class="countdown-big">251,010 XP</div>'
            '<p class="hub-note">%s</p>'
            '<p style="margin-top:16px"><a class="btn btn-primary" href="%s">%s %s</a></p></div>'
            % (ICONS["dow4-last-stand-xp-calculator"], pv["widget_title"], pv["widget_small"],
               "Level 1 → 30 · 50 base Wave 20 clears (5,100 XP/run)" if lang == "en" else "Уровень 1 → 30 · 50 полных зачисток 20 волны (5 100 XP)",
               tool_url(lang, _t), pv["cta"], ARROW_SVG)
        )
    else:
        widget = preview_widget_dps(lang, ui, pv)
    if widget.startswith('<div class="hub-calc">'):
        chrome_lbl = "Interactive Workbench" if lang == "en" else "Интерактивный инструмент"
        widget = (
            '<div class="hub-calc"><div class="hub-calc-chrome"><span>%s · %s</span>'
            '<span class="live-pill"><i></i>LIVE</span></div><div class="hub-calc-inner">'
            % (short, chrome_lbl)
        ) + widget[len('<div class="hub-calc">'):-len('</div>')] + '</div></div>'
    preview_html = (
        '<section class="hub-section" id="preview">'
        '<div class="hub-sec-head"><div><p class="sec-label">%s</p>'
        '<h2>%s</h2></div></div>'
        '<div class="hub-workspace">%s%s</div></section>'
        % (ui["preview_kicker"], ui["preview_h"], widget, preview_side(lang, ui, pv))
    )

    # Guides section only exists once THIS language has a live guide
    # (data/site.json top-level "guides", matched on game id and langs).
    # Until then the hub shows no Guides block at all — the placeholder
    # note in HUB_BODY stays unused. A RU-only guide does not open the
    # section on the EN hub.
    # No wiki section: no wiki data exists yet. When wiki data lands in
    # data/site.json, render it here, gated the same way as guides.
    guides_html = ""
    if guides:
        cards = "".join(guide_card(lang, g) for g in guides)
        intro = '<p class="hub-sub">%s</p>' % b["guides_intro"] if b.get("guides_intro") else ""
        guides_html = (
            '<section class="hub-section" id="guides">'
            '<div class="hub-sec-head"><div><p class="sec-label">%s</p>'
            '<h2>%s</h2></div></div>'
            '%s'
            '<div class="hub-guides-grid%s">%s</div></section>'
            % (ui["guides_kicker"], b["guides_h"], intro, " single" if len(guides) == 1 else "", cards)
        )

    # Explore: client-side search over this hub's real tools + FAQ, and a
    # suggest box with a real mailto link (no demo prompt/toast).
    mailto = "mailto:%s?subject=%s" % (
        EMAIL, (ui["suggest_subject"] + game["name"]["en"]).replace(" ", "%20"))
    chips = (
        '<button class="hub-chip selected" type="button" data-filter="all">%s</button>'
        '<button class="hub-chip" type="button" data-filter="tool">%s</button>'
        % (ui["chip_all"], ui["chip_tools"]))
    if guides:
        chips += ('<button class="hub-chip" type="button" data-filter="guide">%s</button>'
                  % ui["chip_guides"])
    chips += ('<button class="hub-chip" type="button" data-filter="faq">%s</button>'
              % ui["chip_faq"])
    explore_html = (
        '<section class="hub-section" id="explore">'
        '<div class="hub-sec-head"><div><p class="sec-label">%s</p>'
        '<h2>%s</h2><p class="hub-sub">%s</p></div></div>'
        '<div class="hub-explore"><div class="hub-browse">'
        '<h3>%s</h3><p class="hub-sub">%s</p>'
        '<div class="hub-searchbox">'
        '<input id="hub-search" type="search" placeholder="%s" aria-label="%s">'
        '<button id="hub-search-btn" type="button">%s</button></div>'
        '<div class="hub-chips">%s</div>'
        '<div class="hub-results" id="hub-results" aria-live="polite"></div>'
        '</div>'
        '<aside class="hub-suggest"><div><p class="sec-label">%s</p>'
        '<h3>%s</h3><p>%s</p></div>'
        '<a class="btn btn-primary" href="%s">%s</a></aside></div></section>'
        % (ui["explore_kicker"], ui["explore_h"] % short, ui["explore_sub"],
           ui["explore_label"], pv["hint"], ui["explore_placeholder"],
           ui["explore_label"], ui["explore_search"],
           chips,
           ui["suggest_kicker"], ui["suggest_h"], ui["suggest_p"],
           mailto, ui["suggest_btn"])
    )

    # FAQ: same Q&As as before (text unchanged), first item open.
    faq_items = "".join(
        '<details%s><summary><h3>%s</h3><span class="plus" aria-hidden="true">'
        '<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6">'
        '<path d="M6 1v10M1 6h10"/></svg></span></summary><p>%s</p></details>'
        % (" open" if i == 0 else "", q, a)
        for i, (q, a) in enumerate(b["faq"]))
    faq_html = (
        '<section class="hub-section faq hub-faq" id="faq">'
        '<p class="sec-label">%s</p><h2>%s</h2>%s</section>'
        % (ui["faq_kicker"], b["faq_h"], faq_items)
    )

    en_editorial_html = ""
    if lang == "en" and game_id == "aion-2":
        en_editorial_html = (
            '<section class="hub-section" id="aion-2-overview">'
            '<p class="sec-label">Overview &amp; Quick Reference</p>'
            '<h2>AION 2 Global Server Reset Times &amp; World Market Rules</h2>'
            '<p>AION 2 global servers run on fixed UTC resets: <strong>daily at 07:00 UTC</strong> and <strong>weekly every Wednesday at 07:00 UTC</strong>. '
            '<strong>Season 2</strong> launched on <strong>December 16, 2026</strong> alongside the new <strong>Brawler</strong> class. '
            'Track your duties on the <a href="/aion-2/daily-tracker/">AION 2 Daily &amp; Weekly Tracker</a> (local browser storage only; clearing cache, incognito mode, or switching devices clears saved checkmarks).</p>'
            '<div style="overflow-x:auto;margin:14px 0">'
            '<table style="width:100%;border-collapse:collapse;background:#fff;border:1px solid #E2E8F0;border-radius:12px;font-size:14.5px">'
            '<thead><tr style="background:#F8FAFC"><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">Reset Window</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">UTC</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">EST (UTC−5)</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">PST (UTC−8)</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">MSK (UTC+3)</th></tr></thead><tbody>'
            '<tr><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6"><strong>Daily Reset</strong></td><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">07:00 daily</td><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">02:00 daily</td><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">23:00 (prev. day)</td><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">10:00 daily</td></tr>'
            '<tr><td style="padding:10px 12px"><strong>Weekly Reset</strong></td><td style="padding:10px 12px">Wed 07:00</td><td style="padding:10px 12px">Wed 02:00</td><td style="padding:10px 12px">Tue 23:00</td><td style="padding:10px 12px">Wed 10:00</td></tr>'
            '</tbody></table></div>'
            '<div style="overflow-x:auto;margin:14px 0">'
            '<table style="width:100%;border-collapse:collapse;background:#fff;border:1px solid #E2E8F0;border-radius:12px;font-size:14.5px">'
            '<thead><tr style="background:#F8FAFC"><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">World Market Rule</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">Verified Value (Checked Dec 26, 2026)</th></tr></thead><tbody>'
            '<tr><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">Launch date</td><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">November 25, 2026 (global servers)</td></tr>'
            '<tr><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">Access</td><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">Membership-only</td></tr>'
            '<tr><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">Daily listing slots</td><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">10 listings per day</td></tr>'
            '<tr><td style="padding:10px 12px">Sales tax</td><td style="padding:10px 12px">20% flat (net = price × 0.8; break-even = buy ÷ 0.8, +25% markup)</td></tr>'
            '</tbody></table></div>'
            '<p>Check your exact net payout and flip profit on the <a href="/aion-2/market-tax-calculator/">AION 2 World Market 20% Tax Calculator</a>. '
            'Official references: <a href="https://aion2.plaync.com/en-us/board/update/view?articleId=6b0fd000aeebab965ff06ba5" target="_blank" rel="noopener noreferrer">NC Update Notice</a> · <a href="https://www.ncsoft.com/en/games/aion2" target="_blank" rel="noopener noreferrer">NCSOFT AION 2 Official Site</a> (checked Dec 26, 2026).</p>'
            '<figure style="margin:16px 0 0;background:#fff;border:1px solid #E2E8F0;border-radius:14px;overflow:hidden">'
            '<img src="/assets/aion-2/season-missions-kr-ui.webp" alt="AION 2 Season Missions in-game reference panel" width="800" height="450" loading="lazy" style="display:block;width:100%;height:auto">'
            '<figcaption style="padding:10px 14px;font-size:13px;color:#475569">In-game Season Missions reference panel (KR UI sample from BuffForge asset library).</figcaption>'
            '</figure>'
            '</section>'
        )
    elif lang == "en" and game_id == "desktop-pension-squad":
        en_editorial_html = (
            '<section class="hub-section" id="dps-overview">'
            '<p class="sec-label">Overview &amp; Version Timeline</p>'
            '<h2>Desktop Pension Squad Version Timeline &amp; Wiki Distribution</h2>'
            '<p><strong>Desktop Pension Squad</strong> launched in free Steam Early Access on <strong>November 11, 2026</strong>. '
            'Use the <a href="/desktop-pension-squad/fuse-salvage-calculator/">Fuse or Salvage Calculator</a> for 9-item Workshop fusions, the <a href="/desktop-pension-squad/supply-rush-calculator/">Supply Rush Calculator</a> for Rush Points &amp; pet unlocks, and the <a href="/desktop-pension-squad/wiki/">Desktop Pension Squad Wiki Search</a> covering <strong>408 searchable entries</strong>.</p>'
            '<div style="overflow-x:auto;margin:14px 0">'
            '<table style="width:100%;border-collapse:collapse;background:#fff;border:1px solid #E2E8F0;border-radius:12px;font-size:14.5px">'
            '<thead><tr style="background:#F8FAFC"><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">Version</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">Key Verified Changes (Checked Dec 26, 2026)</th></tr></thead><tbody>'
            '<tr><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6"><strong>v1.0.9</strong></td><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">Current Workshop fusion probability baseline (Steam build 27112704, read Dec 9, 2026).</td></tr>'
            '<tr><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6"><strong>v1.0.10</strong></td><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">Introduced Supply Rush (16 routes, 720 Rush Points cap, 10/hr offline regen) plus Gift Box &amp; Rudy pets.</td></tr>'
            '<tr><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6"><strong>v1.0.11</strong></td><td style="padding:10px 12px;border-bottom:1px solid #EEF2F6">Dec 17: Gear Slot Enhancement &amp; low-stage EXP/Soul penalty removal. Fusion table unchanged.</td></tr>'
            '<tr><td style="padding:10px 12px"><strong>v1.0.12</strong></td><td style="padding:10px 12px">Dec 24: Soul Dungeon (10 floors, 5 waves w/ Boss each, no entry cost), Trade slots 4→8 (Engraving 104,000 / 366,000 Souls; DLC +2 slots, lock 8h→5h), 2 free Christmas skins (Santa Minos, Santa Girl Mori &amp; Gula), Supply Route Raid final-boss chest auto-collect 300s→200s, Rudy display fix. No fusion or Rush Points rate changes announced.</td></tr>'
            '</tbody></table></div>'
            '<div style="overflow-x:auto;margin:14px 0">'
            '<table style="width:100%;border-collapse:collapse;background:#fff;border:1px solid #E2E8F0;border-radius:12px;font-size:14.5px">'
            '<thead><tr style="background:#F8FAFC"><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">Wiki Category</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">Equipment</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">Stage</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">Skill</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">Pet</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">Mechanic</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">Character</th><th style="padding:10px 12px;text-align:left;border-bottom:1px solid #E2E8F0">Total</th></tr></thead><tbody>'
            '<tr><td style="padding:10px 12px">Entries (<code>dps-wiki-v1.json</code>)</td><td style="padding:10px 12px">180</td><td style="padding:10px 12px">160</td><td style="padding:10px 12px">40</td><td style="padding:10px 12px">12</td><td style="padding:10px 12px">11</td><td style="padding:10px 12px">5</td><td style="padding:10px 12px"><strong>408</strong></td></tr>'
            '</tbody></table></div>'
            '<p>Sources: <a href="https://store.steampowered.com/news/app/5135440/view/662755701940029653" target="_blank" rel="noopener noreferrer">Steam v1.0.12 Patch Notes (Dec 24, 2026)</a> · <a href="https://store.steampowered.com/news/app/5135440/view/1852363463727708" target="_blank" rel="noopener noreferrer">Steam v1.0.10 Patch Notes</a> · <a href="https://dpsquad.wiki/workshop" target="_blank" rel="noopener noreferrer">DPSquad Wiki / Workshop</a> (checked Dec 26, 2026).</p>'
            '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px;margin-top:14px">'
            '<figure style="margin:0;background:#fff;border:1px solid #E2E8F0;border-radius:14px;overflow:hidden"><img src="/assets/dps/heroes-roster-ui.webp" alt="Desktop Pension Squad heroes roster screen" width="800" height="450" loading="lazy" style="display:block;width:100%;height:auto"><figcaption style="padding:10px 14px;font-size:13px;color:#475569">In-game Heroes roster screen (existing BuffForge capture).</figcaption></figure>'
            '<figure style="margin:0;background:#fff;border:1px solid #E2E8F0;border-radius:14px;overflow:hidden"><img src="/assets/dps/stages-progress-ui.webp" alt="Desktop Pension Squad stages progression screen" width="800" height="450" loading="lazy" style="display:block;width:100%;height:auto"><figcaption style="padding:10px 14px;font-size:13px;color:#475569">In-game Stage progression view (existing BuffForge capture).</figcaption></figure>'
            '</div>'
            '</section>'
        )

    body = (
        '<main id="main">%s<div class="wrap">%s%s%s%s%s%s%s</div></main>'
        % (hero_html, crumbs_html(lang, [(game["name"][lang], None)]),
           tools_html, preview_html, guides_html, explore_html, en_editorial_html, faq_html)
    )
    hub_items = []
    pos = 1
    for t in tools:
        hub_items.append({"@type": "ListItem", "position": pos, "name": t["title"][lang], "url": BASE + tool_url(lang, t)})
        pos += 1
    for gd in guides:
        hub_items.append({"@type": "ListItem", "position": pos, "name": gd["title"][lang], "url": BASE + guide_url(lang, gd)})
        pos += 1
    jl = [
        breadcrumb_jsonld(lang, [(home_label, home_path), (game["name"][lang], hub_path)]),
        {
            "@context": "https://schema.org", "@type": "CollectionPage",
            "name": c["h1"], "description": c["desc"], "url": BASE + hub_path, "inLanguage": lang,
            "isPartOf": {"@type": "WebSite", "name": "BuffForge", "url": BASE},
            "mainEntity": {"@type": "ItemList", "numberOfItems": len(hub_items), "itemListElement": hub_items},
        },
    ]
    return page(lang, c["title"], c["desc"], hub_path, alt, body,
                jsonld=jl, games=(game_id,), tail=hub_js(game_id, lang))


# ---------------------------------------------------------------- 404
# Search index for the 404 page: live pages only (home, about, hubs,
# live tools and live guides).
NF_HUB_CARDS = {
    "desktop-pension-squad": ("▦", "fuse or salvage calculator", "калькулятор слияния и разбора"),
    "aion-2": ("✦", "daily & weekly tracker", "трекер ежедневных и еженедельных заданий"),
    "gta-6": ("Ⅵ", "storage check, launch countdown, editions, compatibility, wanted level helper", "проверка места, обратный отсчёт, издания, совместимость, помощник по розыску"),
    "rob-run": ("⬢", "federal raid countdown, loot calculator, server news, jail time calculator", "обратный отсчёт облавы, калькулятор добычи, новости серверов, калькулятор тюремного срока"),
}

NF_SEARCH_JS = """
(function () {
  var DATA = __ENTRIES__;
  var input = document.getElementById('nf-query');
  var results = document.getElementById('nf-results');
  var form = document.getElementById('nf-search-form');
  function render() {
    var q = input.value.trim().toLowerCase();
    if (!q) {
      results.classList.remove('show');
      results.innerHTML = '';
      return;
    }
    var hits = DATA.filter(function (item) {
      return (item.name + ' ' + item.key).toLowerCase().indexOf(q) !== -1;
    });
    results.innerHTML = hits.length
      ? hits.map(function (i) {
          return '<a href="' + i.href + '"><span>' + i.name + '</span><small>' + i.type + ' \\u2197</small></a>';
        }).join('')
      : '<p>__NO_MATCHES__</p>';
    results.classList.add('show');
  }
  input.addEventListener('input', render);
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    render();
    var first = results.querySelector('a');
    if (first) location.href = first.href;
  });
})();
"""


NF_COPY = {
    "en": {
        "home_name": "BuffForge — home", "home_type": "Page",
        "home_key": "home buffforge game tools trackers calculators",
        "about_name": "About BuffForge", "about_type": "Info",
        "about_key": "about mission numbers sources contact feedback",
        "hub_type": "Game hub", "tool_type": "Tool", "guide_type": "Guide",
        "no_matches": "No matches. Try “GTA”, “tracker”, or “calculator”.",
        "eyebrow": "Lost in the game world?",
        "h1": "Looks like a wrong turn.",
        "lead": ("This page might have moved, or the link may be broken. "
                 "Your next useful tool is only a click away."),
        "back": "↖ Back to home", "about_btn": "About BuffForge ↗",
        "other_lang": 'Russian version: <a href="/ru/">BuffForge на русском</a>.',
        "search_ph": "Search tools, hubs, and pages...",
        "search_label": "Search BuffForge", "search_btn": "Search →",
        "sec_eyebrow": "Find your way", "sec_h2": "Where would you like to go?",
        "sec_sub": "Pick up where you left off, or discover something useful.",
        "open_hub": "Open the hub ↗",
        "banner_h": "Something not working?",
        "banner_p": "Broken links and outdated pages happen.",
        "banner_btn": "Get in touch ↗",
        "title": "Page Not Found — BuffForge",
        "desc": "This page does not exist on BuffForge.",
    },
    "ru": {
        "home_name": "BuffForge — главная", "home_type": "Страница",
        "home_key": "главная buffforge игровые инструменты трекеры калькуляторы",
        "about_name": "О проекте BuffForge", "about_type": "Инфо",
        "about_key": "о проекте миссия цифры источники контакты обратная связь",
        "hub_type": "Хаб игры", "tool_type": "Инструмент", "guide_type": "Гайд",
        "no_matches": "Ничего не найдено. Попробуйте «GTA», «трекер» или «калькулятор».",
        "eyebrow": "Заблудились в игровом мире?",
        "h1": "Похоже, вы свернули не туда.",
        "lead": ("Возможно, страница переехала или ссылка сломана. "
                 "Нужный инструмент — в одном клике."),
        "back": "↖ На главную", "about_btn": "О проекте ↗",
        "other_lang": 'English version: <a href="/">BuffForge in English</a>.',
        "search_ph": "Искать инструменты, хабы и страницы...",
        "search_label": "Поиск по BuffForge", "search_btn": "Найти →",
        "sec_eyebrow": "Найдите дорогу", "sec_h2": "Куда вы хотите попасть?",
        "sec_sub": "Продолжите с того места, где остановились, или найдите что-то полезное.",
        "open_hub": "Открыть хаб ↗",
        "banner_h": "Что-то не работает?",
        "banner_p": "Сломанные ссылки и устаревшие страницы случаются.",
        "banner_btn": "Напишите нам ↗",
        "title": "Страница не найдена — BuffForge",
        "desc": "Такой страницы на BuffForge нет.",
    },
}


def not_found_entries(lang):
    c = NF_COPY[lang]
    prefix = "" if lang == "en" else "ru/"
    entries = [
        {"name": c["home_name"], "type": c["home_type"], "href": "/" + prefix,
         "key": c["home_key"]},
        {"name": c["about_name"], "type": c["about_type"], "href": "/%sabout/" % prefix,
         "key": c["about_key"]},
    ]
    for gid in ("silver-palace", "desktop-pension-squad", "aion-2", "gta-6", "rob-run", "path-of-exile-2", "dawn-of-war-4"):
        live = [t for t in tools_for(gid) if t["status"] == "live"]
        entries.append({
            "name": HUB_COPY[gid][lang]["h1"], "type": c["hub_type"],
            "href": "/%s%s/" % (prefix, gid),
            "key": (GAMES_DATA[gid]["name"][lang] + " hub tools guides "
                    + " ".join(t["title"][lang] for t in live)).lower(),
        })
        for t in live:
            entries.append({
                "name": t["title"][lang], "type": c["tool_type"],
                "href": "/%s%s/%s/" % (prefix, gid, tool_slug(t, lang)),
                "key": (t["title"][lang] + " " + t["blurb"][lang]).lower(),
            })
    for g in GUIDES:
        if g.get("status", "live") != "live":
            continue
        langs = g.get("langs")
        if langs is not None and lang not in langs:
            continue
        title = (g.get("title") or {}).get(lang)
        blurb = (g.get("blurb") or {}).get(lang)
        if not title or not blurb:
            continue
        entries.append({
            "name": title, "type": c["guide_type"],
            "href": guide_url(lang, g),
            "key": (title + " " + blurb).lower(),
        })
    return entries


def not_found_page(lang="en"):
    c = NF_COPY[lang]
    prefix = "" if lang == "en" else "ru/"
    cards = ""
    for gid in ("desktop-pension-squad", "aion-2", "gta-6", "rob-run"):
        live = [t for t in tools_for(gid) if t["status"] == "live"]
        n = len(live)
        icon, labels_en, labels_ru = NF_HUB_CARDS[gid]
        labels = labels_en if lang == "en" else labels_ru
        if lang == "en":
            line = "%s — %d live tool%s" % (labels, n, "" if n == 1 else "s")
        else:
            word = ("инструмент" if n == 1 else
                    "инструмента" if n in (2, 3, 4) else "инструментов")
            line = "%s — %d %s" % (labels, n, word)
        cards += (
            '<a class="nf-card" href="/%s%s/"><div class="nf-icon">%s</div>'
            '<h3>%s</h3><p>%s.</p><span>%s</span></a>'
            % (prefix, gid, icon, GAMES_DATA[gid]["name"][lang], line, c["open_hub"]))
    script = ("<script>\n" + NF_SEARCH_JS.replace(
        "__ENTRIES__", json.dumps(not_found_entries(lang), ensure_ascii=False)).replace(
        "__NO_MATCHES__", c["no_matches"]) + "\n</script>")
    body = (
        '<main id="main" class="wrap">%s'
        '<section class="nf-hero"><p class="nf-eyebrow">%s</p>'
        '<div class="nf-num" aria-hidden="true">404</div>'
        '<h1>%s</h1>'
        '<p class="nf-lead">%s</p>'
        '<div class="nf-actions"><a class="btn btn-primary" href="/%s">%s</a>'
        '<a class="btn btn-secondary" href="/%sabout/">%s</a></div>'
        '<p class="nf-ru">%s</p>'
        '<form class="nf-search" id="nf-search-form" role="search">'
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#829993" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m16 16 5 5"/></svg>'
        '<input type="search" id="nf-query" placeholder="%s" aria-label="%s" autocomplete="off">'
        '<button class="btn btn-primary" type="submit">%s</button></form>'
        '<div class="nf-results" id="nf-results" aria-live="polite"></div></section>'
        '<section class="nf-section"><div class="about-sec-top"><div>'
        '<p class="about-eyebrow">%s</p><h2>%s</h2>'
        '<p class="about-sub">%s</p></div></div>'
        '<div class="nf-cards">%s</div></section>'
        '<aside class="nf-banner"><div><h3>%s</h3>'
        '<p>%s</p></div>'
        '<a class="btn btn-secondary" href="/%sabout/#contact">%s</a></aside></main>'
        % (crumbs_html(lang, [("404", None)]), c["eyebrow"], c["h1"], c["lead"],
           prefix, c["back"], prefix, c["about_btn"], c["other_lang"],
           c["search_ph"], c["search_label"], c["search_btn"],
           c["sec_eyebrow"], c["sec_h2"], c["sec_sub"], cards,
           c["banner_h"], c["banner_p"], prefix, c["banner_btn"])
    )
    # 404 page: no hreflang pair, noindex, no canonical.
    switch = "/ru/" if lang == "en" else "/"
    html = ('<!DOCTYPE html>\n<html lang="%s">\n<head>\n%s\n</head>\n<body>\n%s\n%s\n%s\n%s\n</body>\n</html>\n'
            % (lang, head(lang, c["title"], c["desc"], None, None, None, noindex=True),
               header_html(lang, "/%s404.html" % prefix, switch),
               body, footer_html(lang, ("desktop-pension-squad", "aion-2", "gta-6"),
                                  "/%s404.html" % prefix, switch), script))
    return html


# ---------------------------------------------------------------- sitemap / robots / headers

CHANGELOG_ENTRIES = [
    {
        "date": "2026-12-25",
        "game": "Multi-game",
        "en": ("Silver Palace Codes Cleanup & PoE 2 1.0.1 Hotfixes 1–4",
               "Updated Silver Palace Pity Calculator (EN/RU) to match the Dec 23–25 code check: 4 active codes remaining (SP1214, SP777, SP888, SILVERGIFT) and 3 expired (SILVERPALACE1214, JPOOH, SILVERPALACESPB). Logged Path of Exile 2 Patch 1.0.1 Hotfixes 1–4 (Dec 23–24: Hotfix 3 restores chaining projectile copying for Tornado Shot, Blazing Vortex & Tempest of the Snowy Peaks and fixes Pale Sovereign's Demand weapon mod affinities; Hotfixes 1/2/4 address crashes)."),
        "ru": ("Очистка кодов Silver Palace и хотфиксы 1–4 для PoE 2 1.0.1",
               "Обновили калькулятор гаранта Silver Palace (EN/RU) по проверке на 23–25 дек: осталось 4 активных кода (SP1214, SP777, SP888, SILVERGIFT), 3 истекли (SILVERPALACE1214, JPOOH, SILVERPALACESPB). Отметили хотфиксы 1–4 для Path of Exile 2 1.0.1 (23–24 дек: Hotfix 3 вернул копирование цепных снарядов для Tornado Shot, Blazing Vortex и Tempest of the Snowy Peaks и исправил расчёт Pale Sovereign's Demand; Hotfixes 1/2/4 — исправления вылетов)."),
        "url_en": "/silver-palace/pity-calculator/",
        "url_ru": "/ru/silver-palace/pity-calculator/",
    },
    {
        "date": "2026-12-24",
        "game": "Multi-game",
        "en": ("PoE 2 Patch 1.0.1, AION 2 Dramatha & 6th Stigma, DPS v1.0.12 Soul Dungeon & Silver Palace Codes",
               "Updated Path of Exile 2 for Patch 1.0.1 (Dec 23: Trap limit 5→7, Cyclone +28%, Crossbow mana cuts, Shaper of Storms/Winter merge, new supports & uniques). Updated AION 2 Season 2 Guide for the Dec 23 patch (Nest of the Dead Dramatha live, 6th Stigma slot, Combat Info Tracker HUD, PvP burst nerf). Noted Desktop Pension Squad v1.0.12 (Dec 24: Soul Dungeon, Trade Slot Expansion, 2 Christmas skins). Marked Silver Palace code SILVERPALACE1214 expired (Dec 21) with 4 active codes remaining."),
        "ru": ("PoE 2 1.0.1, Dramatha и 6-я стигма в AION 2, DPS v1.0.12 (Soul Dungeon) и коды Silver Palace",
               "Обновили Path of Exile 2 под патч 1.0.1 (23 дек: лимит ловушек 5→7, Cyclone +28%, меньше маны у арбалетов, объединение Shaper of Storms/Winter). Обновили гайд AION 2 под патч 23 дек (Nest of the Dead Dramatha, 6-я стигма, HUD-трекер, нерф бурста в PvP). Отметили DPS v1.0.12 (24 дек: Soul Dungeon, слоты торговли, 2 зимних скина). Пометили SILVERPALACE1214 истёкшим (21 дек), осталось 4 активных кода."),
        "url_en": "/aion-2/season-2-guide/",
        "url_ru": "/ru/aion-2/season-2-guide/",
    },
    {
        "date": "2026-12-21",
        "game": "Multi-game",
        "en": ("Silver Palace 66-Pull Soft Pity & Free Dual 5★ Selectors, ROB RUN Christmas Update & DoW IV Crusade Mode",
               "Updated Silver Palace Pity Calculator for the Dec 19 Silver Studio Letter: soft pity confirmed from pull 66 on all 4 banners (30% peak at 99 on Limited Character / 14.4% Motive / 35.8% Standard), added the +30 Shots apology mail checkbox, noted free 5★ character & Motive selectors, and flagged SILVERPALACE1214 expiring Dec 21. Added highlights for ROB RUN's Dec 18 Christmas Update (gift boxes, 2-seat police car, Steam Awards finalist) and Dawn of War IV Patch 2 + 2027 Crusade Mode roadmap."),
        "ru": ("Silver Palace: софт-пити с 66-й крутки и два 5★ селектора, рождественский патч ROB RUN и Crusade Mode в DoW IV",
               "Обновили калькулятор гаранта Silver Palace по письму от 19 декабря: подтверждён софт-пити с 66-й крутки на всех 4 баннерах (пик 30% на 99-й для персонажа / 14,4% мотив / 35,8% стандарт), добавлен чекбокс на 30 круток компенсации, указаны бесплатные 5★ селекторы и дедлайн SILVERPALACE1214 (21 дек). Также отметили рождественское обновление ROB RUN от 18 дек и Patch 2 / Crusade Mode в Dawn of War IV."),
        "url_en": "/silver-palace/pity-calculator/",
        "url_ru": "/ru/silver-palace/pity-calculator/",
    },
    {
        "date": "2026-12-17",
        "game": "Multi-game",
        "en": ("PoE 2 1.0.0c + Hotfixes, AION 2 Season 2 Live & Known Issues, DPS v1.0.11 & 7 Silver Palace Codes",
               "Updated Path of Exile 2 for Patch 1.0.0c + Dec 17 Hotfixes 1–3 (10 Act 5 Endgame maps, half-price Conquerors troops, Veteran/Elite units). Switched AION 2 Season 2 Guide to live status (34.9 GB patch, 5 presets, Dec 17 maintenance compensation & known issues). Added all 7 active Silver Palace launch codes (SILVERPALACE1214 expires Dec 21) and noted Desktop Pension Squad v1.0.11 Equipment Slot Enhancement (new Soul sink) + Dec 24/31 roadmap."),
        "ru": ("PoE 2 1.0.0c + хотфиксы, старт 2 сезона AION 2, DPS v1.0.11 и 7 промокодов Silver Palace",
               "Обновили Path of Exile 2 под патч 1.0.0c и 3 хотфикса от 17 дек (10 карт 5 акта, войска за полцены, Veteran/Elite). Перевели гайд 2 сезона AION 2 на статус запуска (патч 34,9 ГБ, 5 пресетов, компенсация 17 дек и известные баги). Добавили все 7 активных промокодов Silver Palace (SILVERPALACE1214 до 21 дек) и отметили обновление DPS v1.0.11 (усиление слотов за Soul) и дорожную карту на 24/31 дек."),
        "url_en": "/aion-2/season-2-guide/",
        "url_ru": "/ru/aion-2/season-2-guide/",
    },
    {
        "date": "2026-12-16",
        "game": "Silver Palace",
        "en": ("New Game Hub: Silver Palace 1.0 (Gacha Calculator, 36 Safe Codes & PC FPS Guide)",
               "Launched the Silver Palace hub (EN + RU) with official Elementa Games launch artwork, a confirmed hard-pity calculator for all 5 banners (100 Limited Character / 80 Motive & Standard / 50 Debut), and a searchable district-by-district database of all 36 Challenger's Lockbox, Sewer, Quest, and Note safe codes."),
        "ru": ("Новый раздел: Silver Palace 1.0 (гарант, все 36 сейфов и гайд по FPS на ПК)",
               "Запустили игровой хаб Silver Palace (EN + RU) с официальным артом Elementa Games, калькулятором жёсткого гаранта для всех 5 баннеров (100 персонаж / 80 мотив и стандарт / 50 новичок) и базой всех 36 кодов сейфов с фильтром по районам и локальным трекером."),
        "url_en": "/silver-palace/",
        "url_ru": "/ru/silver-palace/",
    },
    {
        "date": "2026-12-16",
        "game": "Multi-game",
        "en": ("AION 2 Season 2 Launch + DPS v1.0.10 Supply Rush Calculator + ROB RUN Solo Mode",
               "Switched AION 2 Season 2 Guide & Daily Tracker to Dec 16 launch status with Season 2 milestones (Dying Dramata's Nest Dec 23, Middle Abyss Dec 30, SEASON2CELEBRATION code). Launched the Desktop Pension Squad v1.0.10 Supply Rush Calculator (720 Rush Points cap overflow, Gift Chests & Rudy 3,000-pt pet planner). Added ROB RUN's Dec 9 Experimental Solo Mode update and synced PoE 2 1.0.0b sitemap dates."),
        "ru": ("Старт 2 сезона AION 2 + калькулятор Supply Rush DPS v1.0.10 + соло-режим ROB RUN",
               "Перевели гайд и трекер AION 2 на статус старта 2 сезона (16 дек) с вехами сезона (Dying Dramata's Nest 23 дек, Middle Abyss 30 дек, код SEASON2CELEBRATION). Запустили калькулятор Supply Rush для Desktop Pension Squad v1.0.10 (кап 720 Rush Points, сундуки и срок открытия питомца Rudy). Добавили заметку о соло-режиме ROB RUN от 9 декабря и синхронизировали даты PoE 2 1.0.0b в sitemap."),
        "url_en": "/desktop-pension-squad/supply-rush-calculator/",
        "url_ru": "/ru/desktop-pension-squad/supply-rush-calculator/",
    },
    {
        "date": "2026-12-13",
        "game": "AION 2",
        "en": ("Season 2 guide checked against the Dec 11 preview",
               "Corrected carry-over (charged Odyle Energy and dungeon tickets stay; Oath Coins and Daeva Pass Shop Coins reset), dungeon dates, Middle Abyss and Outland on Dec 30, Submerged Life Temple stages, the fifth character slot, and the January–February calendar. Season 2 has not started."),
        "ru": ("Гайд по 2 сезону сверен с превью от 11 декабря",
               "Исправлено, что переносится (заряженная Odyle Energy и билеты остаются; Oath Coins и Daeva Pass Shop Coins сбрасываются), даты подземелий, Middle Abyss и Outland на 30 декабря, стадии Submerged Life Temple, пятый слот персонажа и календарь января–февраля. 2 сезон ещё не начался."),
        "url_en": "/aion-2/season-2-guide/",
        "url_ru": "/ru/aion-2/season-2-guide/",
    },
    {
        "date": "2026-12-12",
        "game": "Path of Exile 2",
        "en": ("1.0 is live: guides, checklist, and download size",
               "Updated English and Russian pages for the 11 Dec 2026 launch. Patch-note figures now follow Content Update 1.0.0. Steam storage is 155 GB. The campaign checklist lists 25 rewards and keeps saved checks on the same rewards. The Beast’s weapon-set point stays unverified."),
        "ru": ("1.0 вышла: гайды, чек-лист и размер загрузки",
               "Английские и русские страницы обновлены под запуск 11 декабря 2026. Цифры патча сверены с Content Update 1.0.0. В Steam 155 ГБ. В чек-листе 25 наград, сохранённые отметки остаются на тех же наградах. Очки The Beast не подтверждены."),
        "url_en": "/path-of-exile-2/1-0-full-release-guide/",
        "url_ru": "/ru/path-of-exile-2/1-0-full-release-guide/",
    },
    {
        "date": "2026-12-09",
        "game": "Path of Exile 2",
        "en": ("Campaign Checklist Permanent Reward Audit + Resistance Calculator linkage",
               "Added automatic missing-stat audit (Spirit, Weapon-Set Points, Fire/Cold/Lightning resists), 1-click gap filters for unclaimed bosses, and direct transfer of free campaign resists into the Resistance Calculator (EN + RU)."),
        "ru": ("Диагностика пропущенных наград PoE 2 + связка с калькулятором сопротивлений",
               "Добавлен автоматический аудит недополученных характеристик (дух, очки оружия, сопротивления), фильтры по пропущенным боссам и передача бесплатных сопротивлений кампании в калькулятор."),
        "url_en": "/path-of-exile-2/campaign-checklist/",
        "url_ru": "/ru/path-of-exile-2/campaign-checklist/",
    },
    {
        "date": "2026-12-09",
        "game": "Desktop Pension Squad",
        "en": ("Fusion Calculator V2 — verified v1.0.9 odds (Steam build 27112704)",
               "Updated all 10 level brackets from DPSquad Wiki Workshop table (Epic→Legendary Lv.20–30+ 49.88% → 80.00%, Legendary→Immortal Lv.30–40+ 33.28% → 50.00%). Added pre-v1.0.8 diff card and Upgrade Planner (50%–99% target confidence). Synced EN + RU Hub & Homepage."),
        "ru": ("Калькулятор слияния V2 — проверенные шансы v1.0.9 (сборка 27112704)",
               "Обновлены все 10 диапазонов уровней по таблице Workshop на DPSquad Wiki (Epic→Legendary ур. 20–30+: 49.88% → 80.00%, Legendary→Immortal ур. 30–40+: 33.28% → 50.00%). Добавлены сравнение с до v1.0.8 и планировщик цели (50%–99%)."),
        "url_en": "/desktop-pension-squad/fuse-salvage-calculator/",
        "url_ru": "/ru/desktop-pension-squad/fuse-salvage-calculator/",
    },
    {
        "date": "2026-12-09",
        "game": "ROB RUN",
        "en": ("Loot Profit Calculator V2 + Jail Time Calculator linkage",
               "Added local Run Logger (route, duration, success/failed extraction), Loot & Profit Analytics (profit/hr ranking, CSV export), and 1-click pace transfer to Jail Time & Authority Calculator (EN + RU)."),
        "ru": ("Калькулятор добычи V2 + связка с калькулятором срока",
               "Добавлены локальный журнал забегов (локация, время, успешный/проваленный выход), аналитика доходности в час с экспортом CSV и передача реального темпа в калькулятор срока и авторитета."),
        "url_en": "/rob-run/loot-profit-calculator/",
        "url_ru": "/ru/rob-run/loot-profit-calculator/",
    },
    {
        "date": "2026-12-07",
        "game": "Path of Exile 2",
        "en": ("1.0 Full Release Guide & Launch Countdown verified",
               "Verified free-to-play launch time (11 Dec 2026, 11:00 AM PST; realms close 10 Dec 11:00 PM PST), all 10 classes, Acts 5–6, and Conquerors notes."),
        "ru": ("Сверка гайда и отсчёта до релиза Path of Exile 2 1.0",
               "Подтверждено время бесплатного старта (11 декабря 2026, 11:00 PST; закрытие миров 10 декабря в 23:00 PST), 10 классов, акты 5–6 и Conquerors."),
        "url_en": "/path-of-exile-2/1-0-full-release-guide/",
        "url_ru": "/ru/path-of-exile-2/1-0-full-release-guide/",
    },
    {
        "date": "2026-12-07",
        "game": "GTA 6",
        "en": ("GTA 6 60 FPS on PS5 Remote Play guide",
               "Documented frame interpolation workflow for PS5 Remote Play on PC monitors with real setup screenshots while noting native PS5 remains 30 FPS."),
        "ru": ("Гайд: 60 FPS в GTA 6 на PS5 через Remote Play",
               "Описана настройка сглаживания кадров для PS5 Remote Play на мониторе ПК со скриншотами, с честной пометкой, что нативно игра работает в 30 FPS."),
        "url_en": "/gta-6/60-fps-ps5/",
        "url_ru": "/ru/gta-6/60-fps-ps5/",
    },
    {
        "date": "2026-12-04",
        "game": "Dawn of War IV",
        "en": ("Last Stand XP Calculator (patch 1.0.3)",
               "Verified 30 commander levels (251,010 XP max), 20-wave XP breakdown, and local progress tracker for all 5 launch commanders."),
        "ru": ("Калькулятор опыта Last Stand (патч 1.0.3)",
               "Сверены 30 уровней командира (251 010 XP), награды за 20 волн и локальный трекер для всех 5 стартовых командиров."),
        "url_en": "/dawn-of-war-4/last-stand-xp-calculator/",
        "url_ru": "/ru/dawn-of-war-4/last-stand-xp-calculator/",
    },
    {
        "date": "2026-12-02",
        "game": "ROB RUN",
        "en": ("Wipe Planner, Jail Time Calculator & Restricted Servers guide",
               "Verified 7-day Federal Raid carry-over rules, Nov 17 Jail Time daily/general caps, and 500-year / $17.99 + TPM 2.0 / Secure Boot requirements."),
        "ru": ("Планировщик вайпа, калькулятор срока и гайд по ограниченным серверам",
               "Проверены правила 7-дневной Федеральной облавы, лимиты срока из патча 17 ноября и требования 500 лет / $17.99 + TPM 2.0 / Secure Boot."),
        "url_en": "/rob-run/wipe-planner/",
        "url_ru": "/ru/rob-run/wipe-planner/",
    },
    {
        "date": "2026-11-29",
        "game": "AION 2",
        "en": ("Season 2 Guide (Dec 16), 20% World Market Tax & Daily Tracker update",
               "Added Nov 25 patch updates (20% World Market tax, new Daily Dungeon, 14-Day Attendance) and Dec 16 Global Season 2 roadmap."),
        "ru": ("Гайд по 2 сезону (16 дек), калькулятор налога 20% и обновление трекера",
               "Учтены изменения патча 25 ноября (налог 20% World Market, новый Daily Dungeon, 14-дневный ивент) и дорожная карта 2 сезона Global."),
        "url_en": "/aion-2/daily-tracker/",
        "url_ru": "/ru/aion-2/daily-tracker/",
    },
]


def changelog_page(lang):
    is_ru = lang == "ru"
    title = ("Журнал обновлений и проверок данных — BuffForge" if is_ru
             else "Data Verification & Update Changelog — BuffForge")
    desc = ("Хронология проверок игровых данных, сборок Steam и обновлений инструментов BuffForge от редактора Chloe Quinn." if is_ru
            else "Chronological log of verified game client builds, patch data checks, and BuffForge tool updates maintained by Chloe Quinn.")
    h1 = "Журнал обновлений и проверок данных" if is_ru else "Data Verification & Update Changelog"
    lede = (
        ("Каждое обновление формул, таблиц шансов и руководств на BuffForge сверяется с открытыми данными клиентов и фиксируется ниже. "
         "Редактор: <a href=\"%s\" target=\"_blank\" rel=\"me noopener\">%s</a>. "
         "Если вы заметили устаревшие цифры, напишите на <a href=\"mailto:%s\">%s</a>.")
        % (EDITOR_URL, EDITOR_NAME, EMAIL, EMAIL)
        if is_ru else
        ("Every formula update, odds table refresh, and guide revision on BuffForge is checked against public client data and logged below. "
         "Maintained by <a href=\"%s\" target=\"_blank\" rel=\"me noopener\">%s</a>. "
         "Spot an outdated number? Email <a href=\"mailto:%s\">%s</a>.")
        % (EDITOR_URL, EDITOR_NAME, EMAIL, EMAIL)
    )
    items_html = []
    for e in CHANGELOG_ENTRIES:
        heading, summary = e["ru" if is_ru else "en"]
        url = e["url_ru" if is_ru else "url_en"]
        open_txt = "Открыть страницу →" if is_ru else "Open page →"
        items_html.append(
            '<article class="about-method-step" style="margin-bottom:14px">'
            '<span class="about-stepnum" style="min-width:96px;font-size:13px">%s</span>'
            '<div><p class="about-eyebrow" style="margin:0 0 4px">%s</p>'
            '<h2 style="margin:0 0 6px;font-size:18px">%s</h2>'
            '<p style="margin:0 0 8px;color:var(--muted)">%s</p>'
            '<a href="%s" style="font-weight:600;color:var(--accent)">%s</a></div></article>'
            % (e["date"], e["game"], heading, summary, url, open_txt)
        )
    canon = "/ru/changelog/" if is_ru else "/changelog/"
    alt = {"en": "/changelog/", "ru": "/ru/changelog/"}
    home_l = "Главная" if is_ru else "Home"
    home_u = "/ru/" if is_ru else "/"
    body = (
        '<main id="main" class="wrap">%s'
        '<section class="about-section" style="padding-top:12px">'
        '<p class="about-eyebrow">%s</p>'
        '<h1 style="margin:0 0 12px">%s</h1>'
        '<p style="max-width:760px;color:var(--muted);line-height:1.65;margin-bottom:28px">%s</p>'
        '<div class="about-method-list">%s</div>'
        '</section></main>'
        % (crumbs_html(lang, [(h1, None)]),
           "История проверок" if is_ru else "Verification Log",
           h1, lede, "".join(items_html))
    )
    jl = [
        breadcrumb_jsonld(lang, [(home_l, home_u), (h1, canon)]),
        {
            "@context": "https://schema.org", "@type": "WebPage",
            "name": h1, "description": desc, "url": BASE + canon, "inLanguage": lang,
            "dateModified": "2026-12-20",
            "author": {"@type": "Person", "name": EDITOR_NAME, "url": EDITOR_URL, "sameAs": [EDITOR_URL]},
        },
    ]
    return page(lang, title, desc, canon, alt, body, jsonld=jl)


def sitemap_xml():
    urls = []

    def add(path, freq, prio, lastmod="2026-11-13"):
        urls.append('  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>\n'
                    '    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>'
                    % (BASE, path, lastmod, freq, prio))

    # Homepage directory cards and the AION 2 hub card were re-checked
    # against the Dec 11 Season 2 preview on 2026-12-13.
    add("/", "weekly", "1.0", "2026-12-20")
    add("/ru/", "weekly", "1.0", "2026-12-20")
    add("/about/", "monthly", "0.6", "2026-12-15")
    add("/ru/about/", "monthly", "0.6", "2026-12-15")
    add("/changelog/", "weekly", "0.6", "2026-12-20")
    add("/ru/changelog/", "weekly", "0.6", "2026-12-20")
    for g in SITE["games"]:
        g_dates = [x.get("updated") for x in (TOOLS + GUIDES) if x.get("game") == g["id"] and x.get("updated")]
        hub_mod = max(g_dates) if g_dates else "2026-12-02"
        add("/%s/" % g["slug"], "weekly", "0.8", hub_mod)
        add("/ru/%s/" % g["slug"], "weekly", "0.8", hub_mod)
    for t in TOOLS:
        if t["status"] != "live":
            continue  # pre-launch tools never enter the submitted sitemap
        lastmod = t.get("updated") or "2026-11-13"
        add("/%s/%s/" % (t["game"], tool_slug(t, "en")), "weekly", "0.9", lastmod)
        add("/ru/%s/%s/" % (t["game"], tool_slug(t, "ru")), "weekly", "0.9", lastmod)
    for g in GUIDES:
        if g.get("status", "live") != "live":
            continue
        langs = g.get("langs") or ["en", "ru"]
        lastmod = g.get("updated") or "2026-11-13"
        for lang in langs:
            if lang not in (g.get("title") or {}):
                continue
            prefix = "" if lang == "en" else "/ru"
            add("%s/%s/%s/" % (prefix, g["game"], guide_slug(g, lang)), "weekly", "0.7", lastmod)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(urls) + "\n</urlset>\n")


def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", rel)


def main():
    write("index.html", home_page("en"))
    write("ru/index.html", home_page("ru"))
    write("about/index.html", about_page("en"))
    write("ru/about/index.html", about_page("ru"))
    write("changelog/index.html", changelog_page("en"))
    write("ru/changelog/index.html", changelog_page("ru"))
    for gid in ("silver-palace", "desktop-pension-squad", "aion-2", "gta-6", "rob-run", "path-of-exile-2", "dawn-of-war-4"):
        write("%s/index.html" % gid, hub_page(gid, "en"))
        write("ru/%s/index.html" % gid, hub_page(gid, "ru"))
    write("404.html", not_found_page("en"))
    write("ru/404.html", not_found_page("ru"))
    write("sitemap.xml", sitemap_xml())
    write("robots.txt", "User-agent: *\nAllow: /\nSitemap: https://buffforge.com/sitemap.xml\n")
    write("_headers",
          "https://buffforge.pages.dev/*\n  X-Robots-Tag: noindex\n\n"
          "https://*.buffforge.pages.dev/*\n  X-Robots-Tag: noindex\n\n/data/*\n  X-Robots-Tag: noindex\n\n/api/*\n  X-Robots-Tag: noindex\n")
    write("_redirects",
          "# Canonical host: www -> bare domain (verify in Cloudflare dashboard too).\n"
          "https://www.buffforge.com/* https://buffforge.com/:splat 301\n"
          "# Default Pages domain -> canonical domain.\n"
          "https://buffforge.pages.dev/* https://buffforge.com/:splat 301\n"
          "# Consolidated thin utility pages (301 to unified hubs/tools).\n"
          "/rob-run/squad-loot-splitter /rob-run/loot-profit-calculator/ 301\n"
          "/rob-run/squad-loot-splitter/ /rob-run/loot-profit-calculator/ 301\n"
          "/ru/rob-run/squad-loot-splitter /ru/rob-run/loot-profit-calculator/ 301\n"
          "/ru/rob-run/squad-loot-splitter/ /ru/rob-run/loot-profit-calculator/ 301\n"
          "/gta-6/launch-countdown /gta-6/storage-check/ 301\n"
          "/gta-6/launch-countdown/ /gta-6/storage-check/ 301\n"
          "/ru/gta-6/launch-countdown /ru/gta-6/storage-check/ 301\n"
          "/ru/gta-6/launch-countdown/ /ru/gta-6/storage-check/ 301\n"
          "/gta-6/editions /gta-6/storage-check/ 301\n"
          "/gta-6/editions/ /gta-6/storage-check/ 301\n"
          "/ru/gta-6/editions /ru/gta-6/storage-check/ 301\n"
          "/ru/gta-6/editions/ /ru/gta-6/storage-check/ 301\n"
          "/gta-6/compatibility /gta-6/storage-check/ 301\n"
          "/gta-6/compatibility/ /gta-6/storage-check/ 301\n"
          "/ru/gta-6/compatibility /ru/gta-6/storage-check/ 301\n"
          "/ru/gta-6/compatibility/ /ru/gta-6/storage-check/ 301\n"
          "/path-of-exile-2/1-0-release-guide /path-of-exile-2/1-0-full-release-guide/ 301\n"
          "/path-of-exile-2/1-0-release-guide/ /path-of-exile-2/1-0-full-release-guide/ 301\n"
          "/ru/path-of-exile-2/1-0-release-guide /ru/path-of-exile-2/1-0-full-release-guide/ 301\n"
          "/ru/path-of-exile-2/1-0-release-guide/ /ru/path-of-exile-2/1-0-full-release-guide/ 301\n")
    print("build done")


if __name__ == "__main__":
    main()
