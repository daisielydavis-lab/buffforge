#!/usr/bin/env python3
"""Path of Exile 2 tools (EN + RU): launch info, class selector,
resistance calculator, campaign checklist.

Run:  cd <repo root> && python3 scripts/build_poe2.py

Reviewed 12 Dec 2026, after 1.0 went live (11 Dec 2026, 11:00 AM PST /
3:00 AM on 12 Dec in Beijing):
- Patch notes: https://pathofexile2.com/community/post/683 (posted
  8 Dec 2026, 01:14 UTC). Live Updates: https://pathofexile2.com/news/1758
- Steam store storage for Windows and macOS, minimum and recommended,
  is 155 GB (US and RU store API, 12 Dec 2026). The 7 Dec FAQ's
  "about 150 GB" and the 5 Dec Mac post's 170 GB stay as dated quotes.
- Resistance penalties follow area level. Dropdown tiers are unchanged.
  The area table is an ExileDB 1.0.0 client read, not a GGG patch line.
- Checklist is 25 rows. Listed weapon-set points are +22. The Beast is
  not counted. Saved checks in bf-poe2-checklist-v1 migrate by reward.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import (BASE, breadcrumb_jsonld, crumbs_html, page)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STEAM_URL = "https://store.steampowered.com/app/2694490/Path_of_Exile_2/"
FAQ_URL = "https://store.steampowered.com/news/app/2694490/view/698783137904199598"
PATCH_NOTES_URL = "https://pathofexile2.com/community/post/683"
WIKI_RES_URL = "https://www.poe2wiki.net/wiki/Resistance"
POE2REF_URL = "https://poe2ref.com/guides/resistances"
WIKI_CLASS_URL = "https://www.poe2wiki.net/wiki/Category:Character_classes"
POE2DB_CLASS_URL = "https://poe2db.tw/us/Character_class"
POEGG_ACT5 = "https://pathofexile.gg/path-of-exile-2-act-5-walkthrough/"
POEGG_ACT6 = "https://pathofexile.gg/path-of-exile-2-act-6-walkthrough/"
EXILEDB_URL = "https://exiledb.com/tools/campaign"
EXILEDB_DEF_URL = "https://exiledb.com/tools/defence"

CANON = {
    "countdown": {"en": "/path-of-exile-2/launch-countdown/",
                  "ru": "/ru/path-of-exile-2/launch-countdown/"},
    "class": {"en": "/path-of-exile-2/class-selector/",
              "ru": "/ru/path-of-exile-2/class-selector/"},
    "resistance": {"en": "/path-of-exile-2/resistance-calculator/",
                   "ru": "/ru/path-of-exile-2/resistance-calculator/"},
    "checklist": {"en": "/path-of-exile-2/campaign-checklist/",
                  "ru": "/ru/path-of-exile-2/campaign-checklist/"},
}

# Checklist data: [act, boss, zone, reward, weapon-set points, spirit].
# Boss and zone names stay in English in both languages (in-game names).
CHECKLIST_EN = [
    ["Act 1", "Beira", "Clearfell", "Cold resistance +10%", 0, 0],
    ["Act 1", "Crowbell", "Hunting Grounds", "Weapon-set points +2", 2, 0],
    ["Act 1", "King in the Mists", "Freythorn", "Spirit +30", 0, 30],
    ["Act 1", "Una\u2019s Lute", "Ogham Farmlands", "Weapon-set points +2", 2, 0],
    ["Act 1", "Candlemass", "Ogham Manor", "Maximum life +20", 0, 0],
    ["Act 2", "Kabala", "Keth", "Weapon-set points +2", 2, 0],
    ["Act 2", "Final Letter", "Deshar", "Weapon-set points +2", 2, 0],
    ["Act 2", "Garukhan shrine", "Spires of Deshar", "Lightning resistance +10%", 0, 0],
    ["Act 2", "Relic Altar", "Valley of the Titans", "Charm slot and selectable bonus", 0, 0],
    ["Act 3", "Mighty Silverfist", "Jungle Ruins", "Weapon-set points +2", 2, 0],
    ["Act 3", "Blackjaw", "Jiquani\u2019s Machinarium", "Fire resistance +10%", 0, 0],
    ["Act 3", "Ignagduk", "Azak Bog", "Spirit +30", 0, 30],
    ["Act 3", "Sacrificial Heart", "Aggorat", "Weapon-set points +2", 2, 0],
    ["Act 3", "Venom Draught", "Venom Crypts", "Selectable permanent modifier", 0, 0],
    ["Act 4", "Shark Fin", "Whakapanu Island", "Defence choice", 0, 0],
    ["Act 4", "Goddess of Justice", "Abandoned Prison", "Flask recovery choice", 0, 0],
    ["Act 4", "Silent Hall", "Eye of Hinekora", "Maximum mana +5%", 0, 0],
    ["Act 4", "Tattoo tests", "Halls of the Dead", "Attribute or resistance choices", 0, 0],
    ["Act 4", "Yama", "Halls of the Dead", "Weapon-set points +2", 2, 0],
    ["Act 4", "Omniphobia", "Journey\u2019s End", "Weapon-set points +2", 2, 0],
    ["Act 5", "Armando, the Showman", "Den of Pleasure", "Weapon-set points +2", 2, 0],
    ["Act 5", "Thrax, Cyclops of Trarthus", "The Grand Arena", "Weapon-set points +2", 2, 0],
    ["Act 5", "Gemcrust Skull", "Blighted Crypt", "Spirit +40", 0, 40],
    ["Act 5", "Mysterious Vial", "Cisterns (Elwynian)", "Maximum life +5%", 0, 0],
    ["Act 6", "Oriana, the Fractured", "Oriana\u2019s Dream", "Weapon-set points +2", 2, 0],
    ["Act 6", "The Beast (speak to Doryani)", "The Ziggurat Refuge", "Weapon-set points +2", 2, 0],
]

# Same rows, Russian act names and reward strings.
CHECKLIST_RU = [
    ["Акт 1", "Beira", "Clearfell", "Сопротивление холоду +10%", 0, 0],
    ["Акт 1", "Crowbell", "Hunting Grounds", "Очки комплектов оружия +2", 2, 0],
    ["Акт 1", "King in the Mists", "Freythorn", "Дух +30", 0, 30],
    ["Акт 1", "Una\u2019s Lute", "Ogham Farmlands", "Очки комплектов оружия +2", 2, 0],
    ["Акт 1", "Candlemass", "Ogham Manor", "Максимум жизни +20", 0, 0],
    ["Акт 2", "Kabala", "Keth", "Очки комплектов оружия +2", 2, 0],
    ["Акт 2", "Final Letter", "Deshar", "Очки комплектов оружия +2", 2, 0],
    ["Акт 2", "Garukhan shrine", "Spires of Deshar", "Сопротивление молнии +10%", 0, 0],
    ["Акт 2", "Relic Altar", "Valley of the Titans", "Ячейка амулета и выбираемый бонус", 0, 0],
    ["Акт 3", "Mighty Silverfist", "Jungle Ruins", "Очки комплектов оружия +2", 2, 0],
    ["Акт 3", "Blackjaw", "Jiquani\u2019s Machinarium", "Сопротивление огню +10%", 0, 0],
    ["Акт 3", "Ignagduk", "Azak Bog", "Дух +30", 0, 30],
    ["Акт 3", "Sacrificial Heart", "Aggorat", "Очки комплектов оружия +2", 2, 0],
    ["Акт 3", "Venom Draught", "Venom Crypts", "Выбираемый постоянный модификатор", 0, 0],
    ["Акт 4", "Shark Fin", "Whakapanu Island", "Выбор защиты", 0, 0],
    ["Акт 4", "Goddess of Justice", "Abandoned Prison", "Выбор восстановления флаконов", 0, 0],
    ["Акт 4", "Silent Hall", "Eye of Hinekora", "Максимум маны +5%", 0, 0],
    ["Акт 4", "Tattoo tests", "Halls of the Dead", "Выбор характеристик или сопротивлений", 0, 0],
    ["Акт 4", "Yama", "Halls of the Dead", "Очки комплектов оружия +2", 2, 0],
    ["Акт 4", "Omniphobia", "Journey\u2019s End", "Очки комплектов оружия +2", 2, 0],
    ["Акт 5", "Armando, the Showman", "Den of Pleasure", "Очки комплектов оружия +2", 2, 0],
    ["Акт 5", "Thrax, Cyclops of Trarthus", "The Grand Arena", "Очки комплектов оружия +2", 2, 0],
    ["Акт 5", "Gemcrust Skull", "Blighted Crypt", "Дух +40", 0, 40],
    ["Акт 5", "Mysterious Vial", "Cisterns (Elwynian)", "Максимум жизни +5%", 0, 0],
    ["Акт 6", "Oriana, the Fractured", "Oriana\u2019s Dream", "Очки комплектов оружия +2", 2, 0],
    ["Акт 6", "The Beast (Doryani)", "The Ziggurat Refuge", "Очки комплектов оружия +2", 2, 0],
]

# Class data: [name, combat, weapon, pace, ease, mobility, impact, blurb].
CLASSES_EN = [
    ["Warrior", "Melee", "Heavy weapons", "Deliberate", 3, 1, 3, "Heavy hits and armour-oriented starting area."],
    ["Monk", "Melee", "Combos", "Fast", 1, 3, 2, "Mobile strikes and elemental combo potential."],
    ["Ranger", "Ranged", "Bows", "Fast", 2, 3, 1, "Bow attacks and movement-oriented play."],
    ["Mercenary", "Ranged", "Crossbows", "Deliberate", 2, 2, 2, "Crossbow ammunition and tactical attacks."],
    ["Witch", "Minions", "Summons", "Deliberate", 3, 1, 2, "Minion and occult skill themes."],
    ["Sorceress", "Spells", "Elements", "Deliberate", 2, 2, 3, "Elemental spellcasting and ranged damage."],
    ["Huntress", "Melee", "Spears", "Fast", 1, 3, 2, "Spear skills with mobile hybrid combat."],
    ["Druid", "Spells", "Shapeshifting", "Flexible", 1, 2, 3, "Shapeshifting and spell-oriented hybrid play."],
    ["Duelist", "Melee", "Swords & stances", "Fast", 2, 3, 2, "New in 1.0 · Swords, parries, stances (The Knight and The Master at Arms)."],
    ["Shadow", "Melee", "Daggers & traps", "Fast", 1, 3, 3, "New in 1.0 · Daggers, Stealth, traps & Shades (Assassin & Infiltrator)."],
]

CLASSES_RU = [
    ["Warrior", "Ближний бой", "Тяжёлое оружие", "Размеренный", 3, 1, 3, "Тяжёлые удары и стартовая область с упором на броню."],
    ["Monk", "Ближний бой", "Комбо", "Быстрый", 1, 3, 2, "Мобильные удары и потенциал стихийных комбо."],
    ["Ranger", "Дальний бой", "Луки", "Быстрый", 2, 3, 1, "Атаки из лука и игра на подвижности."],
    ["Mercenary", "Дальний бой", "Арбалеты", "Размеренный", 2, 2, 2, "Боеприпасы арбалета и тактические атаки."],
    ["Witch", "Приспешники", "Призыв", "Размеренный", 3, 1, 2, "Приспешники и оккультные навыки."],
    ["Sorceress", "Заклинания", "Стихии", "Размеренный", 2, 2, 3, "Стихийные заклинания и урон на дистанции."],
    ["Huntress", "Ближний бой", "Копья", "Быстрый", 1, 3, 2, "Навыки копья и мобильный гибридный бой."],
    ["Druid", "Заклинания", "Смена облика", "Гибкий", 1, 2, 3, "Смена облика и гибрид на заклинаниях."],
    ["Duelist", "Ближний бой", "Мечи и стойки", "Быстрый", 2, 3, 2, "Новинка 1.0 · Мечи, парирование и стойки (The Knight и The Master at Arms)."],
    ["Shadow", "Ближний бой", "Кинжалы и ловушки", "Быстрый", 1, 3, 3, "Новинка 1.0 · Кинжалы, скрытность и ловушки (Assassin и Infiltrator)."],
]

# Resistance penalty presets: (value, label). Values verified on poe2wiki.
PENALTIES_EN = [
    (0, "Act 1 · 0%"), (10, "Act 2 · −10%"), (20, "Act 3 · −20%"),
    (30, "Act 4 · −30%"), (40, "Area level 54–59 · −40%"),
    (50, "Area level 60–64 · −50%"), (60, "Area level 65+ · −60%"),
]
PENALTIES_RU = [
    (0, "Акт 1 · 0%"), (10, "Акт 2 · −10%"), (20, "Акт 3 · −20%"),
    (30, "Акт 4 · −30%"), (40, "Уровень зоны 54–59 · −40%"),
    (50, "Уровень зоны 60–64 · −50%"), (60, "Уровень зоны 65+ · −60%"),
]

POE = {
    "en": {
        "eyebrow": "Path of Exile 2 / Interactive game tools",
        "reviewed": "Data reviewed 20 Dec 2026 · Patch 1.0.0c + Hotfixes 1–5",
        "sources_h": "Sources",
        "explore_h": "Explore more tools",
        "countdown": {
            "title": "PoE 2 Release Date, Download Size & Launch Info | BuffForge",
            "desc": "Path of Exile 2 1.0 is live (11 Dec 2026, 11:00 AM PST). Steam lists 155 GB for PC and Mac, with a download-time estimate and 1.0.0 patch highlights.",
            "h1": "Path of Exile 2 Release Date and Download Size",
            "lede": "Path of Exile 2 1.0 is live. It launched on 11 Dec 2026 at 11:00 AM PST (3:00 AM on 12 Dec in Beijing) and is free to play.",
            "card_title": "PoE 2 Launch Info",
            "reviewed": "Data reviewed 20 Dec 2026 · Official 1.0.0 / 1.0.0c + Hotfixes 1–5 and Steam store page.",
            "pills": ["1.0 is live", "11 Dec 2026, 11:00 AM PST", "Free to play"],
            "date_label": "Release date",
            "date_val": "Dec 11, 2026",
            "access_label": "Access",
            "access_val": "Free to play",
            "hour_label": "Launch",
            "hour_val": "11:00 AM PST · 3:00 AM Dec 12 Beijing",
            "window_h": "Launch time in your zone",
            "window_p": "Launch was 11:00 AM PST on 11 Dec, which is 3:00 AM on 12 Dec in Beijing. Realms closed at 11:00 PM PST on 10 Dec (3:00 PM on 11 Dec in Beijing). The menu below shows both instants in the zone you pick.",
            "zone_label": "Time zone",
            "what_h": "What\u2019s changing in 1.0?",
            "what_p": "Patch 1.0.0c + Hotfixes 1–5 halve Endgame Conquerors troop gold costs, add Veteran (+50%) & Elite (+100%) troops, re-enable 10 Act 5 Endgame maps + 3 Atlas Hideouts (Estate, Farmlands, Prison), rebalance the Act 6 final boss, fix Pathfinder\u2019s Path Seeker, rename Reforging currencies to Sanguar Resin/Thread/Oil, reenable PlayStation multi-account couch co-op, and include Dec 18 minor bug-fix Hotfixes 4–5. Content Update 1.0.0 adds Acts 5–6 (24 areas, 18 bosses), Duelist & Shadow (26 total ascendancies), 6 Charm Slots, Exposure −30%, 50% max item quality, Forgemaster\u2019s Bench, and a 75-point Core Atlas Tree.",
            "steam_link": "Steam FAQ: 1.0 full release (7 Dec 2026)",
            "faq": [
                ("When did Path of Exile 2 1.0 come out?",
                 "It launched on 11 Dec 2026 at 11:00 AM PST, on every supported platform, and it is free to play. Source: the Steam FAQ posted 7 Dec 2026, and GGG’s launch-day Live Updates."),
                ("What time did it launch?",
                 "11:00 AM PST on 11 Dec 2026, which is 3:00 AM on 12 Dec in Beijing. Realms closed at 11:00 PM PST on 10 Dec (3:00 PM on 11 Dec in Beijing), twelve hours early."),
                ("Are the full 1.0 patch notes out?",
                 "Yes. GGG published Content Update 1.0.0 on 8 Dec 2026 (01:14 UTC). Acts 5–6, the new ascendancies, the free Passive Tree refund, 6 Charm Slots, Exposure −30%, and the 75-point Atlas tree are summarized above."),
            ],
            "sources": [("Content Update 1.0.0 Full Release Patch Notes", PATCH_NOTES_URL, "Acts 5–6, 10 classes, balance and item changes"),
                        ("Steam: Path of Exile 2 1.0 Full Release FAQ", FAQ_URL, "11:00 AM PST launch, realm downtime, about 150 GB, achievements, Steam Deck, character migration"),
                        ("Steam store page (Path of Exile 2)", STEAM_URL, "155 GB available space, Windows and macOS, 12 Dec 2026")],
            "js": {"days_one": "day", "days_few": "days", "days_many": "days",
                   "until_suffix": "until 11:00 AM PST",
                   "released": "1.0 is live",
                   "date_only": "Counting down to 11:00 AM PST on 11 Dec 2026.",
                   "check_official": "Launched 11 Dec 2026, 11:00 AM PST (3:00 AM on 12 Dec, Beijing).",
                   "launch_label": "Launch",
                   "realms_label": "Realms closed",
                   "beijing_label": "Beijing"},
        },
        "class": {
            "title": "PoE 2 Class Selector – Find Your Playstyle | BuffForge",
            "desc": "Compare all 10 Path of Exile 2 1.0 classes (26 ascendancies), including Duelist and Shadow, by combat style and pace.",
            "h1": "Path of Exile 2 Class Selector",
            "lede": "Compare all 10 Path of Exile 2 1.0 classes (26 ascendancies), including Duelist and Shadow. Recommendations are playstyle matches, not a damage ranking.",
            "card_title": "PoE 2 Class Selector",
            "pills": ["10 Launch 1.0 classes", "26 Ascendancies", "Duelist & Shadow included"],
            "combat_label": "Combat style",
            "weapon_label": "Preferred weapon or theme",
            "pace_label": "Combat pace",
            "priority_label": "Priority",
            "any": "Any",
            "priorities": ["Ease of entry", "Mobility", "Heavy hits / spell impact"],
            "reset": "Reset preferences",
            "top_h": "Your top matches",
            "all_h": "Compare all classes",
            "note": "Updated for 1.0.0: Duelist (The Knight / The Master at Arms) and Shadow (Assassin / Infiltrator) are included. Builds are not locked to a class\u2019s typical weapons.",
            "guide_h": "Choosing your first class",
            "guide_p": "Start with the combat pattern you enjoy. Check skill requirements, survivability and resource costs before committing to a build. Ascendancy and balance changes may alter your choice.",
            "guide_link": "Class reference",
            "faq": [
                ("Is this a damage ranking?",
                 "No. The selector matches classes to the playstyle you pick — combat style, weapon theme and pace — and the scores are editorial. It does not rank damage or clear speed."),
                ("Are Duelist and Shadow included for 1.0?",
                 "Yes. Both 1.0 classes are scored here: Duelist (The Knight and The Master at Arms, swords and parries) and Shadow (Assassin and Infiltrator, daggers, Stealth, traps, and Shades)."),
                ("Can a class use other weapons?",
                 "Yes. The class decides where you start on the passive tree and which ascendancies you get, not which weapons you are allowed to use."),
            ],
            "sources": [("Path of Exile 2 Wiki: Classes", WIKI_CLASS_URL, "class list"),
                        ("PoE2DB: Character classes", POE2DB_CLASS_URL, "class reference")],
            "js": {"match": "MATCH", "matches": "Matches:", "score": "Preference score:"},
        },
        "resistance": {
            "title": "PoE 2 Resistance Calculator – Caps & Gear Swaps | BuffForge",
            "desc": "Compare uncapped resistances, gear changes and campaign penalties without double-counting.",
            "h1": "Path of Exile 2 Resistance Calculator",
            "lede": "Compare uncapped resistances, gear changes and campaign penalties without double-counting.",
            "card_title": "PoE 2 Resistance Calculator",
            "pills": ["Default max: 75%", "Hard cap: 90%", "Penalty: up to \u221260%"],
            "mode_label": "Input mode",
            "mode_sheet": "Sheet value (after penalty)",
            "mode_raw": "Total bonuses (before penalty)",
            "pen_label": "Current elemental penalty",
            "target_label": "Target elemental penalty",
            "target_same": "Same as current",
            "hint": "Use uncapped totals, not the displayed capped number alone. Old/new gear values represent resistance bonuses on the swapped item.",
            "th_element": "Element", "th_input": "Input %", "th_old": "Old gear",
            "th_new": "New gear", "th_max": "Max %", "th_result": "Projected result",
            "reset": "Reset example",
            "guide_h": "How resistance works",
            "guide_p": "Default maximum resistance is 75% (hard cap 90%). The penalty follows area level and hits fire, cold, and lightning only: 1–15 is 0%, 16–32 is −10%, 33–44 is −20%, 45–53 is −30%, 54–59 is −40%, 60–64 is −50%, and 65+ is −60%. Act 1 is 0%. Most of Act 5 is −40%, with level-60 areas at −50%; Act 6 is −50%. −60% starts at area level 65, after the campaign. These steps are from a 1.0.0 client read (ExileDB), not from the official patch notes. In 1.0.0, Exposure defaults to −30% elemental resistance (up from −20%) and max Charm Slots increased from 3 to 6.",
            "guide_link1": "Resistance mechanics",
            "guide_link2": "Penalty reference",
            "faq": [
                ("What is the resistance cap?",
                 "75% by default. It can be raised to a hard cap of 90% with modifiers that increase maximum resistance."),
                ("Does the campaign penalty hit chaos resistance?",
                 "No. The penalty applies to fire, cold and lightning only. Chaos resistance is unaffected, and the calculator skips the penalty for the chaos row."),
                ("Why does the calculator ask for uncapped numbers?",
                 "The character sheet shows the capped value, which hides how much you actually have. Enter the uncapped total so a gear swap or a new penalty stage is calculated from the real number."),
            ],
            "sources": [("Path of Exile 2 Wiki: Resistance", WIKI_RES_URL, "75% default cap and 90% hard cap"),
                        ("ExileDB defence calculator", EXILEDB_DEF_URL, "1.0.0 client read, build 1.0.0.2, area-level penalties"),
                        ("poe2ref.com: Resistance guide", POE2REF_URL, "penalty reference")],
            "js": {"uncapped": "Uncapped", "gap": "Gap", "overcap": "Overcap",
                   "summary": "Combined resistance shortfall: {n} percentage points (not interchangeable between elements)."},
        },
        "checklist": {
            "title": "PoE 2 Campaign Checklist – Permanent Rewards Tracker | BuffForge",
            "desc": "Track 25 Path of Exile 2 1.0 permanent rewards across Acts 1–6. Spirit +100. Listed weapon-set points +22; The Beast is not counted.",
            "h1": "Path of Exile 2 Campaign Reward Tracker",
            "lede": "Track 25 permanent rewards for the 1.0 campaign, Acts 1–6. Spirit is +100. Listed weapon-set points are +22.",
            "card_title": "PoE 2 Campaign Checklist",
            "pills": ["25 tracked rewards", "Spirit total: +100", "Weapon-set points: +22 listed"],
            "note": "Acts 1–4 stay as listed. Five Act 5–6 rewards are added, and the seven Interlude rows are gone. Gemcrust Skull (+40 Spirit) replaces the Lythara reward. Mysterious Vial (+5% life) replaces Molten One’s Gift and does not stack with it. Listed weapon-set points are +22: +16 from Acts 1–4, plus Armando, Thrax, and Oriana. The Beast (Nexus of Nightmare) is not counted — ExileDB and PoE2Dex list +2, and pathofexile.gg’s Act 6 page does not. The Qimah pillar boon is not listed: 1.0.0 removed it from existing characters, and a new location is not confirmed. Trial of the Ancestors stays excluded.",
            "claimed_label": "Tracked rewards claimed",
            "points_label": "Weapon-set points claimed",
            "spirit_label": "Campaign Spirit claimed",
            "chapter_label": "Chapter",
            "search_label": "Search",
            "search_ph": "Boss, zone, reward",
            "status_label": "Status",
            "all": "All", "missing": "Missing", "claimed": "Claimed",
            "profile_label": "Character profile",
            "export": "Export progress",
            "reset": "Reset this profile",
            "saved": "Saved on this browser.",
            "no_storage": "Local storage unavailable; export progress before closing.",
            "reset_confirm": "Reset this character\u2019s progress?",
            "no_match": "No matching rewards.",
            "guide_h": "How to claim permanent rewards",
            "guide_p": "Mark a reward only after consuming the relevant item or completing the final interaction. A defeated boss alone may not apply the reward. Use a different profile name for each character.",
            "src1": "ExileDB 1.0.0 checklist", "src2": "Act 5 walkthrough", "src3": "Act 6 walkthrough",
            "faq": [
                ("Do I have to kill the boss to get the reward?",
                 "Not always. Several rewards come from consuming an item the boss drops — a skull, an essence, a heart — or from an interaction such as paying respects or applying a tattoo. Mark a row only after that final step."),
                ("What is the +22 weapon-set total?",
                 "Eight +2 rewards in Acts 1–4, plus Armando, Thrax, and Oriana. The Beast is not included, because ExileDB and PoE2Dex list +2 and pathofexile.gg’s Act 6 page does not. Trial of the Ancestors (Act 4) stays excluded: one walkthrough lists it and the other sources do not."),
                ("Does the checklist cover Acts 5–6?",
                 "Yes, for five rewards that ExileDB’s 1.0.0 client read and the pathofexile.gg Act 5 and Act 6 pages agree on. The Beast and the Qimah pillar boon are left off until the sources agree."),
            ],
            "sources": [("ExileDB: PoE 2 campaign checklist", EXILEDB_URL, "1.0.0 client read, build 1.0.0.2"),
                        ("pathofexile.gg: Act 5 walkthrough", POEGG_ACT5, "updated 11 Dec 2026, checked against 1.0 data"),
                        ("pathofexile.gg: Act 6 walkthrough", POEGG_ACT6, "updated 11 Dec 2026; lists Oriana, not The Beast")],
            "js": {"profile_default": "Default"},
        },
    },

    "ru": {
        "eyebrow": "Path of Exile 2 / Интерактивные инструменты",
        "reviewed": "Данные сверены 20 декабря 2026 · Патч 1.0.0c + хотфиксы 1–5",
        "sources_h": "Источники",
        "explore_h": "Другие инструменты",
        "countdown": {
            "title": "PoE 2: дата выхода, размер загрузки и информация о релизе | BuffForge",
            "desc": "Path of Exile 2 1.0 уже вышла (11 декабря 2026, 11:00 PST). В Steam указано 155 ГБ для ПК и Mac, плюс оценка времени загрузки и главные изменения 1.0.0.",
            "h1": "Path of Exile 2: дата выхода и размер загрузки",
            "lede": "Path of Exile 2 1.0 уже вышла. Запуск был 11 декабря 2026 в 11:00 PST (3:00 12 декабря по Пекину). Игра бесплатная.",
            "card_title": "PoE 2: дата выхода",
            "reviewed": "Данные сверены 20 декабря 2026 · Официальные патчноуты 1.0.0 / 1.0.0c + хотфиксы 1–5 и Steam.",
            "pills": ["1.0 уже вышла", "11 декабря 2026, 11:00 PST", "Бесплатно"],
            "date_label": "Дата выхода",
            "date_val": "11 декабря 2026",
            "access_label": "Доступ",
            "access_val": "Бесплатно",
            "hour_label": "Запуск",
            "hour_val": "11:00 PST · 3:00 12 декабря, Пекин",
            "window_h": "Время запуска в вашем поясе",
            "window_p": "Запуск был в 11:00 PST 11 декабря — это 3:00 12 декабря по Пекину. Миры закрыли в 23:00 PST 10 декабря (15:00 11 декабря по Пекину). Меню ниже показывает оба момента в выбранном поясе.",
            "zone_label": "Часовой пояс",
            "what_h": "Что меняется в 1.0?",
            "what_p": "Патч 1.0.0c и хотфиксы 1–5 вдвое снизили цену войск Conquerors в золоте, добавили отряды Veteran (+50%) и Elite (+100%), вернули 10 карт эндгейма из 5 акта и 3 убежища Атласа (Estate, Farmlands, Prison), переработали финального босса 6 акта, починили Path Seeker у Pathfinder, переименовали валюты в Sanguar Resin/Thread/Oil, снова включили диванный кооп с несколькими аккаунтами на PlayStation и добавили мелкие исправления хотфиксов 4–5 от 18 декабря. Релиз 1.0.0 добавил акты 5–6 (24 зоны, 18 боссов), Дуэлянта и Тень, 6 ячеек амулетов, Exposure −30% и дерево Атласа на 75 очков.",
            "steam_link": "Steam FAQ: полный выход 1.0 (7 декабря 2026)",
            "faq": [
                ("Когда вышла Path of Exile 2 1.0?",
                 "11 декабря 2026 года в 11:00 по тихоокеанскому времени, на всех поддерживаемых платформах. Игра бесплатная и уже доступна. Источник — Steam FAQ от 7 декабря 2026 и Live Updates в день запуска."),
                ("Во сколько был запуск?",
                 "11:00 PST 11 декабря 2026, это 3:00 12 декабря по Пекину. Миры закрыли в 23:00 PST 10 декабря (15:00 11 декабря по Пекину), на двенадцать часов раньше."),
                ("Полные патчноуты 1.0 уже вышли?",
                 "Да. GGG опубликовала Content Update 1.0.0 8 декабря 2026 (01:14 UTC). Акты 5–6, новые восхождения, бесплатный возврат очков дерева, 6 ячеек амулетов, Exposure −30% и дерево Атласа на 75 очков собраны выше."),
            ],
            "sources": [("Патчноуты Content Update 1.0.0", PATCH_NOTES_URL, "акты 5–6, 10 классов, баланс и предметы"),
                        ("Steam: FAQ полного выхода Path of Exile 2 1.0", FAQ_URL, "запуск в 11:00 PST, простой миров, около 150 ГБ, достижения, Steam Deck, перенос персонажей"),
                        ("Страница в Steam (Path of Exile 2)", STEAM_URL, "155 ГБ, Windows и macOS, 12 декабря 2026")],
            "js": {"days_one": "день", "days_few": "дня", "days_many": "дней",
                   "until_suffix": "до 11:00 PST",
                   "released": "1.0 уже вышла",
                   "date_only": "Отсчёт до 11:00 PST 11 декабря 2026.",
                   "check_official": "Запуск 11 декабря 2026, 11:00 PST (3:00 12 декабря по Пекину).",
                   "launch_label": "Запуск",
                   "realms_label": "Миры закрыли",
                   "beijing_label": "Пекин"},
        },
        "class": {
            "title": "Подборщик классов PoE 2 — найдите свой стиль игры | BuffForge",
            "desc": "Сравните все 10 классов Path of Exile 2 1.0 (26 восхождений), включая Дуэлянта и Тень, по стилю и темпу боя.",
            "h1": "Подборщик классов Path of Exile 2",
            "lede": "Сравните все 10 классов Path of Exile 2 1.0 (26 восхождений), включая Дуэлянта и Тень. Это подбор по стилю, а не рейтинг урона.",
            "card_title": "Подборщик классов PoE 2",
            "pills": ["10 классов версии 1.0", "26 восхождений", "Дуэлянт и Тень добавлены"],
            "combat_label": "Стиль боя",
            "weapon_label": "Оружие или тема",
            "pace_label": "Темп боя",
            "priority_label": "Приоритет",
            "any": "Любой",
            "priorities": ["Лёгкость входа", "Подвижность", "Тяжёлые удары / мощь заклинаний"],
            "reset": "Сбросить настройки",
            "top_h": "Ваши лучшие совпадения",
            "all_h": "Сравнить все классы",
            "note": "Обновлено для 1.0.0: Дуэлянт (The Knight / The Master at Arms) и Тень (Assassin / Infiltrator). Сборки не привязаны к типичному оружию класса.",
            "guide_h": "Выбор первого класса",
            "guide_p": "Начните с того стиля боя, который нравится. Перед выбором сборки проверьте требования навыков, живучесть и затраты ресурсов. Возвышения и баланс могут изменить выбор.",
            "guide_link": "Справочник классов",
            "faq": [
                ("Это рейтинг урона?",
                 "Нет. Подборщик сопоставляет классы с выбранным вами стилем игры — стилем боя, темой оружия и темпом, — а оценки редакционные. Урон и скорость зачистки он не ранжирует."),
                ("Дуэлянт и Тень уже добавлены для 1.0?",
                 "Да. Оба новых класса 1.0 уже в подборщике: Дуэлянт (The Knight и The Master at Arms, мечи и парирование) и Тень (Assassin и Infiltrator, кинжалы, скрытность и ловушки)."),
                ("Может ли класс использовать другое оружие?",
                 "Да. Класс определяет, где вы начинаете на дереве пассивных навыков и какие возвышения получаете, а не какое оружие вам разрешено использовать."),
            ],
            "sources": [("Path of Exile 2 Wiki: классы", WIKI_CLASS_URL, "список классов"),
                        ("PoE2DB: классы персонажей", POE2DB_CLASS_URL, "справочник классов")],
            "js": {"match": "СОВПАДЕНИЕ", "matches": "Совпадает:", "score": "Оценка предпочтения:"},
        },
        "resistance": {
            "title": "Калькулятор сопротивлений PoE 2 — капы и замена вещей | BuffForge",
            "desc": "Сравните сопротивления без капа, смену вещей и штрафы кампании без двойного учёта.",
            "h1": "Калькулятор сопротивлений Path of Exile 2",
            "lede": "Сравните сопротивления без капа, смену вещей и штрафы кампании без двойного учёта.",
            "card_title": "Калькулятор сопротивлений PoE 2",
            "pills": ["Максимум по умолчанию: 75%", "Жёсткий кап: 90%", "Штраф: до −60%"],
            "mode_label": "Режим ввода",
            "mode_sheet": "Текущее (после штрафа)",
            "mode_raw": "Сумма бонусов (до штрафа)",
            "pen_label": "Текущий штраф стихий",
            "target_label": "Целевой штраф стихий",
            "target_same": "Как сейчас",
            "hint": "Вводите суммы без капа, а не только отображаемое число с капом. Значения старой/новой вещи — это бонусы сопротивления на заменяемом предмете.",
            "th_element": "Стихия", "th_input": "Ввод %", "th_old": "Старая вещь",
            "th_new": "Новая вещь", "th_max": "Макс %", "th_result": "Прогноз",
            "reset": "Сбросить пример",
            "guide_h": "Как работают сопротивления",
            "guide_p": "Максимум сопротивления по умолчанию — 75% (жёсткий кап 90%). Штраф зависит от уровня зоны и бьёт только по огню, холоду и молнии: 1–15 — 0%, 16–32 — −10%, 33–44 — −20%, 45–53 — −30%, 54–59 — −40%, 60–64 — −50%, 65+ — −60%. В акте 1 штраф 0%. Большая часть акта 5 — −40%, зоны 60 уровня — −50%; акт 6 — −50%. −60% начинается с уровня зоны 65, уже после кампании. Эти ступени — чтение клиента 1.0.0 (ExileDB), не строка официальных патчноутов. В 1.0.0 Exposure по умолчанию снижает резисты на −30% (было −20%), а ячеек амулетов стало 6 вместо 3.",
            "guide_link1": "Механика сопротивлений",
            "guide_link2": "Справочник по штрафам",
            "faq": [
                ("Какой кап сопротивлений?",
                 "75% по умолчанию. Его можно поднять до жёсткого капа в 90% модификаторами, увеличивающими максимум сопротивления."),
                ("Штраф кампании бьёт по сопротивлению хаосу?",
                 "Нет. Штраф действует только на огонь, холод и молнию. Сопротивление хаосу не затрагивается, и калькулятор пропускает штраф для строки хаоса."),
                ("Зачем калькулятор просит числа без капа?",
                 "На панели персонажа показано значение с капом, которое скрывает реальную сумму. Введите сумму без капа, чтобы замена вещи или новый этап штрафа считались от настоящего числа."),
            ],
            "sources": [("Path of Exile 2 Wiki: сопротивления", WIKI_RES_URL, "кап 75% и жёсткий кап 90%"),
                        ("Калькулятор защиты ExileDB", EXILEDB_DEF_URL, "чтение клиента 1.0.0, сборка 1.0.0.2, штраф по уровню зоны"),
                        ("poe2ref.com: гайд по сопротивлениям", POE2REF_URL, "справочник по штрафам")],
            "js": {"uncapped": "Без капа", "gap": "Не хватает", "overcap": "Сверх капа",
                   "summary": "Общий дефицит сопротивлений: {n} процентных пунктов (между стихиями не переносится)."},
        },
        "checklist": {
            "title": "Чек-лист кампании PoE 2 — трекер постоянных наград | BuffForge",
            "desc": "25 постоянных наград Path of Exile 2 1.0 в актах 1–6. Дух +100. В списке +22 очка комплектов; The Beast не учтён.",
            "h1": "Трекер наград кампании Path of Exile 2",
            "lede": "25 постоянных наград кампании 1.0, акты 1–6. Дух +100. В списке +22 очка комплектов оружия.",
            "card_title": "Чек-лист кампании PoE 2",
            "pills": ["25 отслеживаемых наград", "Всего духа: +100", "Очков комплектов: +22 в списке"],
            "note": "Акты 1–4 оставлены как были. Добавлены пять наград актов 5–6, семь строк интерлюдий убраны. Gemcrust Skull (+40 духа) заменяет награду Lythara. Mysterious Vial (+5% жизни) заменяет Molten One’s Gift и с ним не складывается. В списке +22 очка комплектов: +16 из актов 1–4 плюс Armando, Thrax и Oriana. The Beast (Nexus of Nightmare) не учтён: ExileDB и PoE2Dex дают +2, а страница акта 6 на pathofexile.gg — нет. Благословение столпов Qimah не в списке: в 1.0.0 его сняли с существующих персонажей, а новое место не подтверждено. Испытание предков по-прежнему не входит.",
            "claimed_label": "Отмечено наград",
            "points_label": "Получено очков комплектов",
            "spirit_label": "Получено духа кампании",
            "chapter_label": "Глава",
            "search_label": "Поиск",
            "search_ph": "Босс, зона, награда",
            "status_label": "Статус",
            "all": "Все", "missing": "Не получено", "claimed": "Получено",
            "profile_label": "Профиль персонажа",
            "export": "Экспорт прогресса",
            "reset": "Сбросить профиль",
            "saved": "Сохранено в этом браузере.",
            "no_storage": "Локальное хранилище недоступно; экспортируйте прогресс до закрытия.",
            "reset_confirm": "Сбросить прогресс этого персонажа?",
            "no_match": "Нет подходящих наград.",
            "guide_h": "Как получить постоянные награды",
            "guide_p": "Отмечайте награду только после использования предмета или завершения финального взаимодействия. Победа над боссом сама по себе может не дать награду. Для каждого персонажа используйте отдельное имя профиля.",
            "src1": "Чек-лист ExileDB 1.0.0", "src2": "Прохождение акта 5", "src3": "Прохождение акта 6",
            "faq": [
                ("Нужно ли убить босса, чтобы получить награду?",
                 "Не всегда. Часть наград даётся за использование предмета, выпавшего с босса, — черепа, эссенции, сердца, — или за взаимодействие: почтить память или нанести татуировку. Отмечайте строку только после этого финального шага."),
                ("Откуда сумма +22 очка комплектов оружия?",
                 "Восемь наград по +2 в актах 1–4 плюс Armando, Thrax и Oriana. The Beast не входит: ExileDB и PoE2Dex дают +2, а страница акта 6 на pathofexile.gg — нет. Испытание предков (акт 4) по-прежнему исключено: оно есть в одном прохождении и нет в остальных."),
                ("Чек-лист покрывает акты 5–6?",
                 "Да, для пяти наград, где чтение клиента 1.0.0 на ExileDB совпадает со страницами актов 5 и 6 на pathofexile.gg. The Beast и благословение Qimah не включены, пока источники расходятся."),
            ],
            "sources": [("ExileDB: чек-лист кампании PoE 2", EXILEDB_URL, "чтение клиента 1.0.0, сборка 1.0.0.2"),
                        ("pathofexile.gg: прохождение акта 5", POEGG_ACT5, "обновлено 11 декабря 2026, сверка с данными 1.0"),
                        ("pathofexile.gg: прохождение акта 6", POEGG_ACT6, "обновлено 11 декабря 2026; указана Oriana, не The Beast")],
            "js": {"profile_default": "По умолчанию"},
        },
    },
}


def _esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;").replace('"', "&quot;"))


def hero(lang, c):
    pills = "".join('<span class="wlh-pill">%s</span>' % p for p in c["pills"])
    reviewed = c.get("reviewed") or POE[lang]["reviewed"]
    return ('<section class="tool-hero">'
            '<p class="wlh-eyebrow">%s</p><h1>%s</h1>'
            '<p class="lede">%s</p><div class="wlh-pills">%s</div>'
            '<p class="field-help" style="margin-top:14px">%s</p></section>'
            % (POE[lang]["eyebrow"], c["h1"], c["lede"], pills, reviewed))


def sources_block(lang, c):
    items = "".join(
        '<li><a href="%s" target="_blank" rel="noopener noreferrer">%s</a> (%s)</li>'
        % (url, text, note) for text, url, note in c["sources"])
    return '<section class="panel"><div class="panel-title"><h2>%s</h2></div><ul>%s</ul></section>' % (POE[lang]["sources_h"], items)


def faq_block(lang, c):
    items = "".join(
        '<details><summary><h3>%s</h3><span class="plus">+</span></summary>'
        '<p>%s</p></details>' % (q, a) for q, a in c["faq"])
    return '<section class="faq"><h2>%s</h2>%s</section>' % (
        "Frequently asked questions" if lang == "en" else "Частые вопросы", items)


def related_block(lang, current):
    others = [k for k in ("countdown", "class", "resistance", "checklist") if k != current]
    cards = "".join(
        '<a class="rel" href="%s"><b>%s</b><span>%s</span></a>'
        % (CANON[k][lang], POE[lang][k]["card_title"], POE[lang][k]["lede"])
        for k in others)
    return ('<section class="related"><h2>%s</h2>'
            '<div class="related-grid">%s</div></section>'
            % (POE[lang]["explore_h"], cards))


def tool_page(lang, key, body, js):
    c = POE[lang][key]
    home = "Home" if lang == "en" else "Главная"
    home_path = "/" if lang == "en" else "/ru/"
    hub_path = "/path-of-exile-2/" if lang == "en" else "/ru/path-of-exile-2/"
    canon = CANON[key][lang]
    alt = {"en": CANON[key]["en"], "ru": CANON[key]["ru"]}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q,
                              "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
                             for q, a in c["faq"]]}
    jl = [breadcrumb_jsonld(lang, [(home, home_path), ("Path of Exile 2", hub_path),
                                   (c["card_title"], canon)]),
          {"@context": "https://schema.org", "@type": "WebApplication",
           "name": c["h1"], "url": BASE + canon, "inLanguage": lang,
           "description": c["desc"], "applicationCategory": "GameApplication",
           "operatingSystem": "Any modern browser",
           "offers": {"@type": "Offer", "price": "0"}},
          faq_ld]
    full = ('<main id="main" class="wrap poe-flow">%s%s%s%s%s</main>'
            % (crumbs_html(lang, [("Path of Exile 2", hub_path), (c["card_title"], None)]),
               body, sources_block(lang, c), faq_block(lang, c), related_block(lang, key)))
    return page(lang, c["title"], c["desc"], canon, alt, full, jsonld=jl,
                games=("path-of-exile-2",), tail="<script>%s</script>\n" % js)


def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", rel)


def countdown_body(lang):
    c = POE[lang]["countdown"]
    zones = ["America/Los_Angeles", "America/New_York", "Europe/London",
             "Europe/Berlin", "Europe/Moscow", "Asia/Shanghai", "Asia/Tokyo",
             "America/Sao_Paulo"]
    opts = "".join('<option value="%s">%s</option>' % (z, z) for z in zones)
    pending = ("1.0 is live · 11 Dec 2026, 11:00 AM PST" if lang == "en"
               else "1.0 уже вышла · 11 декабря 2026, 11:00 PST")
    return (
        hero(lang, c)
        + '<section class="panel"><p class="wlh-eyebrow">%s</p>' % pending
        + '<div class="countdown-big" id="cdDays">--</div>'
        + '<p id="cdStatus"></p></section>'
        + '<div class="stats three">'
        + '<div class="stat"><em>%s</em><strong>%s</strong></div>' % (c["date_label"], c["date_val"])
        + '<div class="stat"><em>%s</em><strong>%s</strong></div>' % (c["access_label"], c["access_val"])
        + '<div class="stat"><em>%s</em><strong>%s</strong></div></div>' % (c["hour_label"], c["hour_val"])
        + '<section class="panel"><div class="panel-title"><h2>%s</h2></div><p>%s</p>' % (c["window_h"], c["window_p"])
        + '<div class="field"><label for="cdZone">%s</label>'
          '<div class="select-wrap"><select id="cdZone">%s</select></div></div>' % (c["zone_label"], opts)
        + '<div class="poe-window" id="cdWindow" style="margin-top:14px"></div></section>'
        + ('<section class="panel" id="preloadCalc"><div class="panel-title"><h2>%s</h2></div><p>%s</p>'
           '<div class="field"><label for="plSpeed">%s: <strong id="plSpeedVal">100 Mbps</strong></label>'
           '<input id="plSpeed" type="range" min="25" max="1000" step="25" value="100" style="width:100%%;accent-color:#E11D48;margin-top:8px"></div>'
           '<div class="poe-window" id="plOut" style="margin-top:10px;line-height:1.55"></div></section>'
           % (
            ("Download size and time" if lang == "en" else "Размер загрузки и время"),
            ("Steam lists 155 GB available space for Windows and macOS, minimum and recommended (checked 12 Dec 2026). The 7 Dec FAQ said about 150 GB. The 5 Dec Mac post said 170 GB. This estimate uses 155 GB only." if lang == "en"
             else "Steam указывает 155 ГБ для Windows и macOS, минимум и рекомендуется (проверено 12 декабря 2026). FAQ от 7 декабря писал «около 150 ГБ». Пост о Mac от 5 декабря — 170 ГБ. Здесь в расчёте только 155 ГБ."),
            ("Download speed" if lang == "en" else "Скорость интернета"),
        ))
        + '<section class="panel"><div class="panel-title"><h2>%s</h2></div><p>%s</p>' % (c["what_h"], c["what_p"])
        + '<p><a href="%s" target="_blank" rel="noopener noreferrer">%s</a> · <a href="%s" target="_blank" rel="noopener noreferrer">%s</a></p></section>'
        % (PATCH_NOTES_URL, ("Official 1.0.0 Patch Notes" if lang == "en" else "Официальные патчноуты 1.0.0"), FAQ_URL, c["steam_link"])
    )


CD_JS = """
(function () {
  var STR = __STR__;
  var launch = new Date('2026-12-11T11:00:00-08:00'),
      realms = new Date('2026-12-10T23:00:00-08:00');
  var z = document.getElementById('cdZone');
  var tz = null;
  try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) {}
  if (tz) {
    var found = false;
    for (var i = 0; i < z.options.length; i++) if (z.options[i].value === tz) found = true;
    if (!found) z.insertBefore(new Option(tz, tz), z.firstChild);
    z.value = tz;
  }
  function plural(n, forms) {
    var m = Math.abs(n) % 100, d = m % 10;
    if (m > 10 && m < 20) return forms[2];
    if (d > 1 && d < 5) return forms[1];
    if (d === 1) return forms[0];
    return forms[2];
  }
  function update() {
    var n = Date.now();
    var daysEl = document.getElementById('cdDays');
    var statusEl = document.getElementById('cdStatus');
    if (n < launch) {
      var d = Math.max(0, Math.ceil((launch - n) / 86400000));
      daysEl.textContent = d + ' ' + plural(d, [STR.days_one, STR.days_few, STR.days_many]) + ' ' + STR.until_suffix;
      statusEl.textContent = STR.date_only;
    } else {
      daysEl.textContent = STR.released;
      statusEl.textContent = STR.check_official;
    }
    try {
      var f = new Intl.DateTimeFormat('en', {timeZone: z.value, dateStyle: 'medium', timeStyle: 'short'});
      var bj = new Intl.DateTimeFormat('en', {timeZone: 'Asia/Shanghai', dateStyle: 'medium', timeStyle: 'short'});
      document.getElementById('cdWindow').textContent =
        STR.launch_label + ': ' + f.format(launch) + ' \\u00b7 ' + STR.beijing_label + ' ' + bj.format(launch) +
        ' \\u2014 ' + STR.realms_label + ': ' + f.format(realms) + ' \\u00b7 ' + STR.beijing_label + ' ' + bj.format(realms);
    } catch (e) {}
  }
  z.addEventListener('change', update);
  update();
  setInterval(update, 60000);

  var plSpeed = document.getElementById('plSpeed');
  var plSpeedVal = document.getElementById('plSpeedVal');
  var plOut = document.getElementById('plOut');
  var isRu = location.pathname.indexOf('/ru/') === 0;
  function updatePreload() {
    if (!plSpeed || !plOut) return;
    var mbps = parseInt(plSpeed.value, 10) || 100;
    plSpeedVal.textContent = mbps + ' Mbps';
    var gb = 155;
    var mins = Math.round((gb * 8000) / (mbps * 60));
    var hrs = Math.floor(mins / 60), rem = mins % 60;
    var dur = hrs > 0 ? (hrs + (isRu ? ' ч ' : 'h ') + rem + (isRu ? ' мин' : 'm')) : (rem + (isRu ? ' мин' : 'm'));
    var status = isRu
      ? '<strong>1.0 уже вышла.</strong> Расчёт по 155 ГБ из магазина Steam (Windows и macOS).'
      : '<strong>1.0 is live.</strong> Estimate uses the Steam store figure of 155 GB (Windows and macOS).';
    var disk = isRu ? ('Размер: <strong>' + gb + ' ГБ</strong> · Время на ' + mbps + ' Мбит/с: <strong>~' + dur + '</strong>.') : ('Size: <strong>' + gb + ' GB</strong> · Time at ' + mbps + ' Mbps: <strong>~' + dur + '</strong>.');
    plOut.innerHTML = status + '<br>' + disk;
  }
  if (plSpeed) {
    plSpeed.addEventListener('input', updatePreload);
    updatePreload();
  }
})();
"""


def countdown_page(lang):
    c = POE[lang]["countdown"]
    js = CD_JS.replace("__STR__", json.dumps(c["js"], ensure_ascii=False))
    return tool_page(lang, "countdown", countdown_body(lang), js)


CLASS_OPTIONS = {
    "en": {
        "combat": ["Melee", "Ranged", "Spells", "Minions"],
        "weapon": ["Heavy weapons", "Combos", "Bows", "Crossbows", "Summons",
                   "Elements", "Spears", "Shapeshifting", "Swords & stances", "Daggers & traps"],
        "pace": ["Fast", "Deliberate", "Flexible"],
    },
    "ru": {
        "combat": ["Ближний бой", "Дальний бой", "Заклинания", "Приспешники"],
        "weapon": ["Тяжёлое оружие", "Комбо", "Луки", "Арбалеты", "Призыв",
                   "Стихии", "Копья", "Смена облика", "Мечи и стойки", "Кинжалы и ловушки"],
        "pace": ["Быстрый", "Размеренный", "Гибкий"],
    },
}


def _select_opts(options, any_label):
    out = '<option>%s</option>' % any_label
    out += "".join('<option>%s</option>' % o for o in options)
    return out


def class_body(lang):
    c = POE[lang]["class"]
    o = CLASS_OPTIONS[lang]
    pr_opts = "".join('<option value="%d">%s</option>' % (i, p)
                      for i, p in enumerate(c["priorities"]))
    return (
        hero(lang, c)
        + '<section class="panel"><div class="poe-grid4">'
        + '<div class="field"><label for="combat">%s</label><div class="select-wrap">'
          '<select id="combat">%s</select></div></div>' % (c["combat_label"], _select_opts(o["combat"], c["any"]))
        + '<div class="field"><label for="weapon">%s</label><div class="select-wrap">'
          '<select id="weapon">%s</select></div></div>' % (c["weapon_label"], _select_opts(o["weapon"], c["any"]))
        + '<div class="field"><label for="pace">%s</label><div class="select-wrap">'
          '<select id="pace">%s</select></div></div>' % (c["pace_label"], _select_opts(o["pace"], c["any"]))
        + '<div class="field"><label for="priority">%s</label><div class="select-wrap">'
          '<select id="priority">%s</select></div></div></div>' % (c["priority_label"], pr_opts)
        + '<p style="margin-top:16px"><button id="reset" type="button" class="btn btn-secondary">%s</button></p></section>'
        % c["reset"]
        + '<section><div class="sec-head"><h2>%s</h2></div><div id="results" class="poe-grid"></div></section>' % c["top_h"]
        + '<section><div class="sec-head"><h2>%s</h2></div><div id="all" class="poe-grid"></div></section>' % c["all_h"]
        + '<div class="note-box amber"><p>%s</p></div>' % c["note"]
        + '<section class="panel"><div class="panel-title"><h2 id="guide">%s</h2></div><p>%s</p>' % (c["guide_h"], c["guide_p"])
        + '<p><a href="%s" target="_blank" rel="noopener noreferrer">%s</a></p></section>'
        % (POE2DB_CLASS_URL, c["guide_link"])
    )


CLASS_JS = """
(function () {
  var STR = __STR__;
  var data = __DATA__;
  function el(id) { return document.getElementById(id); }
  function render() {
    var ranked = data.map(function (x) {
      var score = Number(x[4 + Number(el('priority').value)]), why = [];
      [['combat', 1, 5], ['weapon', 2, 6], ['pace', 3, 3]].forEach(function (t) {
        if (el(t[0]).value === x[t[1]]) { score += t[2]; why.push(x[t[1]]); }
      });
      return {x: x, score: score, why: why};
    }).sort(function (a, b) { return b.score - a.score; });
    function card(r, i) {
      var tag = i !== undefined ? STR.match + ' ' + (i + 1) : r.x[1];
      var html = '<div class="card"><span class="tag">' + tag + '</span><h3>' + r.x[0] + '</h3><p>' + r.x[7] + '</p><small>' + r.x[2] + ' \\u00b7 ' + r.x[3] + '</small>';
      if (r.why.length) html += '<p class="poe-good">' + STR.matches + ' ' + r.why.join(', ') + '</p>';
      if (i !== undefined) html += '<p>' + STR.score + ' ' + r.score + '</p>';
      return html + '</div>';
    }
    el('results').innerHTML = ranked.slice(0, 3).map(function (r, i) { return card(r, i); }).join('');
    el('all').innerHTML = data.map(function (x) { return card({x: x, why: []}); }).join('');
  }
  document.querySelectorAll('select').forEach(function (x) { x.addEventListener('change', render); });
  el('reset').addEventListener('click', function () {
    document.querySelectorAll('select').forEach(function (x) { x.selectedIndex = 0; });
    render();
  });
  render();
})();
"""


def class_page(lang):
    c = POE[lang]["class"]
    data = CLASSES_EN if lang == "en" else CLASSES_RU
    js = CLASS_JS.replace("__STR__", json.dumps(c["js"], ensure_ascii=False))
    js = js.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    return tool_page(lang, "class", class_body(lang), js)


def resistance_body(lang):
    c = POE[lang]["resistance"]
    pens = PENALTIES_EN if lang == "en" else PENALTIES_RU
    pen_opts = "".join('<option value="%s">%s</option>' % (-v, l) for v, l in pens)
    tgt_opts = ('<option value="same">%s</option>' % c["target_same"]
                + "".join('<option value="%s">\u2212%s%%</option>' % (-v, v) for v, _ in pens))
    elements = ([("Fire", 45), ("Cold", 62), ("Lightning", 80), ("Chaos", -15)] if lang == "en"
                else [("Огонь", 45), ("Холод", 62), ("Молния", 80), ("Хаос", -15)])
    rows = ""
    for name, val in elements:
        rows += ('<tr><th>%s</th>'
                 '<td><input aria-label="%s current" type="number" value="%s" data-k="current"></td>'
                 '<td><input aria-label="%s old gear" type="number" value="0" data-k="old"></td>'
                 '<td><input aria-label="%s new gear" type="number" value="0" data-k="new"></td>'
                 '<td><input aria-label="%s cap" type="number" min="0" max="90" value="75" data-k="cap"></td>'
                 '<td data-out></td></tr>'
                 % (name, name, val, name, name, name))
    return (
        hero(lang, c)
        + '<section class="panel"><div class="poe-grid4">'
        + '<div class="field"><label for="mode">%s</label><div class="select-wrap">'
          '<select id="mode"><option value="sheet">%s</option><option value="raw">%s</option></select></div></div>'
          % (c["mode_label"], c["mode_sheet"], c["mode_raw"])
        + '<div class="field"><label for="pen">%s</label><div class="select-wrap">'
          '<select id="pen">%s</select></div></div>' % (c["pen_label"], pen_opts)
        + '<div class="field"><label for="target">%s</label><div class="select-wrap">'
          '<select id="target">%s</select></div></div></div>' % (c["target_label"], tgt_opts)
        + (
            '<div id="campBanner" style="display:none;margin-top:14px;padding:12px 14px;border-radius:12px;background:#fef2f2;border:1px solid #fecdd3">'
            '<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px">'
            '<div><strong id="campTitle" style="color:#9f1239;font-size:14px"></strong>'
            '<p id="campSub" style="margin:3px 0 0;font-size:13px;color:#475569"></p></div>'
            '<label style="display:inline-flex;align-items:center;gap:7px;font-size:13px;font-weight:600;cursor:pointer">'
            '<input type="checkbox" id="applyCampRes"> <span>'
            + ("Учитывать бесплатные бонусы кампании" if lang == "ru" else "Include unclaimed campaign resists")
            + '</span></label></div></div>'
        )
        + '<p class="field-help" style="margin-top:14px">%s</p>' % c["hint"]
        + '<div class="table-scroll"><table class="poe-table"><thead><tr>'
        + '<th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th>'
          % (c["th_element"], c["th_input"], c["th_old"], c["th_new"], c["th_max"], c["th_result"])
        + '</tr></thead><tbody>%s</tbody></table></div>' % rows
        + '<p id="summary" style="margin-top:14px"></p>'
        + '<p><button id="reset" type="button" class="btn btn-secondary">%s</button></p></section>'
        % c["reset"]
        + ('<section class="panel" id="ingame-ui" style="margin-top:18px"><div class="panel-title"><h2>' + ('Панель сопротивлений и духа в игре' if lang == 'ru' else 'Where to Read Uncapped Resistances In-Game') + '</h2></div><figure style="margin:12px 0 0;background:var(--surface,#fff);border:1px solid var(--line,#e2e8f0);border-radius:12px;overflow:hidden;max-width:640px"><img src="/assets/poe2/character-resistances-ui.webp" alt="' + ('Окно персонажа Path of Exile 2: Дух 100 и сопротивления с числом без капа в скобках, например Cold 76% (98%)' if lang == 'ru' else 'Path of Exile 2 Character sheet showing Spirit 100 and capped vs uncapped Resistances such as Cold 76% (98%)') + '" width="640" height="575" loading="lazy" style="display:block;width:100%;height:auto"><figcaption style="padding:11px 14px;font-size:13px;line-height:1.55;color:var(--muted,#475569)"><strong style="display:block;color:var(--ink,#0f172a);margin-bottom:3px">' + ('Берите число в скобках (без капа), например Cold 76% (98%)' if lang == 'ru' else 'Always enter the number in parentheses (e.g. Cold 76% (98%) → enter 98)') + '</strong>'+ ('В окне персонажа Path of Exile 2 первое число ограничено капом (75% или 76%), а реальное значение без капа указано в скобках. Вводите именно его, чтобы не ошибиться при смене вещей.' if lang == 'ru' else 'In Path of Exile 2, the first percentage is capped while the number in parentheses is your true uncapped resistance. Enter the uncapped figure above so gear swaps calculate accurately.')+ '</figcaption></figure></section>')
        + '<section class="panel"><div class="panel-title"><h2 id="guide">%s</h2></div><p>%s</p>' % (c["guide_h"], c["guide_p"])
        + '<p><a href="%s" target="_blank" rel="noopener noreferrer">%s</a> \u00b7 '
          '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a> \u00b7 '
          '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a></p></section>'
        % (WIKI_RES_URL, c["guide_link1"], EXILEDB_DEF_URL,
           ("Area-level penalties" if lang == "en" else "Штраф по уровню зоны"),
           POE2REF_URL, c["guide_link2"])
    )


RES_JS = """
(function () {
  var STR = __STR__;
  var rows = Array.prototype.slice.call(document.querySelectorAll('tbody tr'));
  var pen = document.getElementById('pen');
  var target = document.getElementById('target');
  var mode = document.getElementById('mode');
  var summary = document.getElementById('summary');
  var camp = {fire: 0, cold: 0, lightning: 0, profile: ''};
  try {
    var qs = new URLSearchParams(location.search);
    if (qs.get('src') === 'checklist') {
      camp.fire = Math.max(0, Math.min(10, Number(qs.get('cf') || 0)));
      camp.cold = Math.max(0, Math.min(10, Number(qs.get('cc') || 0)));
      camp.lightning = Math.max(0, Math.min(10, Number(qs.get('cl') || 0)));
      camp.profile = qs.get('prof') || 'Default';
    } else {
      var savedCamp = JSON.parse(localStorage.getItem('bf_poe2_campaign_res_v1') || 'null');
      if (savedCamp) {
        camp.fire = Number(savedCamp.fire || 0);
        camp.cold = Number(savedCamp.cold || 0);
        camp.lightning = Number(savedCamp.lightning || 0);
        camp.profile = savedCamp.profile || 'Default';
      }
    }
  } catch (e) {}
  var campSum = camp.fire + camp.cold + camp.lightning;
  var campBanner = document.getElementById('campBanner');
  var applyCamp = document.getElementById('applyCampRes');
  if (campBanner && campSum > 0) {
    campBanner.style.display = 'block';
    document.getElementById('campTitle').textContent = STR.campTitle.replace('{p}', camp.profile).replace('{n}', String(campSum));
    var parts = [];
    if (camp.fire) parts.push(STR.elFire + ' +' + camp.fire + '% (Blackjaw)');
    if (camp.cold) parts.push(STR.elCold + ' +' + camp.cold + '% (Beira)');
    if (camp.lightning) parts.push(STR.elLight + ' +' + camp.lightning + '% (Garukhan)');
    document.getElementById('campSub').textContent = STR.campSub + parts.join(' \u00b7 ');
    if (applyCamp) applyCamp.addEventListener('change', calc);
  }
  function calc() {
    var current = +pen.value, targetP = target.value === 'same' ? current : +target.value, total = 0, campCover = 0;
    var bonusArr = [camp.fire, camp.cold, camp.lightning, 0];
    var useCamp = applyCamp && applyCamp.checked;
    rows.forEach(function (r, i) {
      var vals = Array.prototype.slice.call(r.querySelectorAll('input')).map(function (x) { return Number(x.value); });
      var base = vals[0], old = vals[1], nw = vals[2], cap = vals[3];
      cap = Math.min(90, Math.max(0, cap));
      var freeCamp = bonusArr[i] || 0;
      var raw = base - old + nw + (useCamp ? freeCamp : 0) - (i === 3 ? 0 : (mode.value === 'raw' ? targetP : targetP - current));
      var effective = Math.min(raw, cap);
      var gap = Math.max(0, cap - raw);
      var over = Math.max(0, raw - cap);
      total += gap;
      if (!useCamp && gap > 0 && freeCamp > 0) campCover += Math.min(gap, freeCamp);
      var campHint = (!useCamp && gap > 0 && freeCamp > 0)
        ? ('<br><small style="color:#0d9488;font-weight:600">' + STR.campFreeTag.replace('{c}', String(Math.min(gap, freeCamp).toFixed(0))).replace('{g}', String(Math.max(0, gap - freeCamp).toFixed(1))) + '</small>')
        : '';
      r.querySelector('[data-out]').innerHTML = '<strong class="' + (gap ? 'poe-bad' : 'poe-good') + '">' + effective.toFixed(1) + '%</strong><br><small>' + STR.uncapped + ' ' + raw.toFixed(1) + '% \\u00b7 ' + (gap ? STR.gap + ' ' + gap.toFixed(1) : STR.overcap + ' ' + over.toFixed(1)) + '%</small>' + campHint;
    });
    summary.textContent = STR.summary.replace('{n}', total.toFixed(1)) + (campCover > 0 ? (' ' + STR.campSumNote.replace('{c}', campCover.toFixed(0)).replace('{g}', Math.max(0, total - campCover).toFixed(1))) : '');
  }
  document.querySelectorAll('input,select').forEach(function (x) { x.addEventListener('input', calc); });
  document.getElementById('reset').addEventListener('click', function () {
    rows.forEach(function (r, i) {
      r.querySelectorAll('input').forEach(function (x, j) {
        x.value = [[45, 62, 80, -15][i], 0, 0, 75][j];
      });
    });
    mode.selectedIndex = 0; pen.selectedIndex = 0; target.selectedIndex = 0;
    calc();
  });
  calc();
})();
"""


def resistance_page(lang):
    c = POE[lang]["resistance"]
    js_str = dict(c["js"])
    js_str.update({
        "campTitle": ("Из вашего чек-листа ({p}): доступно +{n}% бесплатных сопротивлений кампании" if lang == "ru" else "From your Campaign Checklist ({p}): +{n}% free campaign resists unclaimed"),
        "campSub": ("Пропущенные боссы: " if lang == "ru" else "Unclaimed bosses: "),
        "elFire": "Огонь" if lang == "ru" else "Fire",
        "elCold": "Холод" if lang == "ru" else "Cold",
        "elLight": "Молния" if lang == "ru" else "Lightning",
        "campFreeTag": ("Кампания закроет +{c}% · вещами нужно ещё {g}%" if lang == "ru" else "Campaign covers +{c}% · Gear needs {g}%"),
        "campSumNote": ("(Из них {c} п.п. закрываются боссами кампании, вещами нужно {g} п.п.)" if lang == "ru" else "({c} pp recoverable free from campaign bosses; {g} pp needed from gear.)"),
    })
    js = RES_JS.replace("__STR__", json.dumps(js_str, ensure_ascii=False))
    return tool_page(lang, "resistance", resistance_body(lang), js)


def checklist_body(lang):
    c = POE[lang]["checklist"]
    return (
        hero(lang, c)
        + '<div class="note-box amber"><p>%s</p></div>' % c["note"]
        + '<div class="stats">'
        + '<div class="stat"><em>%s</em><strong id="count"></strong></div>' % c["claimed_label"]
        + '<div class="stat"><em>%s</em><strong id="points"></strong></div>' % c["points_label"]
        + '<div class="stat"><em>%s</em><strong id="spirit"></strong></div></div>' % c["spirit_label"]
        + '<div class="wlh-progress"><span id="progress" style="width:0%"></span></div>'
        + (
            '<style>.poe-audit{border-left:4px solid var(--accent,#e11d48);margin-top:16px}'
            '.poe-audit-head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;margin-bottom:12px}'
            '.poe-audit-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:10px;margin-bottom:14px}'
            '.poe-gap-card{background:var(--bg,#f8fafc);border:1px solid var(--line,#e2e8f0);border-radius:10px;padding:10px 12px}'
            '.poe-gap-card em{display:block;font-style:normal;font-size:12px;color:var(--muted,#475569)}'
            '.poe-gap-card strong{font-size:18px;color:var(--accent,#e11d48)}'
            '.poe-gap-card.ok strong{color:#0d9488}'
            '.poe-pills{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}'
            '.poe-pill{padding:6px 12px;border-radius:999px;border:1px solid var(--line,#cbd5e1);background:#fff;font-size:13px;font-weight:600;cursor:pointer;color:var(--ink,#0f172a)}'
            '.poe-pill.active{background:var(--accent,#e11d48);border-color:var(--accent,#e11d48);color:#fff}'
            '.poe-link-bar{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;padding-top:12px;border-top:1px solid var(--line,#e2e8f0)}</style>'
            '<section class="panel poe-audit" id="auditPanel">'
            '<div class="poe-audit-head"><div><h2 style="margin:0;font-size:18px">'
            + ("Диагностика пропущенных постоянных наград" if lang == "ru" else "Permanent Reward Audit")
            + '</h2><p class="field-help" style="margin:4px 0 0" id="auditSub"></p></div></div>'
            '<div class="poe-audit-grid">'
            '<div class="poe-gap-card" id="gapSpirit"><em>' + ("Недополученный дух" if lang == "ru" else "Missing Spirit") + '</em><strong id="gapSpiritVal">+0</strong></div>'
            '<div class="poe-gap-card" id="gapPts"><em>' + ("Очки комплектов" if lang == "ru" else "Missing Weapon-Set") + '</em><strong id="gapPtsVal">+0</strong></div>'
            '<div class="poe-gap-card" id="gapFire"><em>' + ("Огонь (Blackjaw)" if lang == "ru" else "Fire Res (Blackjaw)") + '</em><strong id="gapFireVal">+0%</strong></div>'
            '<div class="poe-gap-card" id="gapCold"><em>' + ("Холод (Beira)" if lang == "ru" else "Cold Res (Beira)") + '</em><strong id="gapColdVal">+0%</strong></div>'
            '<div class="poe-gap-card" id="gapLight"><em>' + ("Молния (Garukhan)" if lang == "ru" else "Lightning (Garukhan)") + '</em><strong id="gapLightVal">+0%</strong></div>'
            '</div>'
            '<div class="poe-pills" id="gapPills">'
            '<button type="button" class="poe-pill active" data-gap="all">' + ("Все награды" if lang == "ru" else "All rewards") + '</button>'
            '<button type="button" class="poe-pill" data-gap="res">' + ("Добить сопротивления" if lang == "ru" else "Recover missing Resistances") + '</button>'
            '<button type="button" class="poe-pill" data-gap="spirit">' + ("Добить дух (+Spirit)" if lang == "ru" else "Recover missing Spirit") + '</button>'
            '<button type="button" class="poe-pill" data-gap="pts">' + ("Добить очки оружия" if lang == "ru" else "Recover Weapon-Set Points") + '</button>'
            '</div>'
            '<div class="poe-link-bar"><span id="auditResNote" class="field-help" style="margin:0"></span>'
            '<a id="sendResBtn" class="btn btn-primary" href="' + ("/ru/path-of-exile-2/resistance-calculator/" if lang == "ru" else "/path-of-exile-2/resistance-calculator/") + '">'
            + ("Передать в калькулятор сопротивлений →" if lang == "ru" else "Send missing resists to Resistance Calculator →")
            + '</a></div></section>'
        )
        + '<section class="panel"><div class="poe-grid4">'
        + '<div class="field"><label for="act">%s</label><div class="select-wrap">'
          '<select id="act"><option>%s</option></select></div></div>' % (c["chapter_label"], c["all"])
        + '<div class="field"><label for="search">%s</label>'
          '<input id="search" type="text" placeholder="%s"></div>' % (c["search_label"], c["search_ph"])
        + '<div class="field"><label for="filter">%s</label><div class="select-wrap">'
          '<select id="filter"><option>%s</option><option>%s</option><option>%s</option></select></div></div>'
          % (c["status_label"], c["all"], c["missing"], c["claimed"])
        + '<div class="field"><label for="profile">%s</label>'
          '<input id="profile" type="text" value="Default" maxlength="40"></div></div>' % c["profile_label"]
        + '<p style="margin-top:16px">'
        + '<button class="btn btn-secondary" id="exportBtn" type="button">%s</button> ' % c["export"]
        + '<button class="btn btn-secondary" id="reset" type="button">%s</button></p>' % c["reset"]
        + '<small id="saveState"></small></section>'
        + '<section class="panel" id="list"></section>'
        + '<section class="panel"><div class="panel-title"><h2 id="guide">%s</h2></div><p>%s</p>' % (c["guide_h"], c["guide_p"])
        + '<p><a href="%s" target="_blank" rel="noopener noreferrer">%s</a> \u00b7 '
          '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a> \u00b7 '
          '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a></p></section>'
        % (EXILEDB_URL, c["src1"], POEGG_ACT5, c["src2"], POEGG_ACT6, c["src3"])
    )


CHECK_JS = """
(function () {
  var STR = __STR__;
  var data = __DATA__;
  var state = {};
  function el(id) { return document.getElementById(id); }
  try { state = JSON.parse(localStorage.getItem('bf-poe2-checklist-v1') || '{}') || {}; } catch (e) {}
  if (!state || typeof state !== 'object' || Array.isArray(state)) state = {};
  // v1 stored checks by row index in a 27-row list (0-19 Acts 1-4, then
  // Interludes). v2 keeps 0-19, drops removed interludes, and moves the
  // two relocated rewards: Molten One's Gift (22) -> Mysterious Vial (23),
  // Lythara (24) -> Gemcrust Skull (22).
  if (state._v !== 2) {
    Object.keys(state).forEach(function (k) {
      if (!Array.isArray(state[k])) return;
      var next = [];
      state[k].forEach(function (raw) {
        var i = +raw;
        if (i >= 0 && i <= 19) next.push(i);
        else if (i === 22) next.push(23);
        else if (i === 24) next.push(22);
      });
      state[k] = Array.from(new Set(next));
    });
    state._v = 2;
    try { localStorage.setItem('bf-poe2-checklist-v1', JSON.stringify(state)); } catch (e) {}
  }
  function key() { return 'character:' + el('profile').value.trim().toLowerCase(); }
  function done() { return state[key()] || []; }
  function save() {
    try {
      localStorage.setItem('bf-poe2-checklist-v1', JSON.stringify(state));
      el('saveState').textContent = STR.saved;
    } catch (e) {
      el('saveState').textContent = STR.no_storage;
    }
  }
  var totalPoints = data.reduce(function (s, x) { return s + x[4]; }, 0);
  var totalSpirit = data.reduce(function (s, x) { return s + x[5]; }, 0);
  var acts = [];
  var gapMode = 'all';
  data.forEach(function (x) { if (acts.indexOf(x[0]) === -1) acts.push(x[0]); });
  acts.forEach(function (a) { el('act').add(new Option(a, a)); });
  function setGapCard(id, valId, n, suffix) {
    var c = el(id), v = el(valId);
    if (!c || !v) return;
    v.textContent = n > 0 ? ('+' + n + (suffix || '')) : ('0' + (suffix || ''));
    c.classList.toggle('ok', n === 0);
  }
  function updateAudit(ids) {
    var claimedPts = ids.reduce(function (s, i) { return s + ((data[i] || [])[4] || 0); }, 0);
    var claimedSp = ids.reduce(function (s, i) { return s + ((data[i] || [])[5] || 0); }, 0);
    var missPts = Math.max(0, totalPoints - claimedPts);
    var missSp = Math.max(0, totalSpirit - claimedSp);
    var missCold = ids.indexOf(0) === -1 ? 10 : 0;
    var missLight = ids.indexOf(7) === -1 ? 10 : 0;
    var missFire = ids.indexOf(10) === -1 ? 10 : 0;
    setGapCard('gapSpirit', 'gapSpiritVal', missSp, '');
    setGapCard('gapPts', 'gapPtsVal', missPts, '');
    setGapCard('gapFire', 'gapFireVal', missFire, '%');
    setGapCard('gapCold', 'gapColdVal', missCold, '%');
    setGapCard('gapLight', 'gapLightVal', missLight, '%');
    var totalRes = missFire + missCold + missLight;
    var prof = el('profile').value.trim() || 'Default';
    var sub = el('auditSub');
    if (sub) {
      sub.textContent = STR.auditSub.replace('{p}', prof).replace('{m}', String(data.length - ids.length));
    }
    var note = el('auditResNote');
    if (note) {
      note.textContent = totalRes > 0 ? STR.auditResMiss.replace('{n}', String(totalRes)) : STR.auditResDone;
    }
    var btn = el('sendResBtn');
    if (btn) {
      btn.href = STR.resBase + '?cf=' + missFire + '&cc=' + missCold + '&cl=' + missLight + '&prof=' + encodeURIComponent(prof) + '&src=checklist';
      btn.textContent = totalRes > 0 ? STR.sendResMiss.replace('{n}', String(totalRes)) : STR.sendResDone;
    }
    try {
      localStorage.setItem('bf_poe2_campaign_res_v1', JSON.stringify({
        fire: missFire, cold: missCold, lightning: missLight, profile: prof, updated: new Date().toISOString().slice(0, 10)
      }));
    } catch (e) {}
  }
  document.querySelectorAll('#gapPills .poe-pill').forEach(function (btn) {
    btn.addEventListener('click', function () {
      gapMode = btn.getAttribute('data-gap') || 'all';
      document.querySelectorAll('#gapPills .poe-pill').forEach(function (b) { b.classList.toggle('active', b === btn); });
      if (gapMode !== 'all' && el('filter').options.length > 1) {
        el('filter').selectedIndex = 1;
      }
      render();
    });
  });
  function render() {
    var ids = done();
    el('count').textContent = ids.length + ' / ' + data.length;
    el('points').textContent = ids.reduce(function (s, i) { return s + ((data[i] || [])[4] || 0); }, 0) + ' / ' + totalPoints;
    el('spirit').textContent = ids.reduce(function (s, i) { return s + ((data[i] || [])[5] || 0); }, 0) + ' / ' + totalSpirit;
    el('progress').style.width = ids.length / data.length * 100 + '%';
    updateAudit(ids);
    var q = el('search').value.toLowerCase();
    var html = data.map(function (x, i) { return {x: x, i: i}; }).filter(function (o) {
      var gapOk = true;
      if (gapMode === 'res') gapOk = (o.i === 0 || o.i === 7 || o.i === 10 || o.i === 17);
      else if (gapMode === 'spirit') gapOk = (o.x[5] > 0);
      else if (gapMode === 'pts') gapOk = (o.x[4] > 0);
      return gapOk
        && (el('act').value === STR.all || o.x[0] === el('act').value)
        && o.x.join(' ').toLowerCase().indexOf(q) !== -1
        && (el('filter').value === STR.all || (el('filter').value === STR.claimed) === (ids.indexOf(o.i) !== -1));
    }).map(function (o) {
      var x = o.x, i = o.i, checked = ids.indexOf(i) !== -1;
      return '<div class="poe-reward' + (checked ? ' done' : '') + '"><input type="checkbox" id="r' + i + '" data-id="' + i + '"' + (checked ? ' checked' : '') + '><label for="r' + i + '"><strong>' + x[1] + '</strong> \\u2014 ' + x[3] + '<br><small>' + x[0] + ' \\u00b7 ' + x[2] + '</small></label></div>';
    }).join('') || '<p>' + STR.no_match + '</p>';
    el('list').innerHTML = html;
    el('list').querySelectorAll('input').forEach(function (x) {
      x.addEventListener('change', function () {
        var i = +x.getAttribute('data-id');
        var cur = done();
        state[key()] = x.checked ? Array.from(new Set(cur.concat([i]))) : cur.filter(function (v) { return v !== i; });
        save();
        render();
      });
    });
  }
  ['act', 'search', 'filter', 'profile'].forEach(function (id) { el(id).addEventListener('input', render); });
  el('reset').addEventListener('click', function () {
    if (confirm(STR.reset_confirm)) { state[key()] = []; save(); render(); }
  });
  el('exportBtn').addEventListener('click', function () {
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([JSON.stringify({version: '1.0', profile: el('profile').value, claimed: done().map(function (i) { return data[i]; })}, null, 2)], {type: 'application/json'}));
    a.download = 'poe2-progress.json';
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
  });
  render();
})();
"""


def checklist_page(lang):
    c = POE[lang]["checklist"]
    data = CHECKLIST_EN if lang == "en" else CHECKLIST_RU
    str_obj = dict(c["js"])
    str_obj.update({
        "all": c["all"], "claimed": c["claimed"],
        "saved": c["saved"], "no_storage": c["no_storage"],
        "reset_confirm": c["reset_confirm"],
        "no_match": c["no_match"],
        "resBase": "/ru/path-of-exile-2/resistance-calculator/" if lang == "ru" else "/path-of-exile-2/resistance-calculator/",
        "auditSub": ("Персонаж: {p} · осталось забрать {m} наград" if lang == "ru" else "Character: {p} · {m} unclaimed permanent rewards remaining"),
        "auditResMiss": ("+{n}% стихийных сопротивлений можно бесплатно добрать с пропущенных боссов кампании (без смены экипировки)." if lang == "ru" else "+{n}% combined elemental resistance is still free to recover from unclaimed campaign bosses before buying gear."),
        "auditResDone": ("Все 3 фиксированных бонуса стихийных сопротивлений кампании (+10% Огонь/Холод/Молния) уже получены." if lang == "ru" else "All 3 fixed campaign elemental resistance rewards (+10% Fire/Cold/Lightning) are claimed."),
        "sendResMiss": ("Передать +{n}% в калькулятор сопротивлений →" if lang == "ru" else "Send +{n}% free resists to Resistance Calculator →"),
        "sendResDone": ("Открыть калькулятор сопротивлений →" if lang == "ru" else "Open Resistance Calculator →"),
    })
    js = CHECK_JS.replace("__STR__", json.dumps(str_obj, ensure_ascii=False))
    js = js.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    return tool_page(lang, "checklist", checklist_body(lang), js)


def main():
    write("path-of-exile-2/launch-countdown/index.html", countdown_page("en"))
    write("ru/path-of-exile-2/launch-countdown/index.html", countdown_page("ru"))
    write("path-of-exile-2/class-selector/index.html", class_page("en"))
    write("ru/path-of-exile-2/class-selector/index.html", class_page("ru"))
    write("path-of-exile-2/resistance-calculator/index.html", resistance_page("en"))
    write("ru/path-of-exile-2/resistance-calculator/index.html", resistance_page("ru"))
    write("path-of-exile-2/campaign-checklist/index.html", checklist_page("en"))
    write("ru/path-of-exile-2/campaign-checklist/index.html", checklist_page("ru"))
    print("poe2 tools done")


if __name__ == "__main__":
    main()
