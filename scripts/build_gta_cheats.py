#!/usr/bin/env python3
"""GTA 6 Cheats Interactive Lookup & Unlock Tracker (EN + RU).

Run: cd <repo root> && python3 scripts/build_gta_cheats.py
Source verified 29 Nov 2026: IGN GTA 6 Cheats Guide (updated 27 Nov 2026,
https://www.ign.com/wikis/gta-6/Cheats). Only confirmed D-pad button
sequences are displayed as codes; unconfirmed codes are honestly marked
as pending confirmation while showing their verified unlock challenges.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import (BASE, breadcrumb_jsonld, crumbs_html, page)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IGN_URL = "https://www.ign.com/wikis/gta-6/Cheats"

# (id, category, en_name, ru_name, en_effect, ru_effect, seq_list_or_None, en_unlock, ru_unlock)
# seq tokens: U, D, L, R (D-pad Up, Down, Left, Right)
CHEATS = [
    # Player (10)
    ("cash-250k", "player", "$250,000 Cash", "$250,000 наличными",
     "Instantly adds $250,000 to your balance.", "Мгновенно добавляет $250 000 на счёт.",
     ["U", "R", "D", "L", "U", "L", "D", "R"],
     "Make $250,000 from fenced goods.", "Заработайте $250 000 на сбыте краденого."),
    ("unlimited-focus", "player", "Unlimited Focus", "Бесконечный фокус",
     "Focus meter never runs out.", "Шкала фокуса не расходуется.",
     ["D", "U", "U", "D", "U", "D", "U", "D", "U", "R"],
     "Get 100 headshot kills on enemies.", "Совершите 100 убийств выстрелом в голову."),
    ("body-armor", "player", "Body Armor", "Бронежилет",
     "Adds body armor to your loadout.", "Добавляет бронежилет в снаряжение.",
     ["D", "U", "L", "U", "U", "U", "U", "U", "D", "D"],
     "Complete 100 workouts.", "Выполните 100 тренировок."),
    ("drunk", "player", "Drunk Mode", "Опьянение",
     "Instantly makes you and your partner drunk.", "Мгновенно делает вас и напарника пьяными.",
     ["U", "L", "R", "U", "U", "L", "R", "U", "L", "R"],
     "Spend $2,500 on alcohol.", "Потратьте $2 500 на алкоголь."),
    ("raise-heat", "player", "Raise Heat Level", "Повысить уровень улик (Heat)",
     "Raises your Heat level across the map.", "Повышает уровень улик по всей карте.",
     ["L", "D", "R", "D", "U", "D", "U"],
     "Lose a 3-star wanted level 25 times.", "Скройтесь от 3 звёзд розыска 25 раз."),
    ("raise-wanted", "player", "Raise Wanted Level", "Повысить уровень розыска",
     "Raises your wanted level across the map.", "Повышает текущий уровень розыска.",
     None,
     "Lose a 3-star wanted level 50 times.", "Скройтесь от 3 звёзд розыска 50 раз."),
    ("no-fall", "player", "No Fall Damage", "Без урона от падения",
     "Makes you immune to fall damage.", "Полный иммунитет к урону от падения.",
     None,
     "Survive a freefall from 40 feet 20 times.", "Выживите после падения с 40 футов 20 раз."),
    ("parachute", "player", "Parachute", "Парашют",
     "Adds a parachute to your loadout.", "Добавляет парашют в инвентарь.",
     None,
     "Complete 50 skydives or BASE jumps from 300+ feet.", "Совершите 50 прыжков с парашютом с высоты 300+ футов."),
    ("repair-vehicle", "player", "Repair Vehicle", "Починить транспорт",
     "Fully repairs your current vehicle.", "Полностью ремонтирует текущий транспорт.",
     None,
     "Get 1st place in 10 races at Gellhorn Raceway, Thrillbilly Mud Club, and Boone Speedway.",
     "Займите 1-е место в 10 гонках на Gellhorn Raceway, Thrillbilly Mud Club и Boone Speedway."),
    ("unlimited-nitrous", "player", "Unlimited Nitrous & Fuel", "Бесконечный нитро и топливо",
     "Nitrous and fuel never run out on vehicles.", "Нитро и топливо в транспорте не заканчиваются.",
     None,
     "Complete 50 stunt jumps.", "Выполните 50 каскадёрских прыжков."),

    # Combat (11)
    ("infinite-ammo", "combat", "Infinite Ammo", "Бесконечные патроны",
     "Ammo never runs out.", "Боезапас никогда не заканчивается.",
     ["D", "U", "R", "D", "L", "L", "U", "D", "D", "D"],
     "Win 25 silver medals or higher at shooting ranges.", "Выиграйте 25 серебряных медалей (или выше) в тире."),
    ("max-ammo", "combat", "Max Ammo", "Максимум патронов",
     "Fills all ammo to maximum.", "Полностью восполняет весь боезапас.",
     ["D", "U", "R", "D", "L", "L", "U", "U", "D", "L"],
     "Win 25 bronze medals or higher at shooting ranges.", "Выиграйте 25 бронзовых медалей (или выше) в тире."),
    ("all-explosives", "combat", "All Explosive Weapons", "Всё взрывное оружие",
     "Adds all explosive weapons with full ammo.", "Выдаёт всё взрывное оружие с полным боезапасом.",
     ["R", "U", "L", "U", "R", "U", "L", "U", "L"],
     "Throw 100 grenades.", "Бросьте 100 гранат."),
    ("explosive-shotgun", "combat", "Explosive Shotgun", "Разрывной дробовик",
     "Adds a Mason & Keen Shortstraw firing explosive shells.", "Выдаёт Mason & Keen Shortstraw с разрывными патронами.",
     ["D", "U", "R", "D", "L", "D", "U", "R", "D", "L"],
     "Hit 100 enemies with explosive damage.", "Нанесите урон взрывами 100 врагам."),
    ("hauners-hat", "combat", "Hauners H-AT Launcher", "Гранатомёт Hauners H-AT",
     "Adds a Hauners H-AT to your loadout.", "Добавляет Hauners H-AT в снаряжение.",
     ["R", "U", "L", "U", "R", "U", "L", "U", "U"],
     "Blow up 100 vehicles.", "Взорвите 100 транспортных средств."),
    ("attack-force", "combat", "Attack Force", "Ударная волна (оружие)",
     "Bullets and melee attacks launch targets on impact.", "Пули и удары ближнего боя отбрасывают врагов.",
     ["D", "U", "L", "L", "R", "D", "D", "U", "D"],
     "Kill or knock out 100 enemies with melee.", "Победите 100 врагов в ближнем бою."),
    ("vehicle-force", "combat", "Vehicle Force", "Таранный импульс (авто)",
     "Vehicle collisions launch targets away.", "Столкновения на транспорте сильно отбрасывают цели.",
     ["D", "U", "L", "L", "R", "D", "L", "U", "D"],
     "Kill 25 enemies with a vehicle.", "Устраните 25 врагов с помощью транспорта."),
    ("exploding-bottles", "combat", "Exploding Bottles", "Взрывающиеся бутылки",
     "All bottles explode when damaged.", "Все бутылки взрываются при попадании.",
     ["D", "U", "L", "L", "R", "D", "D", "U", "L"],
     "Throw 100 molotovs.", "Бросьте 100 коктейлей Молотова."),
    ("exploding-balls", "combat", "Exploding Sports Balls", "Взрывающиеся мячи",
     "Sports balls explode on impact.", "Спортивные мячи взрываются при ударе.",
     ["D", "U", "L", "L", "R", "D", "D", "U", "R"],
     "Hit 20 enemies with explosive damage.", "Нанесите урон взрывами 20 врагам."),
    ("no-reload", "combat", "No Reload", "Без перезарядки",
     "Infinite ammo with zero reloading needed.", "Бесконечные патроны без необходимости перезарядки.",
     None,
     "Win 25 gold medals or higher at shooting ranges.", "Выиграйте 25 золотых медалей в тире."),
    ("incendiary-ammo", "combat", "Incendiary Ammo", "Зажигательные патроны",
     "All ammo becomes incendiary.", "Все выстрелы поджигают цели.",
     None,
     "Burn 100 enemies with fire damage.", "Подожгите 100 врагов огнём."),

    # Environment (3)
    ("cycle-weather", "env", "Cycle Weather", "Смена погоды",
     "Cycles through weather conditions.", "Переключает погодные условия.",
     ["D", "R", "U", "D", "R", "U"],
     "Unlocked via Environment Cheat Challenge.", "Открывается через испытание окружения."),
    ("move-time", "env", "Move Time Forward", "Перемотать время вперёд",
     "Advances the current time of day.", "Переводит время суток вперёд.",
     None,
     "Find 10 collectible watches.", "Найдите 10 коллекционных часов."),
    ("pause-time", "env", "Pause Time of Day", "Остановить время суток",
     "Freezes the current time of day.", "Замораживает текущее время суток.",
     None,
     "Find 20 collectible watches.", "Найдите 20 коллекционных часов."),

    # Spawn Vehicles (21 — Maibatsu Boomazoom confirmed, 20 unlock challenges verified)
    ("boomazoom", "vehicle", "Spawn Maibatsu Boomazoom", "Призвать Maibatsu Boomazoom",
     "Spawns a Maibatsu Boomazoom.", "Призывает Maibatsu Boomazoom.",
     ["L", "U", "R", "D", "L", "L", "U", "L"],
     "Complete 5 shopping challenges.", "Выполните 5 испытаний покупок."),
    ("rhino-tank", "vehicle", "Spawn Hauners Rhino Tank", "Призвать танк Hauners Rhino",
     "Spawns a Hauners Rhino Tank.", "Призывает танк Hauners Rhino.",
     None, "Complete all survival challenges.", "Выполните все испытания выживания."),
    ("lazer-jet", "vehicle", "Spawn Hauners P-996 LAZER", "Призвать истребитель P-996 LAZER",
     "Spawns a Hauners P-996 LAZER fighter jet.", "Призывает истребитель Hauners P-996 LAZER.",
     None, "Complete all challenges.", "Выполните все испытания игры."),
    ("banshee", "vehicle", "Spawn Bravado Banshee", "Призвать Bravado Banshee",
     "Spawns a Bravado Banshee sports car.", "Призывает спорткар Bravado Banshee.",
     None, "Complete all combat challenges.", "Выполните все боевые испытания."),
    ("emerus", "vehicle", "Spawn Progen Emerus", "Призвать Progen Emerus",
     "Spawns a Progen Emerus supercar.", "Призывает суперкар Progen Emerus.",
     None, "Complete all vehicle challenges.", "Выполните все транспортные испытания."),
    ("thrax", "vehicle", "Spawn Truffade Thrax", "Призвать Truffade Thrax",
     "Spawns a Truffade Thrax supercar.", "Призывает суперкар Truffade Thrax.",
     None, "Complete all shopping challenges.", "Выполните все испытания покупок."),
    ("dominator-65", "vehicle", "Spawn '65 Vapid Dominator", "Призвать '65 Vapid Dominator",
     "Spawns a '65 Vapid Dominator muscle car.", "Призывает маслкар '65 Vapid Dominator.",
     None, "Complete all fitness challenges.", "Выполните все фитнес-испытания."),
    ("carbon-rs", "vehicle", "Spawn Nagasaki Carbon RS", "Призвать Nagasaki Carbon RS",
     "Spawns a Nagasaki Carbon RS motorcycle.", "Призывает мотоцикл Nagasaki Carbon RS.",
     None, "Complete all exploration challenges.", "Выполните все испытания исследования."),
    ("sea-sparrow", "vehicle", "Spawn Nagasaki Sea Sparrow", "Призвать Nagasaki Sea Sparrow",
     "Spawns a Nagasaki Sea Sparrow helicopter.", "Призывает вертолёт Nagasaki Sea Sparrow.",
     None, "Complete 5 exploration challenges.", "Выполните 5 испытаний исследования."),
    ("mallard", "vehicle", "Spawn Lapwing Mallard", "Призвать Lapwing Mallard",
     "Spawns a Lapwing Mallard stunt plane.", "Призывает трюковой самолёт Lapwing Mallard.",
     None, "Complete 5 vehicle challenges.", "Выполните 5 транспортных испытаний."),
    ("airboat-09", "vehicle", "Spawn Airboat 09", "Призвать Airboat 09",
     "Spawns an Airboat 09.", "Призывает аэролодку Airboat 09.",
     None, "Complete 5 survival challenges.", "Выполните 5 испытаний выживания."),
    ("speeder-700", "vehicle", "Spawn Speeder 700 GT", "Призвать Speeder 700 GT",
     "Spawns a Speeder 700 GT boat.", "Призывает катер Speeder 700 GT.",
     None, "Complete 5 combat challenges.", "Выполните 5 боевых испытаний."),
    ("sanchez", "vehicle", "Spawn Maibatsu Sanchez", "Призвать Maibatsu Sanchez",
     "Spawns a Maibatsu Sanchez dirt bike.", "Призывает кроссовый мотоцикл Maibatsu Sanchez.",
     None, "Complete 5 criminal challenges.", "Выполните 5 криминальных испытаний."),
    ("zombie-bobber", "vehicle", "Spawn Western Zombie Bobber", "Призвать Western Zombie Bobber",
     "Spawns a Western Zombie Bobber chopper.", "Призывает чоппер Western Zombie Bobber.",
     None, "Complete all criminal challenges.", "Выполните все криминальные испытания."),
    ("bmx", "vehicle", "Spawn Tuff BMX", "Призвать Tuff BMX",
     "Spawns a Tuff BMX bicycle.", "Призывает велосипед Tuff BMX.",
     None, "Complete 5 fitness challenges.", "Выполните 5 фитнес-испытания."),
    ("taxi", "vehicle", "Spawn Vapid Stanier G2 Taxi", "Призвать Vapid Stanier G2 Taxi",
     "Spawns a Vapid Stanier G2 Taxi.", "Призывает такси Vapid Stanier G2.",
     None, "Complete 5 sports challenges.", "Выполните 5 спортивных испытаний."),
    ("golfer", "vehicle", "Spawn Brimstone Golfer", "Призвать Brimstone Golfer",
     "Spawns a Brimstone Golfer cart.", "Призывает гольф-кар Brimstone Golfer.",
     None, "Complete all sports challenges.", "Выполните все спортивные испытания."),
    ("ambulance", "vehicle", "Spawn Interstate Ambulance", "Призвать Interstate Ambulance",
     "Spawns an Interstate Ambulance.", "Призывает скорую Interstate Ambulance.",
     None, "Discover the Interstate Ambulance in the Progress menu.", "Откройте Interstate Ambulance в меню Прогресса."),
    ("pumper", "vehicle", "Spawn MTL Pumper", "Призвать MTL Pumper",
     "Spawns an MTL Pumper fire truck.", "Призывает пожарную машину MTL Pumper.",
     None, "Discover the MTL Pumper in the Progress menu.", "Откройте MTL Pumper в меню Прогресса."),
    ("bulldozer", "vehicle", "Spawn HVY Bulldozer", "Призвать HVY Bulldozer",
     "Spawns an HVY Bulldozer.", "Призывает бульдозер HVY Bulldozer.",
     None, "Discover the HVY Bulldozer in the Progress menu.", "Откройте HVY Bulldozer в меню Прогресса."),
    ("flamingo", "vehicle", "Spawn Inflatable Flamingo", "Призвать надувного фламинго",
     "Spawns an Inflatable Flamingo.", "Призывает надувного фламинго.",
     None, "Destroy 50 cocaine flamingos.", "Уничтожьте 50 кокаиновых фламинго."),
]

COPY = {
    "en": {
        "title": "GTA 6 Cheat Codes Lookup & Unlock Tracker (PS5 & Xbox) — BuffForge",
        "desc": "Interactive GTA 6 cheat code lookup and Cheat Challenge unlock tracker for PS5 and Xbox. Visual D-pad sequences, confirmed codes filter, and local progress saving.",
        "h1": "GTA 6 Cheat Codes & Unlock Tracker",
        "lede": "Every verified GTA 6 cheat code and Cheat Challenge for PlayStation 5 and Xbox Series X|S. Filter by category, toggle confirmed D-pad codes, and tick off challenges as you unlock them in post-game.",
        "how_title": "How to enter GTA 6 cheat codes",
        "how_steps": "1) Beat the final story mission to unlock the post-game Cheats menu. 2) Complete a cheat's challenge to enable it. 3) Press <b>D-Pad Up</b> to open your phone, hold <b id=\"gc-hold\">L1 + R1</b>, then enter the D-pad sequence below.",
        "warn": "Important: GTA 6 has <strong>no Invincibility / Infinite Health cheat</strong> and <strong>no Lower Wanted Level cheat</strong>. Need to shake the cops? Use our <a href=\"/gta-6/wanted-evidence-helper/\">Wanted Level &amp; Evidence Helper</a>.",
        "ps5": "PS5 (L1 + R1)",
        "xbox": "Xbox (LB + RB)",
        "search_ph": "Search cheats or unlock challenges (e.g. $250,000, ammo, armor, tank)...",
        "all": "All",
        "player": "Player",
        "combat": "Combat",
        "vehicle": "Vehicles",
        "env": "Environment",
        "only_conf": "Confirmed codes only",
        "progress_lbl": "Unlocked challenges",
        "unlock_lbl": "How to unlock:",
        "pending": "Unlock challenge verified · D-pad code pending live confirmation",
        "confirmed": "Verified code",
        "source_h": "Source & verification",
        "source_p": f"Reviewed 29 Nov 2026 against <a href=\"{IGN_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">IGN's GTA 6 Cheats Guide (updated 27 Nov 2026)</a>. BuffForge never guesses unconfirmed button sequences — codes still being tested in post-game stay clearly marked as pending.",
    },
    "ru": {
        "title": "Чит-коды GTA 6 для PS5 и Xbox — интерактивный справочник и трекер | BuffForge",
        "desc": "Интерактивный справочник чит-кодов GTA 6 для PS5 и Xbox: визуальные комбинации крестовины (D-pad), условия разблокировки испытаний и локальный трекер прогресса.",
        "h1": "Чит-коды GTA 6 и трекер разблокировки",
        "lede": "Все подтверждённые чит-коды и испытания разблокировки GTA 6 для PlayStation 5 и Xbox Series X|S. Фильтруйте по категориям, оставляйте только проверенные комбинации и отмечайте открытые читы.",
        "how_title": "Как вводить чит-коды в GTA 6",
        "how_steps": "1) Пройдите финальную сюжетную миссию, чтобы открыть меню «Читы» в постгейме. 2) Выполните испытание нужного чита. 3) Нажмите <b>D-pad Вверх</b> (телефон), зажмите <b id=\"gc-hold\">L1 + R1</b> и введите комбинацию стрелок.",
        "warn": "Важно: в GTA 6 <strong>нет чита на бессмертие</strong> и <strong>нет чита на снятие розыска</strong>. Чтобы уйти от полиции, откройте <a href=\"/ru/gta-6/wanted-evidence-helper/\">Помощник по розыску и уликам</a>.",
        "ps5": "PS5 (L1 + R1)",
        "xbox": "Xbox (LB + RB)",
        "search_ph": "Поиск читов или условий (например: $250 000, патроны, броня, танк)...",
        "all": "Все",
        "player": "Игрок",
        "combat": "Бой",
        "vehicle": "Транспорт",
        "env": "Мир",
        "only_conf": "Только с подтверждённым кодом",
        "progress_lbl": "Открыто испытаний",
        "unlock_lbl": "Как открыть:",
        "pending": "Испытание подтверждено · комбинация D-pad проверяется",
        "confirmed": "Код подтверждён",
        "source_h": "Источник и проверка",
        "source_p": f"Проверено 29 ноября 2026 по <a href=\"{IGN_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">справочнику читов GTA 6 на IGN (обновлён 27 ноя 2026)</a>. Мы не выдумываем неподтверждённые комбинации — коды в процессе проверки явно помечены.",
    },
}

ARROW_MAP = {"U": ("↑", "Up"), "D": ("↓", "Down"), "L": ("←", "Left"), "R": ("→", "Right")}


def render_seq(seq):
    if not seq:
        return ""
    keys = "".join(
        f'<kbd class="gc-key gc-k-{k.lower()}" title="D-pad {ARROW_MAP[k][1]}">{ARROW_MAP[k][0]}</kbd>'
        for k in seq
    )
    return f'<div class="gc-seq" aria-label="D-pad sequence">{keys}</div>'


def build_lang(lang):
    c = COPY[lang]
    is_ru = (lang == "ru")
    canon = "/gta-6/cheats/" if not is_ru else "/ru/gta-6/cheats/"
    alt = {"en": "/gta-6/cheats/", "ru": "/ru/gta-6/cheats/"}
    hub_href = "/gta-6/" if not is_ru else "/ru/gta-6/"
    home_lbl = "Home" if not is_ru else "Главная"
    home_href = "/" if not is_ru else "/ru/"

    cards = []
    confirmed_count = sum(1 for ch in CHEATS if ch[6])
    for cid, cat, en_n, ru_n, en_e, ru_e, seq, en_u, ru_u in CHEATS:
        name = ru_n if is_ru else en_n
        eff = ru_e if is_ru else en_e
        unl = ru_u if is_ru else en_u
        has_code = "1" if seq else "0"
        code_html = render_seq(seq) if seq else f'<div class="gc-pending">{c["pending"]}</div>'
        badge_html = f'<span class="gc-badge ok">{c["confirmed"]}</span>' if seq else '<span class="gc-badge">Challenge</span>'
        q = f"{name} {eff} {unl} {cat}".lower().replace('"', "")
        cards.append(
            f'<article class="gc-card" data-id="{cid}" data-cat="{cat}" data-conf="{has_code}" data-q="{q}">'
            f'<div class="gc-card-top">'
            f'<label class="gc-chk"><input type="checkbox" data-unlock="{cid}"><span>{name}</span></label>'
            f'{badge_html}</div>'
            f'<p class="gc-eff">{eff}</p>'
            f'{code_html}'
            f'<p class="gc-unl"><strong>{c["unlock_lbl"]}</strong> {unl}</p>'
            f'</article>'
        )

    style_block = """<style>
.gc-wrap{max-width:1120px;margin:0 auto;padding:24px 20px 64px}
.gc-hero{background:#fff;border:1px solid #E2E8F0;border-top:3px solid #E11D48;border-radius:16px;padding:26px 28px;margin-bottom:20px;box-shadow:0 6px 20px rgba(15,23,42,.05)}
.gc-hero h1{margin:0 0 10px;font-size:clamp(1.75rem,3vw,2.35rem);line-height:1.15;color:#0F172A}
.gc-hero p.lede{margin:0 0 16px;font-size:15.5px;line-height:1.6;color:#334155}
.gc-how{background:#FFF1F2;border:1px solid rgba(225,29,72,.2);border-radius:12px;padding:14px 16px;font-size:14.5px;line-height:1.6;color:#1E293B;margin-bottom:12px}
.gc-warn{background:#FFFBEB;border:1px solid #FDE68A;border-radius:12px;padding:12px 16px;font-size:14.5px;line-height:1.55;color:#78350F}
.gc-warn a{color:#BE123C;font-weight:700}
.gc-bar{background:#fff;border:1px solid #E2E8F0;border-radius:14px;padding:16px 18px;margin-bottom:18px;display:flex;flex-direction:column;gap:12px}
.gc-bar-row{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.gc-seg{display:inline-flex;background:#F3F6FA;border:1px solid #E2E8F0;border-radius:10px;padding:3px;gap:3px}
.gc-seg button{appearance:none;border:0;background:transparent;color:#475569;font-family:inherit;font-size:13.5px;font-weight:700;padding:7px 13px;border-radius:8px;cursor:pointer}
.gc-seg button.active{background:#E11D48;color:#fff}
.gc-search{flex:1;min-width:220px;border:1.5px solid #CBD5E1;border-radius:10px;padding:9px 13px;font-size:16px;font-family:inherit;color:#0F172A;outline:none}
.gc-search:focus{border-color:#E11D48;box-shadow:0 0 0 3px rgba(225,29,72,.12)}
.gc-pills{display:flex;gap:7px;flex-wrap:wrap}
.gc-pill{appearance:none;border:1px solid #CBD5E1;background:#fff;color:#334155;font-family:inherit;font-size:13.5px;font-weight:600;padding:6px 13px;border-radius:999px;cursor:pointer}
.gc-pill.active{background:#0F172A;color:#fff;border-color:#0F172A}
.gc-toggle{display:inline-flex;align-items:center;gap:7px;font-size:14px;font-weight:600;color:#1E293B;cursor:pointer}
.gc-toggle input{width:17px;height:17px;accent-color:#E11D48}
.gc-prog{display:flex;align-items:center;gap:12px;font-size:14px;font-weight:600;color:#334155}
.gc-prog-track{flex:1;max-width:220px;height:9px;background:#E2E8F0;border-radius:999px;overflow:hidden}
.gc-prog-fill{height:100%;background:#0D9488;width:0;transition:width .25s ease}
.gc-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.gc-card{background:#fff;border:1px solid #E2E8F0;border-radius:14px;padding:16px 18px;display:flex;flex-direction:column;gap:10px;transition:border-color .15s ease,box-shadow .15s ease}
.gc-card:hover{border-color:#CBD5E1;box-shadow:0 6px 18px rgba(15,23,42,.05)}
.gc-card.unlocked{background:#F0FDFA;border-color:rgba(13,148,136,.35)}
.gc-card.hidden{display:none}
.gc-card-top{display:flex;align-items:flex-start;justify-content:space-between;gap:10px}
.gc-chk{display:flex;align-items:center;gap:9px;font-size:16.5px;font-weight:700;color:#0F172A;cursor:pointer}
.gc-chk input{width:18px;height:18px;accent-color:#0D9488;flex-shrink:0}
.gc-badge{font-family:var(--mono);font-size:11px;font-weight:700;padding:3px 8px;border-radius:999px;background:#F1F5F9;color:#475569;white-space:nowrap}
.gc-badge.ok{background:#FFF1F2;color:#BE123C}
.gc-eff{margin:0;font-size:15px;line-height:1.55;color:#334155}
.gc-seq{display:flex;flex-wrap:wrap;gap:6px;padding:10px 12px;background:#F8FAFC;border:1px solid #E2E8F0;border-radius:10px}
.gc-key{display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:8px;background:#0F172A;color:#fff;font-family:var(--mono);font-size:15px;font-weight:800;box-shadow:0 2px 0 #334155}
.gc-k-u{background:#E11D48}.gc-k-r{background:#0D9488}.gc-k-d{background:#1E293B}.gc-k-l{background:#D97706}
.gc-pending{font-size:13.5px;color:#64748B;background:#F8FAFC;border:1px dashed #CBD5E1;border-radius:8px;padding:8px 11px}
.gc-unl{margin:0;font-size:14px;line-height:1.5;color:#475569}
.gc-src{margin-top:26px;background:#fff;border:1px solid #E2E8F0;border-radius:14px;padding:18px 20px;font-size:14.5px;line-height:1.6;color:#334155}
@media(max-width:780px){.gc-grid{grid-template-columns:1fr}}
</style>"""

    script_block = f"""<script>
(function(){{
  var KEY='bf_gta6_cheats_v1';
  var saved={{}};
  try{{saved=JSON.parse(localStorage.getItem(KEY)||'{{}}');}}catch(e){{}}
  var total={len(CHEATS)};
  function updProg(){{
    var n=Object.keys(saved).filter(function(k){{return saved[k];}}).length;
    document.getElementById('gc-prog-txt').textContent=n+' / '+total;
    document.getElementById('gc-prog-fill').style.width=Math.round((n/total)*100)+'%';
  }}
  document.querySelectorAll('[data-unlock]').forEach(function(cb){{
    var id=cb.getAttribute('data-unlock');
    if(saved[id]){{cb.checked=true;cb.closest('.gc-card').classList.add('unlocked');}}
    cb.addEventListener('change',function(){{
      saved[id]=cb.checked;
      cb.closest('.gc-card').classList.toggle('unlocked',cb.checked);
      try{{localStorage.setItem(KEY,JSON.stringify(saved));}}catch(e){{}}
      updProg();
    }});
  }});
  updProg();
  document.querySelectorAll('#gc-plat button').forEach(function(b){{
    b.addEventListener('click',function(){{
      document.querySelectorAll('#gc-plat button').forEach(function(x){{x.classList.toggle('active',x===b);}});
      document.getElementById('gc-hold').textContent=b.getAttribute('data-hold');
    }});
  }});
  var curCat='all',onlyConf=false,curQ='';
  function applyF(){{
    document.querySelectorAll('.gc-card').forEach(function(el){{
      var ok=(curCat==='all'||el.getAttribute('data-cat')===curCat)&&(!onlyConf||el.getAttribute('data-conf')==='1')&&(!curQ||el.getAttribute('data-q').indexOf(curQ)!==-1);
      el.classList.toggle('hidden',!ok);
    }});
  }}
  document.querySelectorAll('.gc-pill').forEach(function(p){{
    p.addEventListener('click',function(){{
      curCat=p.getAttribute('data-cat');
      document.querySelectorAll('.gc-pill').forEach(function(x){{x.classList.toggle('active',x===p);}});
      applyF();
    }});
  }});
  document.getElementById('gc-only-conf').addEventListener('change',function(e){{onlyConf=e.target.checked;applyF();}});
  document.getElementById('gc-search').addEventListener('input',function(e){{curQ=e.target.value.trim().toLowerCase();applyF();}});
}})();
</script>"""

    body = (
        f'{style_block}<main id="main" class="gc-wrap">'
        + crumbs_html(lang, [("GTA 6", hub_href), (c["h1"], None)])
        + f'<section class="gc-hero"><h1>{c["h1"]}</h1><p class="lede">{c["lede"]}</p>'
        + f'<div class="gc-how"><strong>{c["how_title"]}:</strong> {c["how_steps"]}</div>'
        + f'<div class="gc-warn">{c["warn"]}</div></section>'
        + '<section class="gc-bar">'
        + '<div class="gc-bar-row">'
        + f'<div class="gc-seg" id="gc-plat"><button class="active" type="button" data-hold="L1 + R1">{c["ps5"]}</button>'
        + f'<button type="button" data-hold="LB + RB">{c["xbox"]}</button></div>'
        + f'<input class="gc-search" id="gc-search" type="search" placeholder="{c["search_ph"]}" aria-label="{c["search_ph"]}">'
        + '</div><div class="gc-bar-row">'
        + '<div class="gc-pills">'
        + f'<button class="gc-pill active" type="button" data-cat="all">{c["all"]} ({len(CHEATS)})</button>'
        + f'<button class="gc-pill" type="button" data-cat="player">{c["player"]} (10)</button>'
        + f'<button class="gc-pill" type="button" data-cat="combat">{c["combat"]} (11)</button>'
        + f'<button class="gc-pill" type="button" data-cat="vehicle">{c["vehicle"]} (21)</button>'
        + f'<button class="gc-pill" type="button" data-cat="env">{c["env"]} (3)</button>'
        + '</div>'
        + f'<label class="gc-toggle"><input type="checkbox" id="gc-only-conf"><span>{c["only_conf"]} ({confirmed_count})</span></label>'
        + f'<div class="gc-prog"><span>{c["progress_lbl"]}:</span><strong id="gc-prog-txt">0 / {len(CHEATS)}</strong>'
        + '<div class="gc-prog-track"><div class="gc-prog-fill" id="gc-prog-fill"></div></div></div>'
        + '</div></section>'
        + f'<section class="gc-grid">{"".join(cards)}</section>'
        + f'<section class="gc-src"><h2 style="margin:0 0 8px;font-size:17px">{c["source_h"]}</h2><p style="margin:0">{c["source_p"]}</p></section>'
        + '</main>'
    )
    jl = [
        breadcrumb_jsonld(lang, [(home_lbl, home_href), ("GTA 6", hub_href), (c["h1"], canon)]),
        {
            "@context": "https://schema.org", "@type": "WebApplication",
            "name": c["h1"], "description": c["desc"], "url": BASE + canon,
            "applicationCategory": "GameApplication", "operatingSystem": "Web", "inLanguage": lang,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        },
    ]
    html_out = page(lang, c["title"], c["desc"], canon, alt, body, jsonld=jl, games=("gta-6",), tail=script_block)
    out_path = os.path.join(ROOT, canon.lstrip("/"), "index.html")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("wrote", os.path.relpath(out_path, ROOT))


def main():
    build_lang("en")
    build_lang("ru")
    print("gta cheats tool done")


if __name__ == "__main__":
    main()
