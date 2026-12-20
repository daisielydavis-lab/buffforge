#!/usr/bin/env python3
"""Build Silver Palace Phase 1 Tools: Gacha & Pity Calculator + All 36 Safe Codes Finder (EN + RU).

Verified against Elementa Games Dec 12–14, 2026 launch notices, Prydwen 1.0 banner schedule,
Showgamer RU gacha rules, TOPUPlive/LDShop 146-pull launch rewards breakdown, Sportskeeda,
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
# (num, cat, q_en, q_ru, code, req_tag, clue_en, clue_ru)
# req_tag: none | mount | window | combat | quest | note
# ---------------------------------------------------------------------------
SAFES = [
    # Morgue Street (7)
    (1, "morgue", "Bridgehead Quarter", "Предмостие", "1235", "none",
     "Warehouse in northern Bridgehead (climb stairs inside). No riddle note — enter directly.",
     "Склад в северной части Предмостия (поднимитесь по лестнице). Без загадки — вводите напрямую."),
    (2, "morgue", "Bridgehead Quarter", "Предмостие", "1025", "none",
     "Building right next to the northern warehouse. Farewell letter + newspaper: departure date aboard the Westward (Oct 25 → 1025).",
     "Здание рядом со складом. Прощальная записка и газета указывают дату отплытия «Westward» — 25 октября (1025)."),
    (3, "morgue", "Bridgehead Quarter", "Предмостие", "2468", "mount",
     "South Bridgehead (requires flying mount Silverium Pegasus). Letter about a child counting carriages in pairs (+2 each wave: 2, 4, 6, 8).",
     "Юг Предмостия (нужен летающий маунт Silverium Pegasus). Записка о вагонах по парам (+2 каждый раз: 2, 4, 6, 8)."),
    (4, "morgue", "Felix Quarter", "Квартал Феликса", "3842", "none",
     "Starting district Challenger's Lockbox (check map question marks in Felix Quarter). No riddle note.",
     "Ящик испытателя в стартовом Квартале Феликса (проверьте знаки вопроса на карте). Без записки."),
    (5, "morgue", "Meadow Quarter", "Луговой квартал", "4869", "none",
     "Garden area in Meadow Quarter (Mini Enigma). No riddle note — enter directly.",
     "В саду Лугового квартала (малая загадка). Без подсказки — вводите напрямую."),
    (6, "morgue", "Meadow Quarter", "Луговой квартал", "2026", "none",
     "Inside a Meadow house. Math note: sum then difference (23&7→3016, 26&15→4111; 104+98=202, 104−98=6 → 2026).",
     "Внутри дома в Луговом квартале. Математическая записка: сумма, затем разность (104+98=202, 104−98=6 → 2026)."),
    (7, "morgue", "Riverside Quarter", "Набережная", "0421", "none",
     "Under a bridge southwest of the Riverside Cognito Pin. No riddle note.",
     "Под мостом к юго-западу от точки быстрого перемещения Набережной. Без загадки."),

    # Four Crowns Street (12)
    (8, "crowns", "Boutique Quarter", "Бутик", "3652", "none",
     "West of Midsummer Night's Ballroom. Four digits are written vertically on the door beside the lockbox (read top to bottom).",
     "К западу от бального зала Midsummer Night's Ballroom. Цифры написаны сверху вниз на двери рядом с Ящиком испытателя."),
    (9, "crowns", "Boutique Quarter", "Бутик", "0004", "window",
     "North of River Constabulary (enter through open window). Note asks for the number of flower vases in the room (4 → 0004).",
     "К северу от River Constabulary (войдите через открытое окно). Записка просит посчитать вазы с цветами в комнате (4 → 0004)."),
    (10, "crowns", "Finance Quarter", "Финансовый квартал", "0315", "none",
     "Inside the building west of Jon's Pizza shop. No riddle note.",
     "В здании к западу от пиццерии Jon's Pizza. Без загадки."),
    (11, "crowns", "First Crown Quarter", "Первая корона", "2468", "window",
     "South of the Network Shutdown puzzle (enter via open window). Paintings show digits 8, 6, 4, 2 arranged in order → 2468.",
     "К югу от загадки «Отключение сети» (через открытое окно). Цифры 8, 6, 4, 2 на картинах в комнате по порядку → 2468."),
    (12, "crowns", "First Crown Quarter", "Первая корона", "0009", "none",
     "Southwest of Victim's Decree. Count every display case across the interior (3 in room + 4 in hall + 2 in study = 9 → 0009).",
     "К юго-западу от Указа жертвы. Сложите все витрины внутри (3 в комнате + 4 в коридоре + 2 в кабинете = 9 → 0009)."),
    (13, "crowns", "Sentinel Quarter", "Квартал Стражей", "8432", "none",
     "Warehouse in Sentinel Quarter. No riddle note — enter directly.",
     "Склад в Квартале Стражей. Без записки — вводите напрямую."),
    (14, "crowns", "Sentinel Quarter", "Квартал Стражей", "2193", "none",
     "Bar area. Logic note: 4 digits sum to 15; 1st = 2×2nd, 3rd = 3×4th (2+1+9+3 = 15 → 2193).",
     "Район бара. Загадка: сумма 4 цифр равна 15; 1-я вдвое больше 2-й, 3-я втрое больше 4-й (2+1+9+3 = 15 → 2193)."),
    (15, "crowns", "Toroid Spine Quarter", "Центральный тороид", "1004", "mount",
     "North Toroid Spine (no stairs — fly via mount or grapple from adjacent roof to balcony). Clue on cabinet & phonograph table.",
     "Север Центрального тороида (лестницы нет — летите на маунте или крюком с крыши на балкон). Подсказка на шкафу и фонографе."),
    (16, "crowns", "Toroid Spine Quarter", "Центральный тороид", "1476", "none",
     "East Toroid Spine (reachable by stairs). Silver Challenger note lists 4 furniture items in order: desk, chair, bookcase, flowerpot.",
     "Восток Центрального тороида (по лестнице). Порядок предметов мебели из записки: стол, стул, шкаф, цветочный горшок."),
    (17, "crowns", "Toroid Spine Quarter", "Центральный тороид", "5280", "mount",
     "South of Toroid Spine (take the zipline underneath up to the balcony). Mastermind deduction note (498/412/854/739 + last digit 0 → 5280).",
     "К югу от Хребта тороида (поднимитесь по тросу на балкон). Логическая загадка с числами 498/412/854/739 и нулём в конце → 5280."),
    (18, "crowns", "Toroid Spine Quarter", "Центральный тороид", "1030", "mount",
     "West Toroid Spine (high floor — fly to room via mount). Poem points to the stopped wall clock directly above the safe: 10:30.",
     "Запад Центрального тороида (высокий этаж — проще долететь на маунте). Стих указывает на остановившиеся часы над сейфом (10:30)."),
    (19, "crowns", "UMI Branch Quarter", "Филиал UMI", "1120", "none",
     "House northeast of Gelato & Chill. Letter + newspaper about Mrs Wade's burglary dated Nov 20 (1120).",
     "Дом к северо-востоку от Gelato & Chill. Газета с датой кражи у миссис Уэйд — 20 ноября (1120)."),

    # Dayfair Way (7)
    (20, "dayfair", "North Church Quarter", "Северный церковный квартал", "1748", "none",
     "Cemetery near the Cathedral of Illumination. No riddle note.",
     "Кладбище рядом с Собором Озарения (Cathedral of Illumination). Без загадки."),
    (21, "dayfair", "North Church Quarter", "Северный церковный квартал", "2513", "none",
     "Warehouse northeast of the Cathedral of Illumination. No riddle note.",
     "Склад к северо-востоку от Собора Озарения. Без загадки."),
    (22, "dayfair", "North Church Quarter", "Северный церковный квартал", "3748", "none",
     "Storage near Experimentum Albi. Order log: 10−7 = 3 tool kits, 7 lights, 3+1 = 4 tins, 4×2 = 8 Backup Reactors → 3748.",
     "Кладовая рядом с Experimentum Albi. Накладная: 10−7 = 3 набора, 7 фонарей, 4 банки, 8 резервных реакторов → 3748."),
    (23, "dayfair", "North Church Quarter", "Северный церковный квартал", "4726", "none",
     "Kitchen near Experimentum Albi. Stew recipe ingredient counts in order: 4 onions, 7 potatoes, 2 carrots, 6 cabbages.",
     "Кухня рядом с Experimentum Albi. Количество ингредиентов в рецепте рагу по порядку: 4 лука, 7 картофелин, 2 моркови, 6 капуст."),
    (24, "dayfair", "South Church Quarter", "Южный церковный квартал", "0617", "none",
     "Painting Gallery / storage. Receipt lists 4 dates; delivery date of the paintings is June 17 (0617).",
     "Галерея картин. В квитанции указаны 4 даты, но доставка картин пришлась на 17 июня (0617)."),
    (25, "dayfair", "South Church Quarter", "Южный церковный квартал", "0319", "none",
     "Random alcove surrounded by barrels in South Church Quarter. No riddle note.",
     "Закуток с бочками в Южном церковном квартале. Без загадки."),
    (26, "dayfair", "South Church Quarter", "Южный церковный квартал", "0322", "none",
     "Garden area. Two notes pair symbols on a digit grid (scales/chest=0, watch/keys=3, chest/watch=2, scales/watch=2).",
     "Сад Южного церковного квартала. Таблица пар символов из двух записок даёт 0-3-2-2."),

    # Sewers under Toroid Spine Quarter (4)
    (27, "sewers", "Toroid Spine Sewers (Floor 1)", "Канализация Центрального тороида (1 эт.)", "4268", "combat",
     "Eastern section of Central Toroid Sewers (clear enemy waves and open gate; clue behind safe).",
     "Восточная часть канализации Центрального тороида (пройдите волны врагов и откройте ворота; подсказка за сейфом)."),
    (28, "sewers", "Toroid Spine Sewers (Floor 1)", "Канализация Центрального тороида (1 эт.)", "1458", "combat",
     "Room opposite Safe #27 leading deeper into sewers. Circled numbers on wall (second circled value is 2+2=4 → 1458).",
     "Комната напротив сейфа №27. Обведённые числа на стене (второе обведённое число: 2+2=4 → 1458)."),
    (29, "sewers", "Toroid Spine Sewers (Floor 1)", "Канализация Центрального тороида (1 эт.)", "5438", "combat",
     "Northeast sewers past tough guards, fast-travel pin, and two ziplines. Code written on the wall behind the safe.",
     "Северо-восток канализации за сильными врагами, точкой телепорта и двумя тросами. Код на стене за сейфом."),
    (30, "sewers", "Toroid Spine Sewers (Floor 1)", "Канализация Центрального тороида (1 эт.)", "5418", "combat",
     "Follow the corridor right past the southern sewer entrance (defeat guards first; clue on nearby wall).",
     "По коридору сразу за южным входом в канализацию (сначала победите врагов; подсказка на стене рядом)."),

    # Quest Safes (4, unmarked on map)
    (31, "quest", "Bridgehead Quarter (Quest)", "Предмостие (задание)", "9527", "combat",
     "Unmarked Joint Patrol rescue event in Bridgehead (defeat enemy waves + boss; code inside cell behind civilian).",
     "Боевое событие без метки в Предмостии (отбейте волны врагов и босса; код внутри камеры за спасённым гражданским)."),
    (32, "quest", "Finance Quarter (Quest)", "Финансовый квартал (задание)", "8471", "combat",
     "Special Response challenge west of Sunday Lounge in Finance Quarter (no map lockbox marker).",
     "Испытание Special Response к западу от Sunday Lounge в Финансовом квартале (без метки на карте)."),
    (33, "quest", "UMI Branch Quarter (Quest)", "Филиал UMI (задание)", "5263", "quest",
     "Quest safe encountered in UMI Branch Quarter (Four Crowns Street). Unmarked on map.",
     "Квестовый сейф в квартале Филиала UMI (улица Четырёх корон). Не отмечен на карте."),
    (34, "quest", "South Church Quarter (Quest)", "Южный церковный квартал (задание)", "9742", "quest",
     "Quest safe encountered in South Church Quarter (Dayfair Way). Unmarked on map.",
     "Квестовый сейф в Южном церковном квартале (Dayfair Way). Не отмечен на карте."),

    # Codes Written in Notes (2)
    (35, "notes", "City Note (Constabulary Diary)", "Городская записка (Дневник полиции)", "1209", "note",
     "Constabulary officer's diary: monthly safe code changed from 0721 (founding date) to the archives' date, written 3 times: 1209.",
     "Дневник офицера полиции: код месяца сменился с 0721 на дату основания архива, записано трижды — 1209."),
    (36, "notes", "City Note (UMI Safe Manual)", "Городская записка (Инструкция UMI)", "9999", "note",
     "UMI safe manual warns owners to change the factory default combination (9-9-9-9) before use.",
     "Инструкция к сейфу UMI предупреждает сменить заводской код по умолчанию (9-9-9-9) перед использованием."),
]

COMMON_STYLE = """<style>
.sp-wrap{max-width:1040px;margin:0 auto;padding:22px 20px 68px}
.sp-hero{background:#fff;border:1px solid #E2E8F0;border-top:3px solid #E11D48;border-radius:16px;overflow:hidden;margin-bottom:20px;box-shadow:0 8px 24px rgba(15,23,42,.05)}
.sp-banner{position:relative;aspect-ratio:21/8;min-height:170px;max-height:270px;background:#0F172A;overflow:hidden}
.sp-banner img{width:100%;height:100%;object-fit:cover;display:block}
.sp-banner::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,23,42,.06) 0%,rgba(15,23,42,.62) 100%)}
.sp-banner-cap{position:absolute;right:14px;bottom:10px;z-index:2;font-size:11.5px;color:rgba(255,255,255,.88);background:rgba(15,23,42,.58);padding:3px 10px;border-radius:999px;backdrop-filter:blur(4px)}
.sp-hero-body{padding:22px 26px 24px}
.sp-meta{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:10px;font-family:var(--mono);font-size:12px;font-weight:700}
.sp-pill{background:#FFF1F2;color:#BE123C;padding:4px 10px;border-radius:999px;border:1px solid rgba(225,29,72,.22)}
.sp-pill.muted{background:#F3F6FA;color:#334155;border-color:#E2E8F0}
.sp-hero h1{margin:0 0 10px;font-size:clamp(1.75rem,3.1vw,2.35rem);line-height:1.15;color:#0F172A;letter-spacing:-.025em}
.sp-hero p.lede{margin:0;font-size:15.5px;line-height:1.65;color:#334155}
.sp-sec{background:#fff;border:1px solid #E2E8F0;border-radius:16px;padding:22px 26px;margin-bottom:20px;box-shadow:0 3px 12px rgba(15,23,42,.03)}
.sp-sec h2{margin:0 0 10px;font-size:20px;color:#0F172A;letter-spacing:-.015em}
.sp-sec h3{margin:18px 0 8px;font-size:16.5px;color:#0F172A}
.sp-sec p,.sp-sec li{font-size:15px;line-height:1.66;color:#334155}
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
.sp-freebies{margin-top:16px;padding:15px 17px;background:#F8FAFC;border:1px solid #E2E8F0;border-radius:12px}
.sp-freebies h3{margin:0 0 6px;font-size:15.5px;color:#0F172A}
.sp-freebies p.sub{margin:0 0 10px;font-size:13.5px;color:#64748B}
.sp-fgrid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.sp-fitem{display:flex;align-items:flex-start;gap:9px;padding:9px 11px;background:#fff;border:1px solid #E2E8F0;border-radius:10px;cursor:pointer;font-size:13.5px;color:#1E293B}
.sp-fitem input{width:16px;height:16px;accent-color:#E11D48;margin-top:2px;flex-shrink:0}
.sp-fitem small{display:block;font-size:12px;color:#64748B;margin-top:2px}
.sp-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:14px 0}
.sp-card{background:#F8FAFC;border:1px solid #E2E8F0;border-left:4px solid #E11D48;border-radius:12px;padding:15px 17px}
.sp-card.teal{border-left-color:#0D9488}
.sp-card h3{margin:0 0 6px;font-size:16px}
.sp-card p{margin:0;font-size:14px;line-height:1.58}
.sp-stats-strip{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:0 0 18px}
.sp-stat{background:#F8FAFC;border:1px solid #E2E8F0;border-radius:12px;padding:12px 14px}
.sp-stat span{display:block;font-size:12px;font-weight:600;color:#64748B}
.sp-stat strong{display:block;font-family:var(--mono);font-size:19px;color:#0F172A;margin-top:2px}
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
.sp-req{display:inline-block;padding:2px 7px;border-radius:6px;font-size:11px;font-weight:700;background:#FEF3C7;color:#92400E}
.sp-req.combat{background:#FEE2E2;color:#991B1B}
.sp-req.window{background:#E0F2FE;color:#075985}
.sp-safe-clue{margin:0;font-size:13.5px;line-height:1.54;color:#475569}
.sp-safe-foot{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:auto;padding-top:6px;border-top:1px dashed #E2E8F0;font-size:12.5px;color:#64748B}
.sp-chk-lbl{display:inline-flex;align-items:center;gap:6px;cursor:pointer;font-weight:600;color:#334155}
.sp-chk-lbl input{width:16px;height:16px;accent-color:#0D9488}
.sp-src{background:#F8FAFC;border:1px solid #E2E8F0;border-radius:12px;padding:14px 18px;font-size:13.5px;color:#475569}
.sp-src strong{color:#0F172A}
.sp-src ul{margin:6px 0 0;padding-left:18px}
.sp-src li{font-size:13.5px;line-height:1.55}
.sp-links{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:12px}
.sp-link{display:block;padding:15px 17px;background:#FFF1F2;border:1px solid rgba(225,29,72,.22);border-radius:12px;text-decoration:none;color:#0F172A}
.sp-link:hover{border-color:#E11D48}
.sp-link strong{display:block;font-size:15.5px;color:#BE123C;margin-bottom:3px}
.sp-link span{font-size:13.5px;color:#334155}
.sp-faq details{border-top:1px solid #E2E8F0;padding:12px 0}
.sp-faq details:first-of-type{border-top:0}
.sp-faq summary{font-weight:700;font-size:15.5px;color:#0F172A;cursor:pointer}
.sp-faq p{margin:8px 0 0}
@media(max-width:780px){.sp-calc-grid,.sp-safe-grid,.sp-links,.sp-cards,.sp-fgrid{grid-template-columns:1fr}.sp-stats-strip{grid-template-columns:1fr 1fr}}
</style>"""


# ---------------------------------------------------------------------------
# TOOL 1: Pity Calculator + Launch 1.0 Free Pulls & Banner Reference (EN + RU)
# ---------------------------------------------------------------------------
PITY_COPY = {
    "en": {
        "title": "Silver Palace Pity Calculator (100 / 80 Hard Pity) | BuffForge",
        "desc": "Calculate exact pulls and Reactor Crystals for Silver Palace 1.0 hard pity (100 Limited Character, 80 Motive/Standard, 50 Debut), add unclaimed 146 launch free pulls, and check Cinderella / Red Rose banner carry-over rules.",
        "crumb": "Gacha & Pity Calculator",
        "pill1": "LAUNCH 1.0 RULES · HARD PITY ONLY",
        "pill2": "Updated Dec 20, 2026",
        "cap": "Official 1.0 launch cast artwork · Elementa Games",
        "h1": "Silver Palace Gacha &amp; Pity Calculator (1.0 Launch Rules)",
        "lede": "Calculate exactly how many pulls and <strong>Reactor Crystals</strong> (160 per pull) you need for guaranteed hard pity across all five Silver Palace 1.0 banners — plus add any unclaimed <strong>146 launch free pulls</strong> to see if you can guarantee <strong>Cinderella</strong> before January 4, 2027. The calculator still models worst-case <strong>hard pity</strong>. The Dec 19 official letter disclosed limited-character soft pity from pull 66, reaching 30% at pull 99.",
        "sec_h": "1. Hard Pity &amp; Reactor Crystals Calculator",
        "banners": [
            {"id": "lim_char", "name": "Limited Character (100)", "full": "Limited-Time Repertoire — The Ant's Revenge (Cinderella)", "max": 100, "cost": 160, "shot": "Judgement Shots", "rate": "0.4% featured / 1.4% overall 5★ · 100 hard pity · carries over"},
            {"id": "lim_mot", "name": "Limited Motive (80)", "full": "Limited-Time Monologue — Her Heart, the Flames Within", "max": 80, "cost": 160, "shot": "Deduction Shots", "rate": "0.4% featured / 1.5% overall featured · 80 hard pity · carries over"},
            {"id": "std_char", "name": "Standard Character (80)", "full": "Standard Repertoire (Behind the Curtain)", "max": 80, "cost": 160, "shot": "Simulation Shots", "rate": "Random standard 5★ character · 80 hard pity"},
            {"id": "std_mot", "name": "Standard Motive (80)", "full": "Standard Monologue (Hidden Pages)", "max": 80, "cost": 160, "shot": "Simulation Shots", "rate": "Random standard 5★ Motive · 80 hard pity"},
            {"id": "debut", "name": "Debut Banner (50 / 40 shots)", "full": "Debut Performance (A New Curtain Rises)", "max": 50, "cost": 128, "shot": "Simulation Shots (20% off)", "rate": "Guaranteed standard 5★ in 50 pulls (40 Simulation Shots total; 10-pulls only)"},
        ],
        "freebies_h": "Add Unclaimed 1.0 Launch Freebies (Optional)",
        "freebies_sub": "Tick rewards you haven't claimed yet — only currency valid for your selected banner is added automatically.",
        "freebies": [
            {"id": "f_code", "label": "Launch Code SILVERPALACE1214", "sub": "+1,600 Reactor Crystals (10 pulls · expires Dec 21, 2026, 23:59 UTC+8)", "crys": 1600, "j": 0, "s": 0},
            {"id": "f_open", "label": "Opening Sign In (Login Event)", "sub": "+10 Judgement Shots (Limited Character only)", "crys": 0, "j": 10, "s": 0},
            {"id": "f_fort", "label": "Fortnight of Deduction", "sub": "+10 Judgement Shots + 20 Simulation Shots (+ free 5★ Cynthia II)", "crys": 0, "j": 10, "s": 20},
            {"id": "f_grow", "label": "A Tale of Growth (Progression)", "sub": "+1,200 Reactor Crystals + 50 Simulation Shots", "crys": 1200, "j": 0, "s": 50},
            {"id": "f_vest", "label": "Vestigia (Exploration / Story)", "sub": "+1,400 Reactor Crystals + 20 Simulation Shots", "crys": 1400, "j": 0, "s": 20},
            {"id": "f_preg", "label": "Pre-Reg & Social Milestones", "sub": "+20 Simulation Shots (+ free 4★ Cordelia)", "crys": 0, "j": 0, "s": 20},
        ],
        "pity_l": "Current Pity (pulls already made)",
        "crys_l": "Reactor Crystals owned",
        "shot_l": "Available Shots for this banner",
        "k_need": "Pulls to hard pity",
        "k_avail": "Total pulls available",
        "k_gap": "Remaining pull gap",
        "k_crys": "Reactor Crystals needed",
        "warn": "<strong>Critical 1.0 Launch Trap (Read Before Pulling):</strong> Although launch marketing highlights <strong>146+ free pulls</strong>, <strong>110 of those are Simulation Shots</strong> (Standard &amp; Debut banners only). For Limited Character banners (<strong>Cinderella</strong> / <strong>Red Rose</strong>), free launch events grant <strong>20 Judgement Shots + 4,200 Reactor Crystals (26 pulls) = 46 limited pulls</strong> before story, quests, and exploration (such as 600 Crystals from 30 map Challenger's Lockboxes). Never spend Reactor Crystals on Debut Performance or Standard banners.",
        "phase_h": "2. Live Version 1.0 Banner Schedule &amp; Carry-Over Rules",
        "phase_cards": [
            ("Phase 1 Live: Dec 14, 2026 – Jan 4, 2027 (11:59:59 Server Time)",
             "<strong>Limited-Time Repertoire — &ldquo;The Ant&rsquo;s Revenge&rdquo;:</strong> Features limited 5★ <strong>Cinderella (Ashley)</strong> (Ignis / Outlaw) with 4★ rate-ups <strong>Bentham, Argos, and Firtho</strong>. Cinderella will <em>not</em> be added to the Standard pool. <strong>Limited-Time Monologue — &ldquo;Her Heart, the Flames Within&rdquo;:</strong> Features her signature 5★ Motive <strong>The Burning Stone Mystery</strong> (4★ rate-ups: The Office Mystery, The Duplicity Mystery, The Heart Rate Mystery).", False),
            ("Upcoming Schedule: Phase 2 (Jan 4) &amp; Version 1.1",
             "<strong>Phase 2 (starts Jan 4, 2027):</strong> Limited 5★ <strong>Red Rose</strong> (team buffer / CRIT DMG support) replaces Cinderella, alongside her signature Motive. <strong>Version 1.1:</strong> Confirmed debut of limited 5★ <strong>Bunsen</strong> (Gravitas). Your 100-pull Limited Repertoire counter carries over cleanly between Cinderella, Red Rose, and Bunsen; Limited Monologue (80) carries over separately.", True),
            ("Debut Performance: &ldquo;A New Curtain Rises&rdquo; (5-Hero Pool)",
             "Contains five standard 5★ characters: <strong>Rex, Gratia, Tinsley, Cynthia II, and Morgane</strong>. Pulls are 10-at-a-time for <strong>8 Simulation Shots</strong> (20% discount; 40 shots max for 50 pulls) and the banner closes after 50 pulls. <strong>Tip:</strong> Since <strong>Cynthia II</strong> is already free from <em>Fortnight of Deduction</em>, only spend free Simulation Shots here.", True),
            ("Reroll Reality Check (No Guest Login)",
             "Silver Palace requires an account login (no guest account button). Reaching the Revelations gacha unlock takes roughly <strong>25–30 minutes</strong> of opening story per account, so rerolling requires separate email addresses. Most players keep their first account and rely on free 5★ <strong>Cynthia II</strong> + Debut Performance 5★.", False),
        ],
        "tbl_h": "3. Complete Silver Palace 1.0 Banner &amp; Pity Reference",
        "th": ["Banner", "Currency", "Hard Pity", "Max Crystals", "50/50 &amp; Carry-Over Rules"],
        "rows": [
            ("Limited-Time Repertoire", "Judgement Shots", "100 pulls", "16,000", "0.4% featured / 1.4% overall 5★. Losing 50/50 does NOT reset 100-pull counter; carries over to next Limited Character banner."),
            ("Limited-Time Monologue", "Deduction Shots", "80 pulls", "12,800", "0.8% any 5★ / 0.4% featured (1.5% overall featured). Losing 50/50 keeps progress toward 80; carries over to next Limited Motive banner."),
            ("Standard Repertoire", "Simulation Shots", "80 pulls", "12,800", "Permanent character pool (Behind the Curtain). Separate pity counter."),
            ("Standard Monologue", "Simulation Shots", "80 pulls", "12,800", "Permanent Motive pool (Hidden Pages). Separate pity counter."),
            ("Debut Performance", "Simulation Shots", "50 pulls (40 shots)", "6,400 eq.", "20% off (8 shots per 10-pull). Closes after 50 pulls; does NOT carry over."),
        ],
        "code_h": "Launch Redeem Code (Expires Dec 21, 2026)",
        "code_p": '<strong>7 Active Launch Codes (Checked Dec 20, 2026):</strong> Redeem <code>SILVERPALACE1214</code> before <strong>Dec 21, 2026, 23:59 UTC+8</strong> for <strong>1,600 Reactor Crystals</strong> (10 pulls), 30,000 Ounces, and Everburning Chainsword <button type="button" class="sp-copy" onclick="navigator.clipboard&amp;&amp;navigator.clipboard.writeText(\'SILVERPALACE1214\');this.textContent=\'Copied!\'">Copy SILVERPALACE1214</button>. Plus 6 bonus resource codes (20,000 Ounces + EXP books/bookmarks each): <code>JPOOH</code>, <code>SP1214</code>, <code>SP777</code>, <code>SP888</code>, <code>SILVERGIFT</code>, and <code>SILVERPALACESPB</code>. Also check Mailbox for the <strong>11M-Downloads Welcome Gift</strong> (20 Judgement + 10 Deduction Shots mailed Dec 15–17). The Dec 19 letter also mailed pity-bug compensation (10 Judgement, 10 Deduction, and 10 Simulation Shots) plus 5★ Assistant Résumé Folder and 5★ Mysteries of the Unwitting.',
        "src_h": "Verified Data Sources",
        "src_li": (
            '<li>Elementa Games Official Launch Banner Notices (Dec 12–14, 2026) — 100/80 hard pity, 0.4%/1.4%/1.5% rates, and carry-over rules.</li>'
            '<li><a href="https://dotgg.gg/silver-palace/silver-palace-a-letter-from-silver-studio/" target="_blank" rel="noopener noreferrer">A Letter from Silver Studio</a> (Dec 19, 2026) — limited-character soft pity from pull 66 to 30% at pull 99; hard pity remains 100 / 80. Pity-counter bug fix and mail compensation.</li>'
            '<li>Prydwen Silver Palace Banner Schedule (Dec 12, 2026) — Phase 1 Cinderella (Dec 14 – Jan 4) and Debut Performance 5★ pool.</li>'
            '<li>Showgamer RU Gacha Guide &amp; TOPUPlive / LDShop Launch Breakdown (Dec 11–14, 2026) — 146 free launch pulls itemized by currency type.</li>'
        ),
        "more_h": "More Silver Palace Tools",
        "more_1_t": "All 36 Safe Codes Finder (600+ Free Crystals) →",
        "more_1_p": "Search all 36 Challenger's Lockbox, Sewer, Quest &amp; Note codes by district to farm extra Reactor Crystals.",
        "more_2_t": "Silver Palace Hub →",
        "more_2_p": "All BuffForge Silver Palace tools and launch notes in one place.",
        "faq_h": "4. Gacha &amp; Pity FAQ",
        "faq": [
            ("Is there a published soft-pity ramp?",
             "Yes. Elementa's Dec 19, 2026 letter from Silver Studio says the mechanics have been in effect since launch: starting at pull 66 of each Limited-Time Repertoire cycle, the base rate for the current limited 5★ increases with each pull and reaches 30% at pull 99. Hard pity remains 100 for the limited character and 80 for Motive and standard banners. This calculator still models worst-case hard pity. The same letter fixed a bug that set the limited pity counter to 90 / 70 in some cases and started mail compensation on Dec 19."),
            ("Does losing 50/50 reset the 100-pull counter?",
             "No. Pulling an off-banner 5★ does not reset your 100-pull (character) or 80-pull (Motive) guarantee counter — it only resets when you obtain the featured 5★."),
            ("Can I use Simulation Shots on Cinderella's banner?",
             "No. Simulation Shots only work on Standard Repertoire, Standard Monologue, and Debut Performance. Cinderella's Limited-Time Repertoire requires Judgement Shots or Reactor Crystals (160 per pull)."),
            ("How do I get the free 5★ Cynthia II?",
             "Log in during the Fortnight of Deduction launch event to claim both 5★ Cynthia II (Luna's Scion) and her signature 5★ Motive, The Daydream Mystery, plus 10 Judgement Shots and 20 Simulation Shots."),
        ],
        "js": {
            "locale": "en-US",
            "of_max": "of {m} hard pity",
            "ready_v": "You have enough resources to hit hard pity ({s} surplus pulls left over).",
            "short_v": "You are {g} pull(s) short of hard pity ({c} more Reactor Crystals needed).",
            "shots_from": "{s} shots + {c} from Crystals",
            "surplus": "+{n} surplus",
            "zero_gap": "Funded!",
        },
    },
    "ru": {
        "title": "Калькулятор гаранта Silver Palace (100 / 80) | BuffForge",
        "desc": "Точный калькулятор круток и Кристаллов реактора до жёсткого гаранта Silver Palace 1.0 (100 персонаж, 80 мотив/стандарт, 50 новичок), разбор 146 стартовых круток и расписание баннеров Золушки и Красной Розы.",
        "crumb": "Калькулятор гаранта и круток",
        "pill1": "ПРАВИЛА РЕЛИЗА 1.0 · ТОЛЬКО ЖЁСТКИЙ ГАРАНТ",
        "pill2": "Обновлено 20 дек 2026",
        "cap": "Официальный арт релиза 1.0 · Elementa Games",
        "h1": "Калькулятор гаранта и круток Silver Palace (правила релиза 1.0)",
        "lede": "Рассчитайте точное число круток и <strong>Кристаллов реактора</strong> (160 за крутку) до жёсткого гаранта во всех пяти баннерах Silver Palace 1.0 — и добавьте ещё не собранные награды из <strong>146 стартовых круток</strong>, чтобы проверить, хватит ли на <strong>Золушку (Cinderella)</strong> до 4 января 2027. Калькулятор по-прежнему считает худший случай <strong>жёсткого гаранта</strong>. Письмо от 19 декабря раскрыло софт-пити лимитного персонажа с 66-й крутки до 30% на 99-й.",
        "sec_h": "1. Калькулятор жёсткого гаранта и Кристаллов реактора",
        "banners": [
            {"id": "lim_char", "name": "Временный репертуар (100)", "full": "Временный репертуар — Месть муравья (Золушка / Cinderella)", "max": 100, "cost": 160, "shot": "Выстрелы суждения", "rate": "0,4% лимит / 1,4% итог 5★ · гарант 100 · переносится"},
            {"id": "lim_mot", "name": "Временный монолог (80)", "full": "Временный монолог — Лимитный мотив (The Burning Stone Mystery)", "max": 80, "cost": 160, "shot": "Выстрелы дедукции", "rate": "0,8% любой 5★ / 0,4% лимит (1,5% итог) · гарант 80 · переносится"},
            {"id": "std_char", "name": "Стандарт: персонажи (80)", "full": "Стандартный репертуар «За кулисами»", "max": 80, "cost": 160, "shot": "Выстрелы симуляции", "rate": "Случайный стандартный 5★ персонаж · гарант 80"},
            {"id": "std_mot", "name": "Стандарт: мотивы (80)", "full": "Стандартный монолог «Скрытые страницы»", "max": 80, "cost": 160, "shot": "Выстрелы симуляции", "rate": "Случайный стандартный 5★ мотив · гарант 80"},
            {"id": "debut", "name": "Баннер новичка (50 / 40 выстр.)", "full": "Баннер новичка «Поднимается занавес»", "max": 50, "cost": 128, "shot": "Выстрелы симуляции (скидка 20%)", "rate": "Стандартный 5★ за 50 круток (нужно 40 Выстрелов симуляции, только по 10)"},
        ],
        "freebies_h": "Добавить ещё не собранные стартовые награды 1.0 (по желанию)",
        "freebies_sub": "Отметьте источники, которые ещё не забрали — в расчёт добавится только валюта, подходящая для выбранного баннера.",
        "freebies": [
            {"id": "f_code", "label": "Промокод SILVERPALACE1214", "sub": "+1 600 Кристаллов реактора (10 круток · до 21 дек 2026, 23:59 UTC+8)", "crys": 1600, "j": 0, "s": 0},
            {"id": "f_open", "label": "Opening Sign In (вход в игру)", "sub": "+10 Выстрелов суждения (только лимитный персонаж)", "crys": 0, "j": 10, "s": 0},
            {"id": "f_fort", "label": "Fortnight of Deduction (14 дней)", "sub": "+10 Выстрелов суждения + 20 симуляции (+ бесплатная 5★ Синтия II)", "crys": 0, "j": 10, "s": 20},
            {"id": "f_grow", "label": "A Tale of Growth (прогресс)", "sub": "+1 200 Кристаллов реактора + 50 Выстрелов симуляции", "crys": 1200, "j": 0, "s": 50},
            {"id": "f_vest", "label": "Vestigia (сюжет и исследование)", "sub": "+1 400 Кристаллов реактора + 20 Выстрелов симуляции", "crys": 1400, "j": 0, "s": 20},
            {"id": "f_preg", "label": "Предрегистрация и соцсети", "sub": "+20 Выстрелов симуляции (+ бесплатная 4★ Корделия)", "crys": 0, "j": 0, "s": 20},
        ],
        "pity_l": "Текущий счётчик (уже откручено)",
        "crys_l": "Кристаллов реактора в наличии",
        "shot_l": "Доступные билеты (Выстрелы) для баннера",
        "k_need": "До жёсткого гаранта",
        "k_avail": "Всего доступно круток",
        "k_gap": "Осталось добрать",
        "k_crys": "Нужно Кристаллов реактора",
        "warn": "<strong>Главная ловушка старта 1.0:</strong> из обещанных <strong>146+ бесплатных круток</strong> ровно <strong>110 — это Выстрелы симуляции</strong> (только стандарт и баннер новичка). На лимитного персонажа (<strong>Золушка / Красная Роза</strong>) стартовые ивенты дают <strong>20 Выстрелов суждения + 4 200 Кристаллов реактора (26 круток) = 46 лимитных круток</strong> без учёта сюжета и исследования (ещё 600 кристаллов дают 30 уличных сейфов). Не тратьте Кристаллы реактора на стандартный баннер и баннер новичка.",
        "phase_h": "2. Расписание баннеров версии 1.0 и перенос гаранта",
        "phase_cards": [
            ("Фаза 1 активна: 14 дек 2026 — 4 янв 2027 (11:59:59 серверное время)",
             "<strong>Временный репертуар («The Ant’s Revenge»):</strong> лимитная 5★ <strong>Золушка (Cinderella / Ashley)</strong> (Ignis / Outlaw) и 4★ с повышенным шансом: <strong>Бентам, Аргос, Фирто</strong>. После баннера Золушка <em>не попадёт</em> в стандарт. <strong>Временный монолог:</strong> её сигнатурный 5★ мотив <strong>The Burning Stone Mystery</strong>.", False),
            ("Дальше по графику: Фаза 2 (4 января) и версия 1.1",
             "<strong>Фаза 2 (с 4 января 2027):</strong> лимитная 5★ <strong>Красная Роза (Red Rose)</strong> (баффер CRIT DMG) и её сигнатурный мотив. <strong>Версия 1.1:</strong> подтверждён дебют 5★ <strong>Бунзен (Bunsen, Gravitas)</strong>. Счётчик 100 круток Временного репертуара переносится между Золушкой, Красной Розой и Бунзен; счётчик мотивов (80) переносится отдельно.", True),
            ("Баннер новичка «Поднимается занавес» (пул из 5 героев)",
             "Внутри пять стандартных 5★: <strong>Рекс, Грация, Тинсли, Синтия II и Моргана</strong>. Крутится только десятками за <strong>8 Выстрелов симуляции</strong> (скидка 20%, максимум 40 билетов за 50 круток), затем закрывается навсегда. Поскольку <strong>Синтия II</strong> уже выдаётся бесплатно за вход, тратьте сюда только бесплатные Выстрелы симуляции.", True),
            ("Реролл в Silver Palace (гостевого входа нет)",
             "Игра требует полноценную учётную запись (гостевого режима нет). До открытия гачи Revelations уходит около <strong>25–30 минут</strong> вступительного сюжета, поэтому для каждого реролла нужна отдельная почта. Большинству игроков выгоднее оставить первый аккаунт с бесплатной 5★ <strong>Синтией II</strong> и гарантом новичка.", False),
        ],
        "tbl_h": "3. Сводная таблица всех 5 баннеров Silver Palace 1.0",
        "th": ["Баннер", "Валюта", "Жёсткий гарант", "Макс. кристаллов", "Правила 50/50 и переноса"],
        "rows": [
            ("Временный репертуар", "Выстрелы суждения", "100 круток", "16 000", "0,4% лимит / 1,4% итог 5★. Проигрыш 50/50 НЕ сбрасывает счётчик 100; переносится на следующий лимитный баннер."),
            ("Временный монолог", "Выстрелы дедукции", "80 круток", "12 800", "0,8% любой 5★ / 0,4% лимит (1,5% итог). Проигрыш 50/50 сохраняет прогресс до 80; переносится отдельно."),
            ("Стандарт «За кулисами»", "Выстрелы симуляции", "80 круток", "12 800", "Постоянный пул персонажей. Отдельный счётчик."),
            ("Стандарт «Скрытые страницы»", "Выстрелы симуляции", "80 круток", "12 800", "Постоянный пул мотивов. Отдельный счётчик."),
            ("Новичок «Поднимается занавес»", "Выстрелы симуляции", "50 круток (40 выстр.)", "экв. 6 400", "Скидка 20% (8 билетов за 10 круток). Закрывается после 50 круток, не переносится."),
        ],
        "code_h": "Стартовый промокод (действует до 21 декабря 2026)",
        "code_p": '<strong>7 активных промокодов (проверено 20 дек 2026):</strong> введите <code>SILVERPALACE1214</code> до <strong>21 декабря 2026, 23:59 UTC+8</strong> ради <strong>1 600 Кристаллов реактора</strong> (10 круток), 30 000 унций и Everburning Chainsword <button type="button" class="sp-copy" onclick="navigator.clipboard&amp;&amp;navigator.clipboard.writeText(\'SILVERPALACE1214\');this.textContent=\'Скопировано!\'">Копировать SILVERPALACE1214</button>. Ещё 6 кодов на ресурсы (по 20 000 унций + книги опыта и закладки): <code>JPOOH</code>, <code>SP1214</code>, <code>SP777</code>, <code>SP888</code>, <code>SILVERGIFT</code> и <code>SILVERPALACESPB</code>. Также заберите на почте <strong>подарок за 11 млн загрузок</strong> (20 Выстрелов суждения + 10 Выстрелов дедукции за 15–17 декабря). Письмо от 19 декабря также выслало компенсацию за баг гаранта (по 10 Выстрелов суждения, дедукции и симуляции) плюс 5★ Assistant Résumé Folder и 5★ Mysteries of the Unwitting.',
        "src_h": "Проверенные источники данных",
        "src_li": (
            '<li>Официальные уведомления Elementa Games о баннерах релиза 1.0 (12–14 дек 2026) — гаранты 100/80, шансы 0,4%/1,4%/1,5% и перенос.</li>'
            '<li><a href="https://dotgg.gg/silver-palace/silver-palace-a-letter-from-silver-studio/" target="_blank" rel="noopener noreferrer">Письмо Silver Studio</a> (19 дек 2026) — софт-пити лимитного персонажа с 66-й крутки до 30% на 99-й; жёсткий гарант остаётся 100 / 80. Исправление бага счётчика и компенсация почтой.</li>'
            '<li>Prydwen Silver Palace Banners (12 дек 2026) — сроки Фазы 1 (Золушка, 14 дек — 4 янв) и пул баннера новичка.</li>'
            '<li>Showgamer RU («Гарант в Silver Palace», 14 дек 2026) и разбор 146 стартовых круток TOPUPlive / LDShop.</li>'
        ),
        "more_h": "Другие инструменты Silver Palace",
        "more_1_t": "Все 36 кодов сейфов (+600 бесплатных кристаллов) →",
        "more_1_p": "Быстрый поиск всех 36 Ящиков испытателя, канализации и квестовых сейфов для фарма Кристаллов реактора.",
        "more_2_t": "Раздел Silver Palace →",
        "more_2_p": "Все инструменты BuffForge для Silver Palace на одной странице.",
        "faq_h": "4. Частые вопросы о гаче и гаранте",
        "faq": [
            ("Есть ли опубликованный софт-пити?",
             "Да. В письме Silver Studio от 19 декабря 2026 Elementa пишет, что правила действуют с запуска: начиная с 66-й крутки каждого цикла Временного репертуара базовый шанс текущего лимитного 5★ растёт с каждой круткой и достигает 30% на 99-й. Жёсткий гарант остаётся 100 на лимитного персонажа и 80 на мотив и стандарт. Этот калькулятор по-прежнему считает худший случай жёсткого гаранта. В том же письме исправили баг, из-за которого счётчик лимитного гаранта в некоторых случаях ставился на 90 / 70, и с 19 декабря начали рассылать компенсацию почтой."),
            ("Сбрасывается ли счётчик 100 круток при проигрыше 50/50?",
             "Нет. Выпадение стандартного 5★ не сбрасывает прогресс к целевому лимитному герою или мотиву — счётчик обнуляется только при получении эксклюзивного 5★."),
            ("Можно ли крутить Золушку за Выстрелы симуляции?",
             "Нет. Выстрелы симуляции работают только в стандартных баннерах и баннере новичка. Для Временного репертуара нужны Выстрелы суждения или Кристаллы реактора (160 за крутку)."),
            ("Как забрать бесплатную 5★ Синтию II?",
             "Через стартовый ивент входа Fortnight of Deduction — вы получите саму 5★ Синтию II, её сигнатурный 5★ мотив The Daydream Mystery, 10 Выстрелов суждения и 20 Выстрелов симуляции."),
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
    freebies_html = "".join(
        f'<label class="sp-fitem"><input type="checkbox" data-fb="{f["id"]}">'
        f'<span><strong>{f["label"]}</strong><small>{f["sub"]}</small></span></label>'
        for f in c["freebies"]
    )
    cards_html = "".join(
        f'<div class="sp-card{" teal" if is_teal else ""}"><h3>{h}</h3><p>{p}</p></div>'
        for h, p, is_teal in c["phase_cards"]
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

  <div class="sp-freebies">
    <h3>{c["freebies_h"]}</h3>
    <p class="sub">{c["freebies_sub"]}</p>
    <div class="sp-fgrid">{freebies_html}</div>
  </div>
  <div class="sp-warn">{c["warn"]}</div>
</section>

<section class="sp-sec">
  <h2>{c["phase_h"]}</h2>
  <div class="sp-cards">{cards_html}</div>
  <h3>{c["code_h"]}</h3>
  <p>{c["code_p"]}</p>
</section>

<section class="sp-sec">
  <h2>{c["tbl_h"]}</h2>
  <div class="sp-tbl-wrap"><table class="sp-tbl"><thead><tr>{th_html}</tr></thead><tbody>{rows_html}</tbody></table></div>
  <div class="sp-src"><strong>{c["src_h"]}</strong><ul>{c["src_li"]}</ul></div>
  <h3>{c["more_h"]}</h3>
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
    freebies_json = json.dumps(c["freebies"], ensure_ascii=False)
    js_json = json.dumps(c["js"], ensure_ascii=False)
    tail = f"""<script>
(function(){{
  var B={banners_json};
  var F={freebies_json};
  var T={js_json};
  var KEY='bf_sp_pity_v2_{lang}';
  var curId='lim_char';
  var fState={{}};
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
      if(s.fb && typeof s.fb==='object') fState=s.fb;
    }}
  }}catch(e){{}}

  document.querySelectorAll('[data-fb]').forEach(function(cb){{
    var id=cb.getAttribute('data-fb');
    cb.checked=!!fState[id];
    cb.addEventListener('change',function(){{
      if(cb.checked) fState[id]=1; else delete fState[id];
      render();
    }});
  }});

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

    var bonusCrys=0, bonusShots=0;
    F.forEach(function(it){{
      if(!fState[it.id]) return;
      bonusCrys+=it.crys;
      if(b.id==='lim_char') bonusShots+=it.j;
      if(b.id==='std_char'||b.id==='std_mot'||b.id==='debut') bonusShots+=it.s;
    }});

    var totalCrys=cr+bonusCrys;
    var totalShots=sh+bonusShots;
    var need=Math.max(0,b.max-p);
    var fromCrys=Math.floor(totalCrys/b.cost);
    var availPulls=(b.id==='debut')?Math.floor(totalShots*1.25)+fromCrys:(totalShots+fromCrys);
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
    document.getElementById('sp-avail-sub').textContent=T.shots_from.replace('{{s}}',totalShots).replace('{{c}}',fromCrys);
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

    try{{localStorage.setItem(KEY,JSON.stringify({{b:b.id,p:p,c:cr,sh:sh,fb:fState}}));}}catch(e){{}}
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
            "datePublished": "2026-12-16", "dateModified": "2026-12-20",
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
# TOOL 2: Safe Codes Finder (All 36 Codes + Walkthrough & Logic Breakdown)
# ---------------------------------------------------------------------------
SAFE_COPY = {
    "en": {
        "title": "Silver Palace Safe Codes (All 36 Locations) | BuffForge",
        "desc": "All 36 Silver Palace safe codes by district (Morgue Street, Four Crowns Street, Dayfair Way, Sewers, Quest & Note safes) with 1-click copy, traversal requirements, riddle solutions, and local exploration checklist.",
        "crumb": "Safe Codes Finder (All 36)",
        "pill1": "ALL 36 SAFE CODES · VERIFIED 1.0",
        "pill2": "Updated Dec 16, 2026",
        "cap": "Official Silvernia & Detective artwork · Elementa Games",
        "h1": "Silver Palace Safe Codes Finder: All 36 Locations &amp; Solutions",
        "lede": "Every <strong>Challenger's Lockbox</strong>, <strong>Toroid Spine Sewer safe</strong>, <strong>unmarked Quest safe</strong>, and <strong>City Note code</strong> in Silver Palace 1.0. Each map lockbox pays <strong>20 Reactor Crystals</strong> + district exploration % (<strong>600 Crystals</strong> across 30 map lockboxes). Copy any 4-digit code in one click and save your progress locally.",
        "stats": [
            ("Total Verified Codes", "36"),
            ("Map Lockboxes", "30 (600 Crystals)"),
            ("Unmarked / Notes", "4 Quest + 2 Notes"),
            ("Mount Required", "4 Safes"),
        ],
        "req_labels": {
            "mount": "Flying Mount / Zipline",
            "combat": "Combat Waves / Guards",
            "window": "Open Window Entry",
            "quest": "Unmarked Quest",
            "note": "City Note",
        },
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
        "search_ph": "Search by district, code (e.g. 0004), or clue (vase, clock, stew, sewer)...",
        "hide_done": "Hide opened",
        "prog_l": "Exploration progress",
        "copy": "Copy",
        "copied": "Copied!",
        "opened": "Opened",
        "empty": "No safes match your filter. Clear the search or uncheck 'Hide opened'.",
        "dist_h": "District Summary &amp; Traversal Prerequisites",
        "dist_th": ["Area / Category", "Safes", "Key Quarters", "Requirements &amp; Tips"],
        "dist_rows": [
            ("Morgue Street", "7", "Bridgehead (3), Felix (1), Meadow (2), Riverside (1)", "Bridgehead #3 (2468) requires the flying mount Silverium Pegasus."),
            ("Four Crowns Street", "12", "Toroid Spine (4), Boutique (2), First Crown (2), Sentinel (2), Finance (1), UMI (1)", "Boutique #9 (0004) &amp; First Crown #11 (2468) enter via open windows; Toroid Spine #15/#17/#18 use mount/grapple/zipline."),
            ("Dayfair Way", "7", "North Church (4), South Church (3)", "All 7 are street/interior lockboxes around Cathedral of Illumination and Experimentum Albi."),
            ("Toroid Spine Sewers (Floor 1)", "4", "Under Toroid Spine Quarter", "Heavy enemy waves guarding all 4 safes; activate the northeast sewer fast-travel pin before taking the two ziplines."),
            ("Quest Safes &amp; City Notes", "6", "Bridgehead, Finance, UMI, South Church + 2 Notes", "No Challenger's Lockbox marker on the map; triggered during Joint Patrol, Special Response, or story quests."),
        ],
        "riddle_h": "Step-by-Step Solutions for the Hardest Safe Riddles",
        "riddles": [
            ("5280 — South Toroid Spine (Mastermind Deduction)",
             "The note locks the last digit to <code>0</code> (XXX0). From <code>739</code> (all wrong), eliminate 7, 3, 9. Comparing <code>498</code> (one digit right in place) and <code>412</code> (one right out of place) eliminates 4, locking <code>8</code> into the 3rd slot. From <code>854</code> (two digits right, both out of place), 5 and 8 are right → 5 goes 1st, 2 from <code>412</code> goes 2nd → <strong>5280</strong>.", False),
            ("2026 — Meadow Quarter House (Sum &amp; Difference)",
             "The note gives 23 &amp; 7 = <code>3016</code> (23+7=30, 23−7=16), 26 &amp; 15 = <code>4111</code> (41 and 11), and 53 &amp; 52 = <code>1051</code> (105 and 1). Applying the same rule to 104 &amp; 98 gives <code>104+98 = 202</code> and <code>104−98 = 6</code> → <strong>2026</strong>.", True),
            ("3748 — North Church Storage (Order Log Math)",
             "10 items total including 7 emergency lights → <code>10 − 7 = 3</code> tool kits, <code>7</code> lights, <code>3 + 1 = 4</code> tins of food, and <code>4 × 2 = 8</code> Backup Reactors → <strong>3748</strong>.", True),
            ("2193 — Sentinel Bar (4-Digit Equation)",
             "Four digits sum to 15 where the 1st is double the 2nd (<code>2, 1</code>) and the 3rd is triple the 4th (<code>9, 3</code>). Check: <code>2 + 1 + 9 + 3 = 15</code> → <strong>2193</strong>.", False),
        ],
        "rules_h": "Core Safe Rules (Leading Zeros, Dates &amp; Duplicate Codes)",
        "rules_ul": (
            "<li><strong>Leading zeros are required:</strong> Counts under 10 must be padded with zeros — 4 flower vases in Boutique is <code>0004</code>, and 9 display cases in First Crown is <code>0009</code>.</li>"
            "<li><strong>Date clues always use MMDD:</strong> Month first, then day — October 25 → <code>1025</code>, November 20 → <code>1120</code>, June 17 → <code>0617</code>.</li>"
            "<li><strong>One code opens two safes:</strong> <code>2468</code> unlocks both <strong>Bridgehead #3</strong> and <strong>First Crown #11</strong>.</li>"
            "<li><strong>Safe Codes ≠ Redeem Codes:</strong> These 4-digit codes unlock physical safes in Silvernia. Promo codes (like <code>SILVERPALACE1214</code> for 1,600 Reactor Crystals) are redeemed in account settings.</li>"
        ),
        "src_h": "Verified Data Sources",
        "src_li": (
            '<li>Silver Palace Meta — All 36 Safe Codes &amp; District Tables (Dec 15, 2026).</li>'
            '<li>Trashexpert RU — Bridgehead, First Crown, Boutique &amp; Central Toroid Safe Walkthroughs (Dec 14–15, 2026).</li>'
            '<li>Sportskeeda &amp; GameRant — All Silver Palace Safe Codes &amp; Mini Enigma Locations (Dec 15, 2026).</li>'
        ),
        "more_h": "More Silver Palace Tools",
        "more_1_t": "Gacha &amp; Pity Calculator (100 / 80 Hard Pity) →",
        "more_1_p": "Add your safe-farming Reactor Crystals and calculate exact pulls needed for Cinderella or Red Rose.",
        "more_2_t": "Silver Palace Hub →",
        "more_2_p": "All BuffForge Silver Palace tools and launch notes in one place.",
        "faq_h": "Safe Codes FAQ",
        "faq": [
            ("How many Reactor Crystals do you get from opening safes?",
             "Each street or sewer Challenger's Lockbox (Mini Enigma) rewards 20 Reactor Crystals plus district exploration progress — clearing all 30 map lockboxes yields roughly 600 Reactor Crystals."),
            ("What is the flower vase safe code in Boutique?",
             "0004 — enter through the open window north of River Constabulary, count the four flower vases, and pad with leading zeros."),
            ("Why can't I reach Bridgehead Safe #3 (2468) or Toroid Spine #15/#18?",
             "Those upper-level rooms have no stairs and require your flying mount (Silverium Pegasus, unlocked through main story progression) or rooftop grapple/zipline access."),
            ("Why aren't Quest Safes #31–#34 shown on the city map?",
             "They belong to combat encounters (like Bridgehead Joint Patrol 9527 and Finance Special Response 8471) or side quests rather than standard Mini Enigma lockboxes, so no map pin appears."),
        ],
    },
    "ru": {
        "title": "Все 36 кодов сейфов Silver Palace по районам | BuffForge",
        "desc": "Полная база всех 36 кодов сейфов (Ящиков испытателя) в Silver Palace 1.0: Улица Морга, Четыре короны, Dayfair Way, канализация и квесты. Копирование в 1 клик, требования по доступу и разбор сложных загадок.",
        "crumb": "Коды сейфов (все 36)",
        "pill1": "ВСЕ 36 КОДОВ СЕЙФОВ · РЕЛИЗ 1.0",
        "pill2": "Обновлено 16 дек 2026",
        "cap": "Официальный арт Сильвернии · Elementa Games",
        "h1": "Все 36 кодов сейфов в Silver Palace: районы, доступ и разбор загадок",
        "lede": "Полная база всех <strong>Ящиков испытателя</strong>, <strong>сейфов в канализации Центрального тороида</strong>, <strong>квестовых сейфов</strong> и <strong>кодов из записок</strong>. Каждый уличный сейф даёт <strong>20 Кристаллов реактора</strong> и процент исследования района (<strong>600 кристаллов</strong> за 30 сейфов на карте). Копируйте код в 1 клик и отмечайте открытые.",
        "stats": [
            ("Всего проверено кодов", "36"),
            ("На карте (Ящики)", "30 (600 кристаллов)"),
            ("Без метки / записки", "4 квеста + 2 записки"),
            ("Нужен летающий маунт", "4 сейфа"),
        ],
        "req_labels": {
            "mount": "Летающий маунт / трос",
            "combat": "Волны врагов / охрана",
            "window": "Вход через окно",
            "quest": "Квестовый (без метки)",
            "note": "Городская записка",
        },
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
        "search_ph": "Поиск по району, коду (напр. 0004) или подсказке (вазы, часы, рагу, канализация)...",
        "hide_done": "Скрыть открытые",
        "prog_l": "Прогресс исследования",
        "copy": "Копировать",
        "copied": "Скопировано!",
        "opened": "Открыт",
        "empty": "По вашему фильтру сейфов не найдено. Очистите поиск или снимите галочку «Скрыть открытые».",
        "dist_h": "Сводка по районам и требования для доступа",
        "dist_th": ["Район / категория", "Сейфов", "Кварталы", "Особенности и требования"],
        "dist_rows": [
            ("Улица Морга", "7", "Предмостие (3), Феликс (1), Луговой (2), Набережная (1)", "Для сейфа №3 в Предмостии (2468) нужен летающий маунт Silverium Pegasus."),
            ("Улица Четырёх корон", "12", "Центральный тороид (4), Бутик (2), Первая корона (2), Стражи (2), Финансы (1), UMI (1)", "В Бутике (0004) и Первой короне (2468) вход через открытые окна; в Тороиде №15/17/18 нужен маунт, крюк или трос."),
            ("Dayfair Way", "7", "Северный церковный (4), Южный церковный (3)", "Все 7 — Ящики испытателя рядом с Собором Озарения и Experimentum Albi."),
            ("Канализация (1 этаж)", "4", "Под Центральным тороидом", "Все 4 сейфа охраняются волнами врагов; активируйте точку быстрого перемещения на северо-востоке перед тросами."),
            ("Квестовые и записки", "6", "Предмостие, Финансы, UMI, Юж. церковный + 2 записки", "Не отмечаются как «Малая загадка» на карте — встречаются в боевых событиях (Joint Patrol, Special Response) и квестах."),
        ],
        "riddle_h": "Пошаговый разбор самых сложных загадок сейфов",
        "riddles": [
            ("5280 — Юг Центрального тороида (логика «Быки и коровы»)",
             "В записке последняя цифра зафиксирована как <code>0</code> (XXX0). Из <code>739</code> (все неверны) сразу убираем 7, 3, 9. Сравнение <code>498</code> (1 на месте) и <code>412</code> (1 не на месте) исключает 4, закрепляя <code>8</code> на 3-м месте. Из <code>854</code> (2 верны, обе не на месте) получаем 5 на 1-м месте, а 2 из <code>412</code> — на 2-м → <strong>5280</strong>.", False),
            ("2026 — Дом в Луговом квартале (сумма и разность)",
             "В записке даны примеры: 23 и 7 → <code>3016</code> (23+7=30, 23−7=16), 26 и 15 → <code>4111</code>. Для пары 104 и 98 считаем <code>104+98 = 202</code> и <code>104−98 = 6</code> → <strong>2026</strong>.", True),
            ("3748 — Кладовая в Северном церковном квартале (накладная)",
             "Из 10 наборов 7 составляют фонари → <code>10 − 7 = 3</code> набора инструментов, <code>7</code> фонарей, <code>3 + 1 = 4</code> банки еды и <code>4 × 2 = 8</code> резервных реакторов → <strong>3748</strong>.", True),
            ("2193 — Бар в Квартале Стражей (уравнение на 4 цифры)",
             "Сумма четырёх цифр равна 15, причём 1-я вдвое больше 2-й (<code>2, 1</code>), а 3-я втрое больше 4-й (<code>9, 3</code>). Проверка: <code>2 + 1 + 9 + 3 = 15</code> → <strong>2193</strong>.", False),
        ],
        "rules_h": "Главные правила замков в Silver Palace",
        "rules_ul": (
            "<li><strong>Ведущие нули обязательны:</strong> если в ответе число меньше 10 (4 вазы в Бутике или 9 витрин в Первой короне), вводите нули спереди → <code>0004</code> и <code>0009</code>.</li>"
            "<li><strong>Даты всегда в формате ММДД:</strong> сначала месяц, затем день — 25 октября → <code>1025</code>, 20 ноября → <code>1120</code>, 17 июня → <code>0617</code>.</li>"
            "<li><strong>Один код подходит к двум сейфам:</strong> комбинация <code>2468</code> открывает сейф №3 в <strong>Предмостии</strong> и сейф №11 в <strong>Первой короне</strong>.</li>"
            "<li><strong>Коды сейфов ≠ промокоды:</strong> эти 4 цифры вводятся на замках в мире игры. Промокоды (например, <code>SILVERPALACE1214</code> на 1 600 кристаллов) вводятся в настройках аккаунта.</li>"
        ),
        "src_h": "Проверенные источники данных",
        "src_li": (
            '<li>Silver Palace Meta — полная база всех 36 кодов сейфов по районам (15 дек 2026).</li>'
            '<li>Trashexpert RU — русскоязычные гайды по сейфам Предмостия, Первой короны, Бутика и Центрального тороида (14–15 дек 2026).</li>'
            '<li>Sportskeeda и GameRant — сводка кодов и расположения Ящиков испытателя (15 дек 2026).</li>'
        ),
        "more_h": "Другие инструменты Silver Palace",
        "more_1_t": "Калькулятор гаранта и круток (100 / 80 гарант) →",
        "more_1_p": "Добавьте собранные с сейфов Кристаллы реактора и рассчитайте остаток до Золушки или Красной Розы.",
        "more_2_t": "Раздел Silver Palace →",
        "more_2_p": "Все инструменты BuffForge для Silver Palace на одной странице.",
        "faq_h": "Частые вопросы о сейфах",
        "faq": [
            ("Сколько Кристаллов реактора дают за открытие сейфов?",
             "Каждый уличный или канализационный Ящик испытателя (малая загадка) приносит 20 Кристаллов реактора и повышает процент исследования района — за 30 сейфов на карте набирается около 600 кристаллов."),
            ("Какой код от сейфа с вазами в Бутике?",
             "0004 — заберитесь через открытое окно к северу от River Constabulary, в комнате 4 вазы с цветами (вводится с ведущими нулями)."),
            ("Почему нельзя дойти пешком до сейфа №3 в Предмостии (2468) и №15/18 в Тороиде?",
             "К этим комнатам на верхних этажах нет лестниц — нужен летающий маунт Silverium Pegasus (открывается по сюжету), крюк-кошка с соседней крыши или трос."),
            ("Почему квестовых сейфов №31–34 нет на карте?",
             "Они относятся к боевым событиям (например, спасение гражданского в Предмостии 9527 и Special Response 8471) или заданиям, а не к обычным малым загадкам, поэтому меток на карте нет."),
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

    stats_html = "".join(
        f'<div class="sp-stat"><span>{lbl}</span><strong>{val}</strong></div>'
        for lbl, val in c["stats"]
    )
    cats_html = "".join(
        f'<button type="button" class="sp-tab{" active" if i == 0 else ""}" data-cat="{cid}">{lbl}</button>'
        for i, (cid, lbl) in enumerate(c["cats"])
    )
    dist_th = "".join(f"<th>{h}</th>" for h in c["dist_th"])
    dist_rows = "".join(
        "<tr>" + "".join(f"<td>{'<strong>' + v + '</strong>' if idx == 0 else v}</td>" for idx, v in enumerate(r)) + "</tr>"
        for r in c["dist_rows"]
    )
    riddles_html = "".join(
        f'<div class="sp-card{" teal" if is_teal else ""}"><h3>{h}</h3><p>{p}</p></div>'
        for h, p, is_teal in c["riddles"]
    )
    faq_html = "".join(
        f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(c["faq"])
    )

    items_data = []
    for num, cat, q_en, q_ru, code, req, clue_en, clue_ru in SAFES:
        items_data.append({
            "n": num,
            "cat": cat,
            "catLabel": c["cat_names"][cat],
            "q": q_en if lang == "en" else q_ru,
            "qAlt": q_ru if lang == "en" else q_en,
            "code": code,
            "req": req,
            "clue": clue_en if lang == "en" else clue_ru,
        })

    static_cards = []
    for it in items_data:
        req_badge = ""
        if it["req"] != "none":
            rcls = " combat" if it["req"] == "combat" else (" window" if it["req"] == "window" else "")
            req_badge = f'<span class="sp-req{rcls}">{c["req_labels"][it["req"]]}</span>'
        static_cards.append(
            f'<article class="sp-safe" data-n="{it["n"]}" data-cat="{it["cat"]}">'
            f'<div class="sp-safe-top">'
            f'<div class="sp-safe-meta"><span class="sp-safe-num">#{it["n"]}</span><span class="sp-safe-q">{it["q"]}</span></div>'
            f'<div class="sp-safe-code-wrap"><span class="sp-code">{it["code"]}</span>'
            f'<button type="button" class="sp-copy" data-code="{it["code"]}">{c["copy"]}</button></div>'
            f'</div>'
            f'<p class="sp-safe-clue">{it["clue"]}</p>'
            f'<div class="sp-safe-foot"><span>{it["catLabel"]} {req_badge}</span>'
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

<div class="sp-stats-strip">{stats_html}</div>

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
  <h2>{c["dist_h"]}</h2>
  <div class="sp-tbl-wrap"><table class="sp-tbl"><thead><tr>{dist_th}</tr></thead><tbody>{dist_rows}</tbody></table></div>
  <h2>{c["riddle_h"]}</h2>
  <div class="sp-cards">{riddles_html}</div>
</section>

<section class="sp-sec">
  <h2>{c["rules_h"]}</h2>
  <ul>{c["rules_ul"]}</ul>
  <div class="sp-src"><strong>{c["src_h"]}</strong><ul>{c["src_li"]}</ul></div>
  <h3>{c["more_h"]}</h3>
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
    print("build_silver_palace enriched done")


if __name__ == "__main__":
    main()
