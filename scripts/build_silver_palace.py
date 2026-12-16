#!/usr/bin/env python3
"""Build Silver Palace Phase 1 Tools: Gacha & Pity Calculator + All 36 Safe Codes Finder (EN + RU).

Verified against Dec 12–16, 2026 launch notices, Showgamer RU gacha rules, Sportskeeda,
Trashexpert RU safe guides, and Silver Palace Meta (all 36 safes).
Official artwork sourced from Elementa Games (silverpalace.elementagames.com).

Run: cd <repo root> && python3 scripts/build_silver_palace.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import BASE, breadcrumb_jsonld, crumbs_html, page  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------------------
# Complete 36-Safe Database (Cross-verified EN + RU)
# Categories: morgue, crowns, dayfair, sewers, quest, notes
# ---------------------------------------------------------------------------
SAFES = [
    # Morgue Street (7)
    (1, "morgue", "Bridgehead Quarter", "Предмостие", "1235",
     "Warehouse in northern Bridgehead (upstairs). No riddle note — enter directly.",
     "Склад в северной части Предмостия (поднимитесь по лестнице). Без загадки — вводите напрямую."),
    (2, "morgue", "Bridgehead Quarter", "Предмостие", "1025",
     "Building next to the warehouse. Farewell letter + newspaper: departure date aboard the Westward (Oct 25 → 1025).",
     "Здание рядом со складом. В записке и газете указана дата отплытия «Westward» — 25 октября (1025)."),
    (3, "morgue", "Bridgehead Quarter", "Предмостие", "2468",
     "South Bridgehead (requires flying mount). Letter about a child counting carriages in pairs (+2 each wave: 2, 4, 6, 8).",
     "Юг Предмостия (нужен летающий маунт). Записка о вагонах по парам (+2 каждый раз: 2, 4, 6, 8)."),
    (4, "morgue", "Felix Quarter", "Квартал Феликса", "3842",
     "Challenger's Lockbox in Felix Quarter. No riddle note — enter directly.",
     "Ящик испытателя в Квартале Феликса. Без записки с подсказкой — вводите напрямую."),
    (5, "morgue", "Meadow Quarter", "Луговой квартал", "4869",
     "Garden area in Meadow Quarter. No riddle note — enter directly.",
     "В саду Лугового квартала. Без загадки — вводите напрямую."),
    (6, "morgue", "Meadow Quarter", "Луговой квартал", "2026",
     "Inside a house. Math note: sum then difference (104+98 = 202, 104−98 = 6 → 2026).",
     "Внутри дома. Математическая записка: сумма, затем разность (104+98 = 202, 104−98 = 6 → 2026)."),
    (7, "morgue", "Riverside Quarter", "Набережная", "0421",
     "Under a bridge southwest of the Riverside Cognito Pin. No riddle note.",
     "Под мостом к юго-западу от точки быстрого перемещения Набережной. Без загадки."),

    # Four Crowns Street (12)
    (8, "crowns", "Boutique Quarter", "Бутик", "3652",
     "West of Midsummer Night's Ballroom. Digits written vertically on the door beside the lockbox.",
     "К западу от бального зала Midsummer Night's Ballroom. Цифры написаны сверху вниз на двери рядом с сейфом."),
    (9, "crowns", "Boutique Quarter", "Бутик", "0004",
     "North of River Constabulary (enter through open window). Count the flower vases in the room (4 → 0004).",
     "К северу от River Constabulary (через открытое окно). Количество ваз с цветами в комнате (4 → 0004)."),
    (10, "crowns", "Finance Quarter", "Финансовый квартал", "0315",
     "Inside the building west of Jon's Pizza shop. No riddle note.",
     "В здании к западу от пиццерии Jon's Pizza. Без загадки."),
    (11, "crowns", "First Crown Quarter", "Первая корона", "2468",
     "South of the Network Shutdown puzzle (enter via open window). Digits 8, 6, 4, 2 on room paintings arranged in order → 2468.",
     "К югу от загадки «Отключение сети» (через открытое окно). Цифры на картинах в комнате по порядку → 2468."),
    (12, "crowns", "First Crown Quarter", "Первая корона", "0009",
     "Southwest of Victim's Decree. Count all display cases (3 in room + 4 in hall + 2 in study = 9 → 0009).",
     "К юго-западу от Указа жертвы. Посчитайте все витрины (3 в комнате + 4 в коридоре + 2 в кабинете = 9 → 0009)."),
    (13, "crowns", "Sentinel Quarter", "Квартал Стражей", "8432",
     "Warehouse in Sentinel Quarter. No riddle note — enter directly.",
     "Склад в Квартале Стражей. Без записки — вводите напрямую."),
    (14, "crowns", "Sentinel Quarter", "Квартал Стражей", "2193",
     "Bar area. Riddle note: 4 digits sum to 15; 1st = 2×2nd, 3rd = 3×4th (2+1+9+3 = 15 → 2193).",
     "Район бара. Загадка: сумма 4 цифр равна 15; 1-я вдвое больше 2-й, 3-я втрое больше 4-й (2193)."),
    (15, "crowns", "Toroid Spine Quarter", "Центральный тороид", "1004",
     "North Toroid Spine (flying mount or grapple to balcony). Clue on cabinet & phonograph table in adjacent room.",
     "Север Центрального тороида (маунт или крюк-кошка на балкон). Подсказка на шкафу и столе с фонографом."),
    (16, "crowns", "Toroid Spine Quarter", "Центральный тороид", "1476",
     "East Toroid Spine (via stairs). Silver Challenger note lists 4 objects in order: desk, chair, bookcase, flowerpot.",
     "Восток Центрального тороида (по лестнице). Порядок предметов мебели из записки: стол, стул, шкаф, горшок."),
    (17, "crowns", "Toroid Spine Quarter", "Центральный тороид", "5280",
     "South of Toroid Spine (take zipline to balcony). Mastermind logic note (last digit 0; 498/412/854/739 → 5280).",
     "К югу от Хребта тороида (по тросу на балкон). Логическая загадка с числами 498/412/854/739 и нулём в конце → 5280."),
    (18, "crowns", "Toroid Spine Quarter", "Центральный тороид", "1030",
     "West Toroid Spine (high floor, reach via mount). Poem points to the stopped wall clock showing 10:30.",
     "Запад Центрального тороида (верхний этаж на маунте). Стих указывает на остановившиеся часы над сейфом (10:30)."),
    (19, "crowns", "UMI Branch Quarter", "Филиал UMI", "1120",
     "House northeast of Gelato & Chill. Letter + newspaper about Mrs Wade's burglary on Nov 20 (1120).",
     "Дом к северо-востоку от Gelato & Chill. Газета с датой кражи у миссис Уэйд — 20 ноября (1120)."),

    # Dayfair Way (7)
    (20, "dayfair", "North Church Quarter", "Северный церковный квартал", "1748",
     "Cemetery near the Cathedral of Illumination. No riddle note.",
     "Кладбище рядом с Собором Озарения (Cathedral of Illumination). Без загадки."),
    (21, "dayfair", "North Church Quarter", "Северный церковный квартал", "2513",
     "Warehouse northeast of the Cathedral of Illumination. No riddle note.",
     "Склад к северо-востоку от Собора Озарения. Без загадки."),
    (22, "dayfair", "North Church Quarter", "Северный церковный квартал", "3748",
     "Storage near Experimentum Albi. Order log: 10−7 = 3 tool kits, 7 lights, 4 tins, 8 reactors → 3748.",
     "Кладовая рядом с Experimentum Albi. Расчёт по накладной: 3 набора, 7 фонарей, 4 банки, 8 реакторов → 3748."),
    (23, "dayfair", "North Church Quarter", "Северный церковный квартал", "4726",
     "Kitchen near Experimentum Albi. Stew recipe quantities in order: 4 onions, 7 potatoes, 2 carrots, 6 cabbages.",
     "Кухня рядом с Experimentum Albi. Количество ингредиентов в рецепте рагу: 4 лука, 7 картофелин, 2 моркови, 6 капуст."),
    (24, "dayfair", "South Church Quarter", "Южный церковный квартал", "0617",
     "Painting Gallery. Receipt lists 4 dates; delivery date of the paintings is June 17 (0617).",
     "Галерея картин. В квитанции указана дата доставки картин — 17 июня (0617)."),
    (25, "dayfair", "South Church Quarter", "Южный церковный квартал", "0319",
     "Barrel area in South Church Quarter. No riddle note.",
     "Зона с бочками в Южном церковном квартале. Без загадки."),
    (26, "dayfair", "South Church Quarter", "Южный церковный квартал", "0322",
     "Garden area. Two notes pair symbols on a digit grid (scales/chest=0, watch/keys=3, chest/watch=2, scales/watch=2).",
     "Сад Южного церковного квартала. Таблица пар символов из двух записок даёт 0-3-2-2."),

    # Sewers under Toroid Spine Quarter (4)
    (27, "sewers", "Toroid Spine Sewers (Floor 1)", "Канализация Центрального тороида (1 эт.)", "4268",
     "Eastern section of Central Toroid Sewers (clear enemy waves and open gate; clue behind safe).",
     "Восточная часть канализации Центрального тороида (после волн врагов и ворот; подсказка за сейфом)."),
    (28, "sewers", "Toroid Spine Sewers (Floor 1)", "Канализация Центрального тороида (1 эт.)", "1458",
     "Room opposite Safe #27 in Central Toroid Sewers. Circled numbers on wall (second is 2+2=4 → 1458).",
     "Комната напротив сейфа №27 в канализации. Обведённые числа на стене (второе — 2+2=4 → 1458)."),
    (29, "sewers", "Toroid Spine Sewers (Floor 1)", "Канализация Центрального тороида (1 эт.)", "5438",
     "Northeast sewers past the fast-travel point and two ziplines. Code written on the wall behind the safe.",
     "Северо-восток канализации после точки телепорта и двух тросов. Код написан на стене за сейфом."),
    (30, "sewers", "Toroid Spine Sewers (Floor 1)", "Канализация Центрального тороида (1 эт.)", "5418",
     "Just past the southern sewer entrance (defeat guards first; clue on nearby wall).",
     "Сразу за южным входом в канализацию (победите врагов; подсказка на стене рядом)."),

    # Quest Safes (4, unmarked on map)
    (31, "quest", "Bridgehead Quarter (Quest)", "Предмостие (задание)", "9527",
     "Joint Patrol / rescue event in Bridgehead (defeat enemy waves + boss; code inside cell behind civilian).",
     "Боевое событие в Предмостии (отбейте волны врагов и босса; код внутри камеры за спасённым)."),
    (32, "quest", "Finance Quarter (Quest)", "Финансовый квартал (задание)", "8471",
     "Special Response challenge west of Sunday Lounge in Finance Quarter (no map lockbox marker).",
     "Испытание Special Response к западу от Sunday Lounge в Финансовом квартале (без метки на карте)."),
    (33, "quest", "UMI Branch Quarter (Quest)", "Филиал UMI (задание)", "5263",
     "Quest safe encountered in UMI Branch Quarter (Four Crowns Street). Unmarked on map.",
     "Квестовый сейф в квартале Филиала UMI (улица Четырёх корон). Не отмечен на карте."),
    (34, "quest", "South Church Quarter (Quest)", "Южный церковный квартал (задание)", "9742",
     "Quest safe encountered in South Church Quarter (Dayfair Way). Unmarked on map.",
     "Квестовый сейф в Южном церковном квартале (Dayfair Way). Не отмечен на карте."),

    # Codes Written in Notes (2)
    (35, "notes", "City Note (Constabulary Diary)", "Городская записка (Дневник полиции)", "1209",
     "Constabulary officer's diary: monthly safe code changed from 0721 to the archives' founding date, written 3 times: 1209.",
     "Дневник офицера полиции: код месяца сменился с 0721 на дату основания архива, записано трижды — 1209."),
    (36, "notes", "City Note (UMI Safe Manual)", "Городская записка (Инструкция UMI)", "9999",
     "UMI safe manual warns owners to change the factory default combination (9-9-9-9) before use.",
     "Инструкция к сейфу UMI предупреждает сменить заводской код по умолчанию (9-9-9-9) перед использованием."),
]

COMMON_STYLE = """<style>
.sp-wrap{max-width:1020px;margin:0 auto;padding:22px 20px 68px}
.sp-hero{background:#fff;border:1px solid #E2E8F0;border-top:3px solid #E11D48;border-radius:16px;overflow:hidden;margin-bottom:20px;box-shadow:0 8px 24px rgba(15,23,42,.05)}
.sp-banner{position:relative;aspect-ratio:21/8;min-height:170px;max-height:270px;background:#0F172A;overflow:hidden}
.sp-banner img{width:100%;height:100%;object-fit:cover;display:block}
.sp-banner::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,23,42,.06) 0%,rgba(15,23,42,.62) 100%)}
.sp-banner-cap{position:absolute;right:14px;bottom:10px;z-index:2;font-size:11.5px;color:rgba(255,255,255,.86);background:rgba(15,23,42,.55);padding:3px 9px;border-radius:999px;backdrop-filter:blur(4px)}
.sp-hero-body{padding:22px 26px 24px}
.sp-meta{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:10px;font-family:var(--mono);font-size:12px;font-weight:700}
.sp-pill{background:#FFF1F2;color:#BE123C;padding:4px 10px;border-radius:999px;border:1px solid rgba(225,29,72,.22)}
.sp-pill.muted{background:#F3F6FA;color:#334155;border-color:#E2E8F0}
.sp-hero h1{margin:0 0 10px;font-size:clamp(1.75rem,3.1vw,2.35rem);line-height:1.15;color:#0F172A;letter-spacing:-.025em}
.sp-hero p.lede{margin:0;font-size:15.5px;line-height:1.65;color:#334155}
.sp-sec{background:#fff;border:1px solid #E2E8F0;border-radius:16px;padding:22px 26px;margin-bottom:20px;box-shadow:0 3px 12px rgba(15,23,42,.03)}
.sp-sec h2{margin:0 0 10px;font-size:20px;color:#0F172A;letter-spacing:-.015em}
.sp-sec p,.sp-sec li{font-size:15px;line-height:1.65;color:#334155}
.sp-sec a{color:#BE123C;font-weight:600}
.sp-tabs{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px}
.sp-tab{padding:8px 13px;border-radius:10px;border:1px solid #CBD5E1;background:#F8FAFC;color:#334155;font-size:13.5px;font-weight:700;cursor:pointer;transition:all .15s}
.sp-tab:hover{border-color:#E11D48;color:#BE123C}
.sp-tab.active{background:#E11D48;border-color:#E11D48;color:#fff}
.sp-calc-grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:start}
.sp-field{margin-bottom:14px}
.sp-field label{display:flex;justify-content:space-between;font-size:13.5px;font-weight:700;color:#1E293B;margin-bottom:6px}
.sp-field label span{font-weight:500;color:#64748B;font-size:12.5px}
.sp-input-row{display:flex;gap:10px;align-items:center}
.sp-input{width:100%;padding:10px 12px;font-size:17px;font-weight:700;font-family:var(--mono);border:1.5px solid #CBD5E1;border-radius:10px;color:#0F172A;background:#F8FAFC}
.sp-input:focus{outline:none;border-color:#E11D48;background:#fff}
.sp-input.sm{width:118px;flex-shrink:0}
.sp-range{flex:1;accent-color:#E11D48}
.sp-kpis{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:14px}
.sp-kpi{background:#F8FAFC;border:1px solid #E2E8F0;border-radius:12px;padding:13px 15px}
.sp-kpi.accent{background:#FFF1F2;border-color:rgba(225,29,72,.22)}
.sp-kpi.ok{background:#F0FDFA;border-color:rgba(13,148,136,.32)}
.sp-kpi span{display:block;font-size:12px;font-weight:600;color:#64748B;margin-bottom:3px}
.sp-kpi strong{display:block;font-family:var(--mono);font-size:21px;color:#0F172A;font-variant-numeric:tabular-nums}
.sp-kpi.accent strong{color:#BE123C}
.sp-kpi.ok strong{color:#0F766E}
.sp-kpi small{display:block;font-size:12px;color:#475569;margin-top:3px}
.sp-bar-wrap{height:11px;background:#E2E8F0;border-radius:999px;overflow:hidden;margin:8px 0 6px}
.sp-bar{height:100%;background:linear-gradient(90deg,#E11D48,#FB7185);border-radius:999px;transition:width .2s ease}
.sp-bar.ok{background:linear-gradient(90deg,#0D9488,#2DD4BF)}
.sp-bar-lbl{display:flex;justify-content:space-between;font-size:12.5px;color:#475569;font-family:var(--mono);margin-bottom:12px}
.sp-verdict{padding:12px 14px;border-radius:11px;font-size:14px;line-height:1.55;font-weight:600;background:#FFF1F2;border:1px solid rgba(225,29,72,.22);color:#9F1239}
.sp-verdict.ok{background:#F0FDFA;border-color:rgba(13,148,136,.35);color:#115E59}
.sp-warn{background:#FFFBEB;border:1px solid #FCD34D;border-left:4px solid #D97706;border-radius:12px;padding:13px 16px;margin:14px 0;font-size:14.5px;line-height:1.6;color:#78350F}
.sp-tbl-wrap{overflow-x:auto;margin:12px 0}
.sp-tbl{width:100%;border-collapse:collapse;font-size:14px}
.sp-tbl th,.sp-tbl td{padding:10px 12px;border-bottom:1px solid #E2E8F0;text-align:left;vertical-align:top}
.sp-tbl th{background:#F8FAFC;font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:#475569;font-weight:700}
.sp-controls{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-bottom:14px}
.sp-search{flex:1;min-width:220px;padding:10px 14px;font-size:14.5px;border:1.5px solid #CBD5E1;border-radius:10px;background:#F8FAFC;color:#0F172A}
.sp-search:focus{outline:none;border-color:#E11D48;background:#fff}
.sp-toggle{display:inline-flex;align-items:center;gap:7px;font-size:13.5px;font-weight:600;color:#334155;cursor:pointer;padding:8px 12px;border-radius:10px;border:1px solid #E2E8F0;background:#F8FAFC}
.sp-toggle input{width:16px;height:16px;accent-color:#0D9488}
.sp-safe-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.sp-safe{border:1px solid #E2E8F0;border-radius:12px;padding:14px 16px;background:#F8FAFC;display:flex;flex-direction:column;gap:8px;transition:border-color .15s}
.sp-safe.done{background:#F0FDFA;border-color:rgba(13,148,136,.35)}
.sp-safe-top{display:flex;align-items:center;justify-content:space-between;gap:10px}
.sp-safe-meta{display:flex;align-items:center;gap:8px;min-width:0}
.sp-safe-num{font-family:var(--mono);font-size:11.5px;font-weight:700;background:#E2E8F0;color:#334155;padding:2px 7px;border-radius:6px;flex-shrink:0}
.sp-safe-q{font-weight:700;font-size:14.5px;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sp-safe-code-wrap{display:flex;align-items:center;gap:7px;flex-shrink:0}
.sp-code{font-family:var(--mono);font-size:20px;font-weight:800;letter-spacing:.08em;color:#BE123C;background:#FFF1F2;border:1px solid rgba(225,29,72,.22);padding:3px 10px;border-radius:8px}
.sp-copy{padding:5px 10px;font-size:12px;font-weight:700;border-radius:8px;border:1px solid #CBD5E1;background:#fff;color:#334155;cursor:pointer}
.sp-copy:hover{border-color:#E11D48;color:#BE123C}
.sp-safe-clue{margin:0;font-size:13.5px;line-height:1.52;color:#475569}
.sp-safe-foot{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:auto;padding-top:6px;border-top:1px dashed #E2E8F0;font-size:12.5px;color:#64748B}
.sp-chk-lbl{display:inline-flex;align-items:center;gap:6px;cursor:pointer;font-weight:600;color:#334155}
.sp-chk-lbl input{width:16px;height:16px;accent-color:#0D9488}
.sp-links{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:12px}
.sp-link{display:block;padding:15px 17px;background:#FFF1F2;border:1px solid rgba(225,29,72,.22);border-radius:12px;text-decoration:none;color:#0F172A}
.sp-link:hover{border-color:#E11D48}
.sp-link strong{display:block;font-size:15.5px;color:#BE123C;margin-bottom:3px}
.sp-link span{font-size:13.5px;color:#334155}
.sp-faq details{border-top:1px solid #E2E8F0;padding:12px 0}
.sp-faq details:first-of-type{border-top:0}
.sp-faq summary{font-weight:700;font-size:15.5px;color:#0F172A;cursor:pointer}
.sp-faq p{margin:8px 0 0}
@media(max-width:780px){.sp-calc-grid,.sp-safe-grid,.sp-links{grid-template-columns:1fr}}
</style>"""


# ---------------------------------------------------------------------------
# TOOL 1: Pity Calculator (EN + RU)
# ---------------------------------------------------------------------------
PITY_COPY = {
    "en": {
        "title": "Silver Palace Gacha & Pity Calculator (100 / 80 Hard Pity) — BuffForge",
        "desc": "Calculate exact pulls and Reactor Crystals needed to hit hard pity in Silver Palace 1.0: Limited Repertoire (100), Limited Motive (80), Standard (80), and Debut Performance (50 pulls / 40 shots).",
        "crumb": "Gacha & Pity Calculator",
        "pill1": "LAUNCH 1.0 RULES · HARD PITY ONLY",
        "pill2": "Updated Dec 16, 2026",
        "cap": "Official launch artwork · Elementa Games",
        "h1": "Silver Palace Gacha &amp; Pity Calculator",
        "lede": "Check exactly how many pulls and <strong>Reactor Crystals</strong> (160 per pull) you still need to reach guaranteed hard pity across all five Silver Palace 1.0 banners. Calculates confirmed <strong>hard pity only</strong> — no invented soft-pity curve.",
        "sec_h": "Select Banner &amp; Enter Your Resources",
        "banners": [
            {"id": "lim_char", "name": "Limited Character (100)", "full": "Limited-Time Repertoire", "max": 100, "cost": 160, "shot": "Judgement Shots", "rate": "0.4% featured / 1.4% any 5★ · 100 hard pity"},
            {"id": "lim_mot", "name": "Limited Motive (80)", "full": "Limited-Time Monologue", "max": 80, "cost": 160, "shot": "Deduction Shots", "rate": "0.4% featured / 1.5% overall featured · 80 hard pity"},
            {"id": "std_char", "name": "Standard Character (80)", "full": "Standard Repertoire (Behind the Curtain)", "max": 80, "cost": 160, "shot": "Simulation Shots", "rate": "Standard 5★ character · 80 hard pity"},
            {"id": "std_mot", "name": "Standard Motive (80)", "full": "Standard Monologue (Hidden Pages)", "max": 80, "cost": 160, "shot": "Simulation Shots", "rate": "Standard 5★ Motive · 80 hard pity"},
            {"id": "debut", "name": "Debut Banner (50 / 40 shots)", "full": "Debut Performance (Curtain Rises)", "max": 50, "cost": 128, "shot": "Simulation Shots (20% off)", "rate": "Guaranteed standard 5★ in 50 pulls (40 Simulation Shots total)"},
        ],
        "pity_l": "Current Pity (pulls already made)",
        "crys_l": "Reactor Crystals owned",
        "shot_l": "Available Shots for this banner",
        "k_need": "Pulls to hard pity",
        "k_avail": "Pulls available now",
        "k_gap": "Remaining pull gap",
        "k_crys": "Reactor Crystals needed",
        "warn": "<strong>Beginner Banner &amp; Launch 1.0 Pitfall:</strong> On <strong>Debut Performance</strong>, pulling a 5★ early does not make extra pulls worth spending Reactor Crystals on — use only free <strong>Simulation Shots</strong>. On Limited banners, losing a 50/50 does <strong>not</strong> reset your 100-pull (character) or 80-pull (Motive) hard-pity counter; only pulling the featured 5★ resets it. No official soft-pity ramp is confirmed in launch notices, so budget for full hard pity.",
        "tbl_h": "Silver Palace 1.0 Banner Rules Reference",
        "th": ["Banner", "Currency", "Hard Pity", "Max Crystals (0→Pity)", "Notes"],
        "rows": [
            ("Limited-Time Repertoire", "Judgement Shots", "100 pulls", "16,000", "Featured 5★ character guaranteed by pull 100 (0.4% base / 1.4% any 5★)."),
            ("Limited-Time Monologue", "Deduction Shots", "80 pulls", "12,800", "Featured 5★ Motive guaranteed by pull 80 (0.8% any / 0.4% featured)."),
            ("Standard Repertoire", "Simulation Shots", "80 pulls", "12,800", "Random standard 5★ character (Behind the Curtain)."),
            ("Standard Monologue", "Simulation Shots", "80 pulls", "12,800", "Random standard 5★ Motive (Hidden Pages)."),
            ("Debut Performance", "Simulation Shots", "50 pulls (40 shots)", "6,400 eq.", "20% discount (8 shots per 10-pull). Spend free Simulation Shots only."),
        ],
        "more_h": "More Silver Palace Tools",
        "more_1_t": "All 36 Safe Codes Finder →",
        "more_1_p": "Search every Challenger's Lockbox, Sewer, Quest & Note safe code by district with local checklist.",
        "more_2_t": "Silver Palace Hub →",
        "more_2_p": "All BuffForge Silver Palace tools and verified launch notes in one place.",
        "faq_h": "Gacha &amp; Pity FAQ",
        "faq": [
            ("Does Silver Palace have soft pity?",
             "As of the Dec 14, 2026 global launch notices, Elementa confirms hard pity at 100 pulls (Limited Character) and 80 pulls (Limited Motive / Standard), with no published soft-pity ramp. This calculator strictly computes hard pity so you never under-budget."),
            ("Does losing 50/50 reset the 100-pull counter?",
             "No. Pulling a non-featured 5★ does not reset your hard-pity counter toward the featured unit — the counter only resets when you obtain the featured 5★ character or Motive."),
            ("How many Reactor Crystals equal one pull?",
             "One pull costs 160 Reactor Crystals (16,000 for 100 pulls; 12,800 for 80 pulls). On Debut Performance, 10 pulls cost 8 Simulation Shots (20% discount)."),
        ],
        "js": {
            "locale": "en-US",
            "of_max": "of {m} hard pity",
            "ready_v": "You have enough resources to reach hard pity ({s} surplus pulls remaining).",
            "short_v": "You are {g} pull(s) short of hard pity ({c} more Reactor Crystals needed).",
            "shots_from": "{s} shots + {c} from Crystals",
            "surplus": "+{n} surplus",
            "zero_gap": "Funded!",
        },
    },
    "ru": {
        "title": "Калькулятор гаранта и круток Silver Palace (100 / 80 гарант) — BuffForge",
        "desc": "Точный расчёт круток и Кристаллов реактора до жёсткого гаранта в Silver Palace 1.0: Временный репертуар (100), Временный монолог (80), Стандарт (80) и баннер новичка (50 / 40 выстрелов).",
        "crumb": "Калькулятор гаранта и круток",
        "pill1": "ПРАВИЛА РЕЛИЗА 1.0 · ТОЛЬКО ЖЁСТКИЙ ГАРАНТ",
        "pill2": "Обновлено 16 дек 2026",
        "cap": "Официальный арт релиза · Elementa Games",
        "h1": "Калькулятор гаранта и круток Silver Palace",
        "lede": "Узнайте, сколько круток и <strong>Кристаллов реактора</strong> (160 за 1 крутку) не хватает до 100% жёсткого гаранта во всех пяти баннерах Silver Palace 1.0. Калькулятор считает только подтверждённый <strong>жёсткий гарант</strong> без выдуманного софт-пити.",
        "sec_h": "Выберите баннер и введите ресурсы",
        "banners": [
            {"id": "lim_char", "name": "Временный репертуар (100)", "full": "Временный репертуар (Лимитный персонаж)", "max": 100, "cost": 160, "shot": "Выстрелы суждения", "rate": "0,4% лимит / 1,4% любой 5★ · гарант 100"},
            {"id": "lim_mot", "name": "Временный монолог (80)", "full": "Временный монолог (Лимитный мотив)", "max": 80, "cost": 160, "shot": "Выстрелы дедукции", "rate": "0,8% любой 5★ / 0,4% лимит (1,5% итог) · гарант 80"},
            {"id": "std_char", "name": "Стандарт: персонажи (80)", "full": "Стандартный репертуар «За кулисами»", "max": 80, "cost": 160, "shot": "Выстрелы симуляции", "rate": "Стандартный 5★ персонаж · гарант 80"},
            {"id": "std_mot", "name": "Стандарт: мотивы (80)", "full": "Стандартный монолог «Скрытые страницы»", "max": 80, "cost": 160, "shot": "Выстрелы симуляции", "rate": "Стандартный 5★ мотив · гарант 80"},
            {"id": "debut", "name": "Баннер новичка (50 / 40 выстр.)", "full": "Баннер новичка «Поднимается занавес»", "max": 50, "cost": 128, "shot": "Выстрелы симуляции (скидка 20%)", "rate": "Стандартный 5★ за 50 круток (нужно 40 Выстрелов симуляции)"},
        ],
        "pity_l": "Текущий счётчик (уже откручено)",
        "crys_l": "Кристаллов реактора в наличии",
        "shot_l": "Доступные билеты (Выстрелы) для баннера",
        "k_need": "До жёсткого гаранта",
        "k_avail": "Доступно круток сейчас",
        "k_gap": "Осталось добрать",
        "k_crys": "Нужно Кристаллов реактора",
        "warn": "<strong>Совет по релизу 1.0 и баннеру новичка:</strong> на баннер новичка тратьте только бесплатные <strong>Выстрелы симуляции</strong> — не переводите туда Кристаллы реактора. В лимитных баннерах проигрыш 50/50 <strong>не сбрасывает</strong> прогресс до 100 круток (персонаж) или 80 круток (мотив) — счётчик обнуляется только после выпадения эксклюзивного 5★. Официальный софт-гарант на релизе не подтверждён, поэтому закладывайте полный гарант.",
        "tbl_h": "Таблица всех 5 баннеров Silver Palace 1.0",
        "th": ["Баннер", "Валюта", "Жёсткий гарант", "Макс. кристаллов (0→Гарант)", "Особенности"],
        "rows": [
            ("Временный репертуар", "Выстрелы суждения", "100 круток", "16 000", "Эксклюзивный 5★ персонаж гарантирован до 100 крутки (0,4% база / 1,4% итог)."),
            ("Временный монолог", "Выстрелы дедукции", "80 круток", "12 800", "Эксклюзивный 5★ мотив до 80 крутки (0,8% любой / 0,4% лимит)."),
            ("Стандарт «За кулисами»", "Выстрелы симуляции", "80 круток", "12 800", "Случайный стандартный 5★ персонаж."),
            ("Стандарт «Скрытые страницы»", "Выстрелы симуляции", "80 круток", "12 800", "Случайный стандартный 5★ мотив."),
            ("Новичок «Поднимается занавес»", "Выстрелы симуляции", "50 круток (40 выстр.)", "экв. 6 400", "Скидка 20% (8 выстрелов за 10 круток). Крутите только бесплатными билетами."),
        ],
        "more_h": "Другие инструменты Silver Palace",
        "more_1_t": "Все 36 кодов сейфов (поиск по районам) →",
        "more_1_p": "Быстрый поиск кодов всех Ящиков испытателя, канализации, квестов и записок с отметками.",
        "more_2_t": "Раздел Silver Palace →",
        "more_2_p": "Все инструменты BuffForge для Silver Palace на одной странице.",
        "faq_h": "Частые вопросы о гаче и гаранте",
        "faq": [
            ("Есть ли в Silver Palace софт-пити (мягкий гарант)?",
             "В официальных правилах релиза от 14 декабря 2026 года подтверждены только жёсткие гаранты: 100 круток на лимитного персонажа и 80 на мотив/стандарт. Повышение шанса перед гарантом не заявлено, поэтому калькулятор считает строго жёсткий порог."),
            ("Сбрасывается ли счётчик 100 круток при проигрыше 50/50?",
             "Нет. Выпадение неэксклюзивного 5★ не обнуляет счётчик до эксклюзивного героя или мотива — сброс происходит только при получении целевого лимитного 5★."),
            ("Сколько Кристаллов реактора стоит одна крутка?",
             "Одна крутка стоит 160 Кристаллов реактора (16 000 на 100 круток; 12 800 на 80 круток). В баннере новичка 10 круток стоят 8 Выстрелов симуляции."),
        ],
        "js": {
            "locale": "ru-RU",
            "of_max": "из {m} до гаранта",
            "ready_v": "Ресурсов хватает до жёсткого гаранта (останется запас: {s} крут.).",
            "short_v": "До жёсткого гаранта не хватает {g} крут. (нужно ещё {c} Кристаллов реактора).",
            "shots_from": "{s} билетов + {c} из кристаллов",
            "surplus": "запас +{n}",
            "zero_gap": "Хватает!",
        },
    },
}


def build_pity(lang):
    c = PITY_COPY[lang]
    home = "Home" if lang == "en" else "Главная"
    home_p = "/" if lang == "en" else "/ru/"
    hub_p = "/silver-palace/" if lang == "en" else "/ru/silver-palace/"
    safe_p = "/silver-palace/safe-codes/" if lang == "en" else "/ru/silver-palace/safe-codes/"
    canon = "/silver-palace/pity-calculator/" if lang == "en" else "/ru/silver-palace/pity-calculator/"
    alt = {"en": "/silver-palace/pity-calculator/", "ru": "/ru/silver-palace/pity-calculator/"}

    tabs_html = "".join(
        f'<button type="button" class="sp-tab{" active" if i == 0 else ""}" data-b="{b["id"]}">{b["name"]}</button>'
        for i, b in enumerate(c["banners"])
    )
    th_html = "".join(f"<th>{h}</th>" for h in c["th"])
    rows_html = "".join(
        "<tr>" + "".join(f"<td>{'<strong>' + v + '</strong>' if idx == 0 else v}</td>" for idx, v in enumerate(r)) + "</tr>"
        for r in c["rows"]
    )
    faq_html = "".join(
        f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(c["faq"])
    )

    body = f"""{COMMON_STYLE}<main id="main" class="sp-wrap">
{crumbs_html(lang, [("Silver Palace", hub_p), (c["crumb"], None)])}
<section class="sp-hero">
  <div class="sp-banner">
    <img src="/assets/silver-palace/repertoire-banner.webp" alt="Silver Palace 1.0 playable cast and banners official launch artwork" width="1200" height="457">
    <span class="sp-banner-cap">{c["cap"]}</span>
  </div>
  <div class="sp-hero-body">
    <div class="sp-meta"><span class="sp-pill">{c["pill1"]}</span><span class="sp-pill muted">{c["pill2"]}</span></div>
    <h1>{c["h1"]}</h1>
    <p class="lede">{c["lede"]}</p>
  </div>
</section>

<section class="sp-sec">
  <h2>{c["sec_h"]}</h2>
  <div class="sp-tabs" id="sp-btabs">{tabs_html}</div>
  <p id="sp-bnote" style="margin:-6px 0 16px;font-size:13.5px;color:#64748B;font-weight:600"></p>
  <div class="sp-calc-grid">
    <div>
      <div class="sp-field">
        <label for="sp-pity">{c["pity_l"]} <span id="sp-pity-max">0–100</span></label>
        <div class="sp-input-row">
          <input id="sp-pity" class="sp-input sm" type="number" min="0" max="100" value="0">
          <input id="sp-pity-r" class="sp-range" type="range" min="0" max="100" value="0">
        </div>
      </div>
      <div class="sp-field">
        <label for="sp-crys">{c["crys_l"]} <span>160 = 1</span></label>
        <input id="sp-crys" class="sp-input" type="number" min="0" step="160" value="3200">
      </div>
      <div class="sp-field">
        <label for="sp-shots">{c["shot_l"]} <span id="sp-shot-name">—</span></label>
        <input id="sp-shots" class="sp-input" type="number" min="0" value="20">
      </div>
    </div>
    <div>
      <div class="sp-bar-wrap"><div id="sp-pbar" class="sp-bar" style="width:40%"></div></div>
      <div class="sp-bar-lbl"><span id="sp-plbl">40 / 100</span><span id="sp-ppct">40%</span></div>
      <div class="sp-kpis">
        <div class="sp-kpi"><span>{c["k_need"]}</span><strong id="sp-need">100</strong><small id="sp-need-sub">—</small></div>
        <div class="sp-kpi"><span>{c["k_avail"]}</span><strong id="sp-avail">40</strong><small id="sp-avail-sub">—</small></div>
        <div class="sp-kpi accent" id="sp-gap-box"><span>{c["k_gap"]}</span><strong id="sp-gap">60</strong><small id="sp-gap-sub">—</small></div>
        <div class="sp-kpi accent" id="sp-crys-box"><span>{c["k_crys"]}</span><strong id="sp-crys-need">9,600</strong><small>160 / pull</small></div>
      </div>
      <div id="sp-verdict" class="sp-verdict">—</div>
    </div>
  </div>
  <div class="sp-warn">{c["warn"]}</div>
</section>

<section class="sp-sec">
  <h2>{c["tbl_h"]}</h2>
  <div class="sp-tbl-wrap"><table class="sp-tbl"><thead><tr>{th_html}</tr></thead><tbody>{rows_html}</tbody></table></div>
  <h3 style="margin:18px 0 6px;font-size:17px">{c["more_h"]}</h3>
  <div class="sp-links">
    <a class="sp-link" href="{safe_p}"><strong>{c["more_1_t"]}</strong><span>{c["more_1_p"]}</span></a>
    <a class="sp-link" href="{hub_p}"><strong>{c["more_2_t"]}</strong><span>{c["more_2_p"]}</span></a>
  </div>
</section>

<section class="sp-sec sp-faq">
  <h2>{c["faq_h"]}</h2>
  {faq_html}
</section>
</main>"""

    banners_json = json.dumps(c["banners"], ensure_ascii=False)
    js_json = json.dumps(c["js"], ensure_ascii=False)
    tail = f"""<script>
(function(){{
  var B={banners_json};
  var T={js_json};
  var KEY='bf_sp_pity_v1_{lang}';
  var curId='lim_char';
  var pityEl=document.getElementById('sp-pity');
  var pityR=document.getElementById('sp-pity-r');
  var crysEl=document.getElementById('sp-crys');
  var shotsEl=document.getElementById('sp-shots');

  try{{
    var s=JSON.parse(localStorage.getItem(KEY)||'null');
    if(s){{
      if(s.b && B.some(function(x){{return x.id===s.b;}})) curId=s.b;
      if(typeof s.p==='number') pityEl.value=s.p;
      if(typeof s.c==='number') crysEl.value=s.c;
      if(typeof s.sh==='number') shotsEl.value=s.sh;
    }}
  }}catch(e){{}}

  function getBanner(){{
    for(var i=0;i<B.length;i++) if(B[i].id===curId) return B[i];
    return B[0];
  }}

  function render(){{
    var b=getBanner();
    document.querySelectorAll('#sp-btabs .sp-tab').forEach(function(btn){{
      btn.classList.toggle('active',btn.getAttribute('data-b')===b.id);
    }});
    document.getElementById('sp-bnote').textContent=b.full+' — '+b.rate;
    document.getElementById('sp-pity-max').textContent='0–'+b.max;
    document.getElementById('sp-shot-name').textContent=b.shot;
    pityEl.max=b.max; pityR.max=b.max;

    var p=Math.max(0,Math.min(b.max,parseInt(pityEl.value,10)||0));
    var cr=Math.max(0,parseInt(crysEl.value,10)||0);
    var sh=Math.max(0,parseInt(shotsEl.value,10)||0);
    pityR.value=p;

    var need=Math.max(0,b.max-p);
    var fromCrys=Math.floor(cr/b.cost);
    var availPulls=(b.id==='debut')?Math.floor(sh*1.25)+fromCrys:(sh+fromCrys);
    var gap=Math.max(0,need-availPulls);
    var surplus=Math.max(0,availPulls-need);
    var crysNeed=gap*b.cost;
    var pct=Math.min(100,Math.round(((p+availPulls)/b.max)*100));
    var ok=gap===0;

    document.getElementById('sp-pbar').style.width=pct+'%';
    document.getElementById('sp-pbar').classList.toggle('ok',ok);
    document.getElementById('sp-plbl').textContent=(p+availPulls)+' / '+b.max;
    document.getElementById('sp-ppct').textContent=pct+'%';
    document.getElementById('sp-need').textContent=need.toLocaleString(T.locale);
    document.getElementById('sp-need-sub').textContent=T.of_max.replace('{{m}}',b.max);
    document.getElementById('sp-avail').textContent=availPulls.toLocaleString(T.locale);
    document.getElementById('sp-avail-sub').textContent=T.shots_from.replace('{{s}}',sh).replace('{{c}}',fromCrys);
    document.getElementById('sp-gap').textContent=ok?T.zero_gap:gap.toLocaleString(T.locale);
    document.getElementById('sp-gap-sub').textContent=ok?T.surplus.replace('{{n}}',surplus):'—';
    document.getElementById('sp-crys-need').textContent=crysNeed.toLocaleString(T.locale);
    document.getElementById('sp-gap-box').className='sp-kpi '+(ok?'ok':'accent');
    document.getElementById('sp-crys-box').className='sp-kpi '+(ok?'ok':'accent');

    var v=document.getElementById('sp-verdict');
    v.className='sp-verdict'+(ok?' ok':'');
    v.textContent=ok
      ? T.ready_v.replace('{{s}}',surplus.toLocaleString(T.locale))
      : T.short_v.replace('{{g}}',gap.toLocaleString(T.locale)).replace('{{c}}',crysNeed.toLocaleString(T.locale));

    try{{localStorage.setItem(KEY,JSON.stringify({{b:b.id,p:p,c:cr,sh:sh}}));}}catch(e){{}}
  }}

  document.querySelectorAll('#sp-btabs .sp-tab').forEach(function(btn){{
    btn.addEventListener('click',function(){{curId=btn.getAttribute('data-b');render();}});
  }});
  pityEl.addEventListener('input',render);
  pityR.addEventListener('input',function(){{pityEl.value=pityR.value;render();}});
  crysEl.addEventListener('input',render);
  shotsEl.addEventListener('input',render);
  render();
}})();
</script>"""

    jl = [
        breadcrumb_jsonld(lang, [(home, home_p), ("Silver Palace", hub_p), (c["crumb"], canon)]),
        {
            "@context": "https://schema.org", "@type": "WebApplication",
            "name": c["title"], "description": c["desc"],
            "url": BASE + canon, "inLanguage": lang,
            "applicationCategory": "GameApplication", "operatingSystem": "Any modern browser",
            "datePublished": "2026-12-16", "dateModified": "2026-12-16",
            "offers": {"@type": "Offer", "price": "0"},
        },
    ]
    out_rel = "silver-palace/pity-calculator/index.html" if lang == "en" else "ru/silver-palace/pity-calculator/index.html"
    out_path = os.path.join(ROOT, out_rel)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(page(lang, c["title"], c["desc"], canon, alt, body, jsonld=jl, games=("silver-palace",), tail=tail))
    print("wrote", out_rel)


# ---------------------------------------------------------------------------
# TOOL 2: Safe Codes Finder (All 36 Codes, EN + RU)
# ---------------------------------------------------------------------------
SAFE_COPY = {
    "en": {
        "title": "Silver Palace Safe Codes Finder: All 36 Lockbox & Sewer Codes — BuffForge",
        "desc": "Search all 36 Silver Palace safe codes by district (Morgue Street, Four Crowns Street, Dayfair Way, Sewers, Quest & Note safes) with 1-click copy, riddle clues, and local progress tracking.",
        "crumb": "Safe Codes Finder (All 36)",
        "pill1": "ALL 36 SAFE CODES · VERIFIED 1.0",
        "pill2": "Updated Dec 16, 2026",
        "cap": "Official Silvernia & Detective artwork · Elementa Games",
        "h1": "Silver Palace Safe Codes Finder (All 36 Safes)",
        "lede": "Filter every <strong>Challenger's Lockbox</strong>, <strong>Sewer safe</strong>, <strong>Quest safe</strong>, and <strong>City Note code</strong> across Silvernia. Copy any 4-digit combination in one click and check off safes you've already opened (saved locally in your browser).",
        "cats": [
            ("all", "All (36)"),
            ("morgue", "Morgue Street (7)"),
            ("crowns", "Four Crowns Street (12)"),
            ("dayfair", "Dayfair Way (7)"),
            ("sewers", "Sewers (4)"),
            ("quest", "Quest Safes (4)"),
            ("notes", "Note Codes (2)"),
        ],
        "cat_names": {
            "morgue": "Morgue Street",
            "crowns": "Four Crowns Street",
            "dayfair": "Dayfair Way",
            "sewers": "Toroid Spine Sewers",
            "quest": "Quest Safe (Unmarked)",
            "notes": "City Note Code",
        },
        "search_ph": "Search by district, code (e.g. 0004), or clue (vase, clock, stew)...",
        "hide_done": "Hide opened",
        "prog_l": "Exploration progress",
        "copy": "Copy",
        "copied": "Copied!",
        "opened": "Opened",
        "empty": "No safes match your filter. Clear the search or uncheck 'Hide opened'.",
        "rules_h": "How Silver Palace Safe Puzzles Work",
        "rules_ul": (
            "<li><strong>Leading zeros matter:</strong> When a room clue counts fewer than 10 objects (such as 4 flower vases in Boutique or 9 display cases in First Crown), pad with leading zeros → <code>0004</code> and <code>0009</code>.</li>"
            "<li><strong>Date clues use MMDD format:</strong> Newspaper or receipt dates convert to month-then-day (October 25 → <code>1025</code>, November 20 → <code>1120</code>, June 17 → <code>0617</code>).</li>"
            "<li><strong>One code opens two safes:</strong> <code>2468</code> works in both <strong>Bridgehead Quarter</strong> and <strong>First Crown Quarter</strong>.</li>"
            "<li><strong>Safe Codes ≠ Redeem Codes:</strong> These 4-digit numbers open physical safes in Silvernia. Gift/promo codes (like <code>SILVERPALACE1214</code>) are redeemed in account settings instead.</li>"
        ),
        "more_h": "More Silver Palace Tools",
        "more_1_t": "Gacha & Pity Calculator →",
        "more_1_p": "Calculate exact Reactor Crystals and pulls needed for 100-pull Character & 80-pull Motive hard pity.",
        "more_2_t": "Silver Palace Hub →",
        "more_2_p": "All BuffForge Silver Palace tools and launch notes in one place.",
        "faq_h": "Safe Codes FAQ",
        "faq": [
            ("How many safes are in Silver Palace 1.0?",
             "There are 36 verified safe codes in Silver Palace 1.0: 26 Challenger's Lockboxes across city streets (Morgue Street, Four Crowns Street, Dayfair Way), 4 in the Toroid Spine Sewers (Floor 1), 4 unmarked Quest safes, and 2 codes written in city notes."),
            ("What is the flower vase safe code in Boutique?",
             "0004 — count the four flower vases in the room north of River Constabulary and enter leading zeros."),
            ("Why can't I reach the third safe in Bridgehead (2468)?",
             "South Bridgehead's 2468 safe requires your flying mount (Silverium Pegasus), so progress the main story until you unlock aerial traversal."),
        ],
    },
    "ru": {
        "title": "Все 36 кодов сейфов Silver Palace: поиск по районам и подсказки — BuffForge",
        "desc": "Полная база всех 36 кодов сейфов (Ящиков испытателя) Silver Palace с фильтром по районам, канализации и квестам, копированием пароля в 1 клик и трекером открытых сейфов.",
        "crumb": "Коды сейфов (все 36)",
        "pill1": "ВСЕ 36 КОДОВ СЕЙФОВ · РЕЛИЗ 1.0",
        "pill2": "Обновлено 16 дек 2026",
        "cap": "Официальный арт Сильвернии · Elementa Games",
        "h1": "Все 36 кодов сейфов в Silver Palace: поиск по районам",
        "lede": "Быстрый поиск паролей от всех <strong>Ящиков испытателя</strong>, <strong>сейфов в канализации</strong>, <strong>квестовых сейфов</strong> и <strong>городских записок</strong> в Сильвернии. Копируйте код в один клик и отмечайте открытые сейфы — прогресс сохраняется в браузере.",
        "cats": [
            ("all", "Все (36)"),
            ("morgue", "Улица Морга (7)"),
            ("crowns", "Четыре короны (12)"),
            ("dayfair", "Dayfair Way (7)"),
            ("sewers", "Канализация (4)"),
            ("quest", "Квестовые (4)"),
            ("notes", "Из записок (2)"),
        ],
        "cat_names": {
            "morgue": "Улица Морга",
            "crowns": "Улица Четырёх корон",
            "dayfair": "Dayfair Way",
            "sewers": "Канализация Центрального тороида",
            "quest": "Квестовый сейф (без метки)",
            "notes": "Код из записки",
        },
        "search_ph": "Поиск по району, коду (напр. 0004) или подсказке (вазы, часы, рагу)...",
        "hide_done": "Скрыть открытые",
        "prog_l": "Прогресс исследования",
        "copy": "Копировать",
        "copied": "Скопировано!",
        "opened": "Открыт",
        "empty": "По вашему фильтру сейфов не найдено. Очистите поиск или снимите галочку «Скрыть открытые».",
        "rules_h": "Как работают загадки с сейфами в Silver Palace",
        "rules_ul": (
            "<li><strong>Ведущие нули обязательны:</strong> если в загадке нужно посчитать предметы и их меньше 10 (4 вазы в Бутике или 9 витрин в Первой короне), добавляйте нули спереди → <code>0004</code> и <code>0009</code>.</li>"
            "<li><strong>Даты пишутся в формате ММДД:</strong> сначала месяц, затем день (25 октября → <code>1025</code>, 20 ноября → <code>1120</code>, 17 июня → <code>0617</code>).</li>"
            "<li><strong>Один код открывает два сейфа:</strong> комбинация <code>2468</code> подходит и для <strong>Предмостия</strong>, и для <strong>Первой короны</strong>.</li>"
            "<li><strong>Коды сейфов ≠ промокоды:</strong> эти 4-значные пароли вводятся на замках в мире игры, а промокоды на кристаллы (например, <code>SILVERPALACE1214</code>) активируются в настройках аккаунта.</li>"
        ),
        "more_h": "Другие инструменты Silver Palace",
        "more_1_t": "Калькулятор гаранта и круток →",
        "more_1_p": "Точный расчёт Кристаллов реактора до 100-круточного гаранта персонажа и 80-круточного мотива.",
        "more_2_t": "Раздел Silver Palace →",
        "more_2_p": "Все инструменты BuffForge для Silver Palace на одной странице.",
        "faq_h": "Частые вопросы о сейфах",
        "faq": [
            ("Сколько всего сейфов в Silver Palace 1.0?",
             "В версии 1.0 найдено 36 кодов: 26 Ящиков испытателя на улицах города (Улица Морга, Четыре короны, Dayfair Way), 4 сейфа в канализации Центрального тороида (1 этаж), 4 квестовых сейфа без метки на карте и 2 кода из городских записок."),
            ("Какой код от сейфа с вазами в Бутике?",
             "0004 — в комнате к северу от River Constabulary стоят 4 вазы с цветами, а числа меньше 10 вводятся с ведущими нулями."),
            ("Почему не получается добраться до третьего сейфа в Предмостии (2468)?",
             "Этот сейф на юге Предмостия доступен только с летающим ездовым животным — сначала продвиньтесь по основному сюжету."),
        ],
    },
}


def build_safes(lang):
    c = SAFE_COPY[lang]
    home = "Home" if lang == "en" else "Главная"
    home_p = "/" if lang == "en" else "/ru/"
    hub_p = "/silver-palace/" if lang == "en" else "/ru/silver-palace/"
    pity_p = "/silver-palace/pity-calculator/" if lang == "en" else "/ru/silver-palace/pity-calculator/"
    canon = "/silver-palace/safe-codes/" if lang == "en" else "/ru/silver-palace/safe-codes/"
    alt = {"en": "/silver-palace/safe-codes/", "ru": "/ru/silver-palace/safe-codes/"}

    cats_html = "".join(
        f'<button type="button" class="sp-tab{" active" if i == 0 else ""}" data-cat="{cid}">{lbl}</button>'
        for i, (cid, lbl) in enumerate(c["cats"])
    )
    faq_html = "".join(
        f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(c["faq"])
    )

    items_data = []
    for num, cat, q_en, q_ru, code, clue_en, clue_ru in SAFES:
        items_data.append({
            "n": num,
            "cat": cat,
            "catLabel": c["cat_names"][cat],
            "q": q_en if lang == "en" else q_ru,
            "qAlt": q_ru if lang == "en" else q_en,
            "code": code,
            "clue": clue_en if lang == "en" else clue_ru,
        })

    # Pre-render static HTML cards for SEO crawlability + instant first paint
    static_cards = []
    for it in items_data:
        static_cards.append(
            f'<article class="sp-safe" data-n="{it["n"]}" data-cat="{it["cat"]}">'
            f'<div class="sp-safe-top">'
            f'<div class="sp-safe-meta"><span class="sp-safe-num">#{it["n"]}</span><span class="sp-safe-q">{it["q"]}</span></div>'
            f'<div class="sp-safe-code-wrap"><span class="sp-code">{it["code"]}</span>'
            f'<button type="button" class="sp-copy" data-code="{it["code"]}">{c["copy"]}</button></div>'
            f'</div>'
            f'<p class="sp-safe-clue">{it["clue"]}</p>'
            f'<div class="sp-safe-foot"><span>{it["catLabel"]}</span>'
            f'<label class="sp-chk-lbl"><input type="checkbox" data-done="{it["n"]}"><span>{c["opened"]}</span></label>'
            f'</div></article>'
        )

    body = f"""{COMMON_STYLE}<main id="main" class="sp-wrap">
{crumbs_html(lang, [("Silver Palace", hub_p), (c["crumb"], None)])}
<section class="sp-hero">
  <div class="sp-banner">
    <img src="/assets/silver-palace/silvernia-detectives.webp" alt="Silver Palace detectives overlooking Silvernia city districts" width="1200" height="505">
    <span class="sp-banner-cap">{c["cap"]}</span>
  </div>
  <div class="sp-hero-body">
    <div class="sp-meta"><span class="sp-pill">{c["pill1"]}</span><span class="sp-pill muted">{c["pill2"]}</span></div>
    <h1>{c["h1"]}</h1>
    <p class="lede">{c["lede"]}</p>
  </div>
</section>

<section class="sp-sec">
  <div class="sp-bar-lbl"><span>{c["prog_l"]}</span><strong id="sp-sprog">0 / 36</strong></div>
  <div class="sp-bar-wrap" style="margin-bottom:16px"><div id="sp-sbar" class="sp-bar ok" style="width:0%"></div></div>
  <div class="sp-tabs" id="sp-ctabs">{cats_html}</div>
  <div class="sp-controls">
    <input id="sp-ssearch" class="sp-search" type="search" placeholder="{c["search_ph"]}" aria-label="{c["search_ph"]}">
    <label class="sp-toggle"><input id="sp-hide-done" type="checkbox"><span>{c["hide_done"]}</span></label>
  </div>
  <div id="sp-sgrid" class="sp-safe-grid">{"".join(static_cards)}</div>
  <p id="sp-sempty" style="display:none;text-align:center;color:#64748B;padding:24px 0">{c["empty"]}</p>
</section>

<section class="sp-sec">
  <h2>{c["rules_h"]}</h2>
  <ul>{c["rules_ul"]}</ul>
  <h3 style="margin:18px 0 6px;font-size:17px">{c["more_h"]}</h3>
  <div class="sp-links">
    <a class="sp-link" href="{pity_p}"><strong>{c["more_1_t"]}</strong><span>{c["more_1_p"]}</span></a>
    <a class="sp-link" href="{hub_p}"><strong>{c["more_2_t"]}</strong><span>{c["more_2_p"]}</span></a>
  </div>
</section>

<section class="sp-sec sp-faq">
  <h2>{c["faq_h"]}</h2>
  {faq_html}
</section>
</main>"""

    search_index = {
        str(it["n"]): (f"{it['n']} {it['q']} {it['qAlt']} {it['catLabel']} {it['code']} {it['clue']}").lower()
        for it in items_data
    }
    tail = f"""<script>
(function(){{
  var IDX={json.dumps(search_index, ensure_ascii=False)};
  var COPY_TXT={json.dumps(c["copy"], ensure_ascii=False)};
  var COPIED_TXT={json.dumps(c["copied"], ensure_ascii=False)};
  var KEY='bf_sp_safes_v1';
  var done={{}};
  try{{done=JSON.parse(localStorage.getItem(KEY)||'{{}}');}}catch(e){{}}
  var activeCat='all';
  var searchEl=document.getElementById('sp-ssearch');
  var hideEl=document.getElementById('sp-hide-done');
  var cards=Array.prototype.slice.call(document.querySelectorAll('#sp-sgrid .sp-safe'));

  function updateProgress(){{
    var cnt=0;
    cards.forEach(function(card){{
      var n=card.getAttribute('data-n');
      var isDone=!!done[n];
      card.classList.toggle('done',isDone);
      var cb=card.querySelector('[data-done]');
      if(cb) cb.checked=isDone;
      if(isDone) cnt++;
    }});
    document.getElementById('sp-sprog').textContent=cnt+' / '+cards.length;
    document.getElementById('sp-sbar').style.width=Math.round((cnt/cards.length)*100)+'%';
  }}

  function applyFilter(){{
    var q=(searchEl.value||'').trim().toLowerCase();
    var hide=!!hideEl.checked;
    var shown=0;
    cards.forEach(function(card){{
      var n=card.getAttribute('data-n');
      var cat=card.getAttribute('data-cat');
      var okCat=(activeCat==='all'||cat===activeCat);
      var okHide=(!hide||!done[n]);
      var okQ=(!q||(IDX[n]||'').indexOf(q)!==-1);
      var vis=okCat&&okHide&&okQ;
      card.style.display=vis?'':'none';
      if(vis) shown++;
    }});
    document.getElementById('sp-sempty').style.display=shown===0?'block':'none';
  }}

  document.querySelectorAll('#sp-ctabs .sp-tab').forEach(function(btn){{
    btn.addEventListener('click',function(){{
      activeCat=btn.getAttribute('data-cat');
      document.querySelectorAll('#sp-ctabs .sp-tab').forEach(function(b){{
        b.classList.toggle('active',b===btn);
      }});
      applyFilter();
    }});
  }});

  document.querySelectorAll('#sp-sgrid [data-done]').forEach(function(cb){{
    cb.addEventListener('change',function(){{
      var n=cb.getAttribute('data-done');
      if(cb.checked) done[n]=1; else delete done[n];
      try{{localStorage.setItem(KEY,JSON.stringify(done));}}catch(e){{}}
      updateProgress();
      applyFilter();
    }});
  }});

  document.querySelectorAll('#sp-sgrid .sp-copy').forEach(function(btn){{
    btn.addEventListener('click',function(){{
      var code=btn.getAttribute('data-code');
      if(navigator.clipboard) navigator.clipboard.writeText(code);
      btn.textContent=COPIED_TXT;
      setTimeout(function(){{btn.textContent=COPY_TXT;}},1200);
    }});
  }});

  searchEl.addEventListener('input',applyFilter);
  hideEl.addEventListener('change',applyFilter);
  updateProgress();
  applyFilter();
}})();
</script>"""

    jl = [
        breadcrumb_jsonld(lang, [(home, home_p), ("Silver Palace", hub_p), (c["crumb"], canon)]),
        {
            "@context": "https://schema.org", "@type": "WebApplication",
            "name": c["title"], "description": c["desc"],
            "url": BASE + canon, "inLanguage": lang,
            "applicationCategory": "GameApplication", "operatingSystem": "Any modern browser",
            "datePublished": "2026-12-16", "dateModified": "2026-12-16",
            "offers": {"@type": "Offer", "price": "0"},
        },
    ]
    out_rel = "silver-palace/safe-codes/index.html" if lang == "en" else "ru/silver-palace/safe-codes/index.html"
    out_path = os.path.join(ROOT, out_rel)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(page(lang, c["title"], c["desc"], canon, alt, body, jsonld=jl, games=("silver-palace",), tail=tail))
    print("wrote", out_rel)


def main():
    build_pity("en")
    build_pity("ru")
    build_safes("en")
    build_safes("ru")
    print("build_silver_palace done")


if __name__ == "__main__":
    main()
