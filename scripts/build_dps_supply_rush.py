#!/usr/bin/env python3
"""Build Desktop Pension Squad Supply Rush Calculator & Pet Planner (EN + RU).

Verified against official Steam Patch Notes v1.0.10 (Dec 9–10, 2026, Build 27279257),
v1.0.11 (Dec 17, 2026), and the year-end roadmap update (Dec 17, 2026):
https://store.steampowered.com/news/app/5135440/view/671762173709516966
https://store.steampowered.com/news/app/5135440/view/1852363463727708
https://store.steampowered.com/news/app/5135440/view/1852363463727877

Run: cd <repo root> && python3 scripts/build_dps_supply_rush.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import BASE, breadcrumb_jsonld, crumbs_html, page  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STEAM_V110 = "https://store.steampowered.com/news/app/5135440/view/671762173709516966"
STEAM_V111 = "https://store.steampowered.com/news/app/5135440/view/1852363463727708"
STEAM_ROADMAP = "https://store.steampowered.com/news/app/5135440/view/1852363463727877"

STYLE = """<style>
.sr-wrap{max-width:980px;margin:0 auto;padding:24px 20px 68px}
.sr-hero{background:#fff;border:1px solid #E2E8F0;border-top:3px solid #E11D48;border-radius:16px;padding:24px 28px;margin-bottom:20px;box-shadow:0 8px 24px rgba(15,23,42,.05)}
.sr-meta{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:10px;font-family:var(--mono);font-size:12px;font-weight:700}
.sr-pill{background:#FFF1F2;color:#BE123C;padding:4px 10px;border-radius:999px;border:1px solid rgba(225,29,72,.22)}
.sr-pill.muted{background:#F3F6FA;color:#334155;border-color:#E2E8F0}
.sr-hero h1{margin:0 0 10px;font-size:clamp(1.75rem,3.2vw,2.35rem);line-height:1.15;color:#0F172A;letter-spacing:-.025em}
.sr-hero p.lede{margin:0;font-size:15.5px;line-height:1.65;color:#334155}
.sr-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-bottom:20px}
.sr-card{background:#fff;border:1px solid #E2E8F0;border-radius:16px;padding:22px 24px;box-shadow:0 3px 12px rgba(15,23,42,.03)}
.sr-card h2{margin:0 0 6px;font-size:19px;color:#0F172A;letter-spacing:-.015em}
.sr-sub{margin:0 0 14px;font-size:14px;color:#64748B;line-height:1.5}
.sr-field{margin-bottom:14px}
.sr-field label{display:block;font-size:13.5px;font-weight:700;color:#1E293B;margin-bottom:6px}
.sr-input-row{display:flex;gap:10px;align-items:center}
.sr-input{width:120px;padding:10px 12px;font-size:17px;font-weight:700;font-family:var(--mono);border:1.5px solid #CBD5E1;border-radius:10px;color:#0F172A;background:#F8FAFC}
.sr-input:focus{outline:none;border-color:#E11D48;background:#fff}
.sr-range{flex:1;accent-color:#E11D48}
.sr-presets{display:flex;flex-wrap:wrap;gap:7px;margin-top:8px}
.sr-preset{padding:5px 10px;font-size:12.5px;font-weight:600;border-radius:8px;border:1px solid #CBD5E1;background:#F8FAFC;color:#334155;cursor:pointer}
.sr-preset:hover{border-color:#E11D48;color:#BE123C;background:#FFF1F2}
.sr-kpis{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:14px 0}
.sr-kpi{background:#F8FAFC;border:1px solid #E2E8F0;border-radius:12px;padding:12px 14px}
.sr-kpi.accent{background:#FFF1F2;border-color:rgba(225,29,72,.22)}
.sr-kpi span{display:block;font-size:12px;font-weight:600;color:#64748B;margin-bottom:3px}
.sr-kpi strong{display:block;font-family:var(--mono);font-size:20px;color:#0F172A;font-variant-numeric:tabular-nums}
.sr-kpi.accent strong{color:#BE123C}
.sr-kpi small{display:block;font-size:12px;color:#475569;margin-top:3px}
.sr-bar-wrap{height:10px;background:#E2E8F0;border-radius:999px;overflow:hidden;margin:8px 0 6px}
.sr-bar{height:100%;background:linear-gradient(90deg,#E11D48,#FB7185);border-radius:999px;transition:width .2s ease}
.sr-bar.teal{background:linear-gradient(90deg,#0D9488,#2DD4BF)}
.sr-bar-lbl{display:flex;justify-content:space-between;font-size:12.5px;color:#475569;font-family:var(--mono)}
.sr-check{display:flex;align-items:center;gap:8px;font-size:13.5px;color:#334155;cursor:pointer;margin:10px 0}
.sr-check input{width:16px;height:16px;accent-color:#E11D48}
.sr-pet-row{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.sr-pet{border:1px solid #E2E8F0;border-radius:12px;padding:12px 14px;background:#F8FAFC}
.sr-pet.unlocked{background:#F0FDFA;border-color:rgba(13,148,136,.35)}
.sr-pet strong{display:block;font-size:15px;color:#0F172A;margin-bottom:2px}
.sr-pet span{display:block;font-size:13px;color:#475569}
.sr-pet .badge{display:inline-block;margin-top:6px;padding:2px 8px;border-radius:999px;font-size:11.5px;font-weight:700;font-family:var(--mono);background:#E2E8F0;color:#334155}
.sr-pet.unlocked .badge{background:#CCFBF1;color:#0F766E}
.sr-sec{background:#fff;border:1px solid #E2E8F0;border-radius:16px;padding:22px 26px;margin-bottom:20px;box-shadow:0 3px 12px rgba(15,23,42,.03)}
.sr-sec h2{margin:0 0 12px;font-size:20px;color:#0F172A}
.sr-sec p,.sr-sec li{font-size:15px;line-height:1.65;color:#334155}
.sr-sec a{color:#BE123C;font-weight:600}
.sr-tbl-wrap{overflow-x:auto;margin:12px 0}
.sr-tbl{width:100%;border-collapse:collapse;font-size:14.5px}
.sr-tbl th,.sr-tbl td{padding:11px 13px;border-bottom:1px solid #E2E8F0;text-align:left}
.sr-tbl th{background:#F8FAFC;font-size:12.5px;text-transform:uppercase;letter-spacing:.04em;color:#475569;font-weight:700}
.sr-warn{background:#FFFBEB;border:1px solid #FCD34D;border-left:4px solid #D97706;border-radius:12px;padding:14px 16px;margin:14px 0;font-size:14.5px;line-height:1.6;color:#78350F}
.sr-links{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:14px}
.sr-link{display:block;padding:15px 17px;background:#FFF1F2;border:1px solid rgba(225,29,72,.22);border-radius:12px;text-decoration:none;color:#0F172A}
.sr-link:hover{border-color:#E11D48}
.sr-link strong{display:block;font-size:15.5px;color:#BE123C;margin-bottom:3px}
.sr-link span{font-size:13.5px;color:#334155}
.sr-faq details{border-top:1px solid #E2E8F0;padding:12px 0}
.sr-faq details:first-of-type{border-top:0}
.sr-faq summary{font-weight:700;font-size:15.5px;color:#0F172A;cursor:pointer}
.sr-faq p{margin:8px 0 0}
@media(max-width:780px){.sr-grid,.sr-links,.sr-pet-row{grid-template-columns:1fr}}
</style>"""

COPY = {
    "en": {
        "title": "DPS Supply Rush Calculator v1.0.11: Rush Points & Rudy Pet — BuffForge",
        "desc": "Desktop Pension Squad Supply Rush planner on the v1.0.11 client: calculate 720 Rush Points cap overflow time, runs & gift chests (5 pts/run), Gift Box and Rudy pet unlocks, and guaranteed rarities.",
        "crumb": "Supply Rush Calculator",
        "pill1": "Verified for client v1.0.12 (checked Dec 26, 2026)",
        "pill2": "Updated Dec 20, 2026",
        "h1": "DPS Supply Rush Calculator: Rush Points Cap, Chests &amp; Rudy Pet Planner",
        "lede": "Plan your <strong>Supply Rush</strong> runs on the <strong>v1.0.11</strong> client without letting Rush Points cap out at 720 (3 days). Every full run costs <strong>5 Rush Points</strong> (3 minibosses × 1 + final boss × 2) for <strong>4 guaranteed Gift Chests</strong>, regenerating at <strong>10 points/hour</strong> (240/day) even offline.",
        "cap_h": "1. Rush Points &amp; Cap Overflow",
        "cap_sub": "Enter your current Rush Points (0–720) to see how many runs and chests you have ready and when storage overflows.",
        "cur_l": "Current Rush Points (max 720)",
        "p_0": "0 · Empty",
        "p_120": "120 · 12h",
        "p_240": "240 · 1 day",
        "p_480": "480 · 2 days",
        "p_720": "720 · Full cap",
        "k_runs": "Complete runs ready",
        "k_chests": "Guaranteed Gift Chests",
        "k_cap_time": "Time until 720 cap",
        "k_cap_at": "Overflows at (local)",
        "pet_h": "2. Christmas Event Pet Planner",
        "pet_sub": "Track progress toward <strong>Gift Box</strong> (1 pt · Soul Gain +5%) and <strong>Rudy</strong> (3,000 pts · Movement Speed +10%).",
        "spent_l": "Rush Points spent so far (0–3,000)",
        "inc_cur": "Count my current stored Rush Points as ready to spend now",
        "k_rem": "Points left for Rudy",
        "k_eta": "Estimated Rudy unlock",
        "k_runs_left": "Full runs left (5 pts each)",
        "k_days_left": "Regen time needed",
        "gb_name": "Gift Box (Event Pet)",
        "gb_eff": "Unlock: Spend 1 Rush Point · Effect: Soul Gain +5%",
        "rd_name": "Rudy (Event Pet)",
        "rd_eff": "Unlock: Spend 3,000 Rush Points · Effect: Movement Speed +10%",
        "mech_h": "Supply Rush Mechanics &amp; Guaranteed Chest Rarities (v1.0.10)",
        "mech_p": 'Clear <strong>Stage 9</strong> of any chapter on any difficulty to unlock its Supply Rush route alongside the Chapter Boss (<strong>16 Supply Routes</strong> total across 4 difficulties and 4 chapters). Rush Points are shared across all difficulties and are only deducted when a boss dies and drops a chest — never on entry. Source: <a href="' + STEAM_V110 + '" target="_blank" rel="noopener noreferrer">Official Steam v1.0.10 Patch Notes</a>.',
        "th_diff": "Difficulty",
        "th_small": "Small Gift Chest (3× Minibosses, 1 pt each)",
        "th_large": "Large Gift Chest (1× Final Boss, 2 pts)",
        "r_norm": "Normal",
        "r_norm_s": "Advanced or Higher",
        "r_norm_l": "Rare or Higher (includes accessories)",
        "r_high": "Pain / Nightmare / Hell",
        "r_high_s": "Rare or Higher",
        "r_high_l": "Special or Higher (higher high-rarity rate than regular Boss Chests)",
        "rules_ul": (
            "<li><strong>Auto-Repeat threshold:</strong> Auto-Repeat turns off automatically if your Rush Points drop below 5. You can still enter with 1–4 points, but once you hit 0, bosses stop dropping chests.</li>"
            "<li><strong>Plunder Frenzy:</strong> Random Supply Rush proc that grants a major Attack Speed and Movement Speed boost for 3 waves.</li>"
            "<li><strong>Separate chest limits:</strong> Supply Rush chests have their own separate acquisition limit, and regular chest limits are now tracked separately per difficulty.</li>"
            "<li><strong>Supply Rush vs. Regular Stages:</strong> Supply Rush focuses on <strong>Equipment &amp; Boss Tickets</strong>; Regular Stages remain the source for <strong>Materials &amp; Attachments</strong>.</li>"
        ),
        "warn": "<strong>v1.0.11 (Dec 17) &amp; year-end schedule:</strong> If you run out of Rush Points during Supply Rush and return to the Main Stage, <strong>Stage Repeat turns off automatically</strong> — remember to re-toggle it when AFK farming. v1.0.11 shipped Dec 17 with <strong>Gear Slot Enhancement</strong>, <strong>three free Christmas skins</strong> (Santa Girl Diana, Giftcutter Chopper, Gift Elf Geumeum), and removal of the low-stage EXP and Soul penalties. The Dec 17 roadmap removed <strong>Chapter 6</strong> from the current schedule. <strong>Dec 24:</strong> new Soul farming dungeon, Trade DLC, and new Engraving upgrades. <strong>Dec 31:</strong> new refinement material dungeon, Chopper and Geumeum skins, quality-of-life changes, and an accessory stat rework. Sources: <a href=\"" + STEAM_V111 + "\" target=\"_blank\" rel=\"noopener noreferrer\">v1.0.11 patch notes</a> and <a href=\"" + STEAM_ROADMAP + "\" target=\"_blank\" rel=\"noopener noreferrer\">year-end roadmap update</a>.",
        "more_h": "More Desktop Pension Squad Tools",
        "more_fuse_t": "DPS Fuse or Salvage Calculator →",
        "more_fuse_p": "Check 9-item fusion odds across all 10 brackets (v1.0.9 table, unchanged in v1.0.11) and plan 90%–99% upgrade targets.",
        "more_wiki_t": "DPSquad Wiki Search →",
        "more_wiki_p": "Search heroes, skills, equipment, and stage tables across the DPS fan wiki extract.",
        "faq_h": "Supply Rush FAQ",
        "faq": [
            ("How long does it take to unlock Rudy from 0 spent?",
             "You need 3,000 total Rush Points spent. Because you start with 240 points and regenerate 240 points per day (10/hour), spending every point without capping out unlocks Rudy in 11.5 days (2,760 regenerated points ÷ 240/day). From 0 starting points, it takes 12.5 days."),
            ("Do Rush Points regenerate while the game is closed?",
             "Yes. Rush Points regenerate offline at 10 points per hour (240/day) up to the 720-point cap (3 full days of storage)."),
            ("Do I lose Rush Points if I fail a Supply Rush run?",
             "No points are deducted on entry. You only spend 1 point per miniboss defeated (3 total) and 2 points on the final boss — each point spent guarantees a Gift Chest."),
        ],
        "js": {
            "locale": "en-US",
            "leftover": "{n} leftover pt(s)",
            "chests_sub": "{s} Small + {l} Large",
            "full_now": "Capped now!",
            "full_at": "Cap reached",
            "unlocked": "Unlocked!",
            "locked": "{n} pts to go",
            "ready_now": "Ready now!",
            "d_unit": "d", "runs_u": "runs",
            "h_unit": "h",
            "m_unit": "m",
            "pct_cap": "{p}% of 720 cap",
            "pct_rudy": "{p}% toward Rudy (3,000 pts)",
        },
    },
    "ru": {
        "title": "Калькулятор Supply Rush в DPS v1.0.11: очки Rush и питомец Rudy — BuffForge",
        "desc": "Планировщик Supply Rush для Desktop Pension Squad на клиенте v1.0.11: время до капа 720 Rush Points, число забегов и сундуков (5 очков/забег), питомцы Gift Box и Rudy и минимальная редкость.",
        "crumb": "Калькулятор Supply Rush",
        "pill1": "КЛИЕНТ v1.0.11 · SUPPLY RUSH С v1.0.10",
        "pill2": "Обновлено 20 дек 2026",
        "h1": "Калькулятор Supply Rush в DPS: кап Rush Points, сундуки и питомец Rudy",
        "lede": "Планируйте забеги <strong>Supply Rush</strong> на клиенте <strong>v1.0.11</strong> без переполнения лимита в 720 очков (3 дня). Полный забег стоит <strong>5 Rush Points</strong> (3 мини-босса × 1 + финальный босс × 2) и даёт <strong>4 гарантированных подарочных сундука</strong>. Восстановление — <strong>10 очков/час</strong> (240 в день), включая офлайн.",
        "cap_h": "1. Очки Rush Points и время до капа",
        "cap_sub": "Укажите текущие Rush Points (0–720), чтобы увидеть доступные забеги, сундуки и точное время заполнения капа.",
        "cur_l": "Текущие Rush Points (макс. 720)",
        "p_0": "0 · Пусто",
        "p_120": "120 · 12 ч",
        "p_240": "240 · 1 день",
        "p_480": "480 · 2 дня",
        "p_720": "720 · Кап",
        "k_runs": "Полных забегов готово",
        "k_chests": "Гарантированных сундуков",
        "k_cap_time": "До капа 720 очков",
        "k_cap_at": "Заполнится (ваше время)",
        "pet_h": "2. Планировщик рождественских питомцев",
        "pet_sub": "Отслеживайте прогресс до <strong>Gift Box</strong> (1 очко · Soul +5%) и <strong>Rudy</strong> (3 000 очков · скорость передвижения +10%).",
        "spent_l": "Потрачено Rush Points (0–3 000)",
        "inc_cur": "Учесть текущие накопленные Rush Points как готовые к трате",
        "k_rem": "Осталось до Rudy",
        "k_eta": "Ориентир открытия Rudy",
        "k_runs_left": "Осталось полных забегов",
        "k_days_left": "Время восстановления",
        "gb_name": "Gift Box (ивент-питомец)",
        "gb_eff": "Открытие: потратить 1 Rush Point · Эффект: Soul +5%",
        "rd_name": "Rudy (ивент-питомец)",
        "rd_eff": "Открытие: потратить 3 000 Rush Points · Эффект: скорость +10%",
        "mech_h": "Механика Supply Rush и минимальная редкость сундуков (v1.0.10)",
        "mech_p": 'Пройдите <strong>9-й этап (Stage 9)</strong> любой главы на любой сложности, чтобы открыть маршрут Supply Rush рядом с боссом главы (всего <strong>16 маршрутов</strong>: 4 сложности × 4 главы). Rush Points общие для всех сложностей и списываются только при убийстве босса и получении сундука, а не при входе. Источник: <a href="' + STEAM_V110 + '" target="_blank" rel="noopener noreferrer">официальные патчноуты Steam v1.0.10</a>.',
        "th_diff": "Сложность",
        "th_small": "Small Gift Chest (3 мини-босса, по 1 очку)",
        "th_large": "Large Gift Chest (финальный босс, 2 очка)",
        "r_norm": "Normal",
        "r_norm_s": "Advanced и выше",
        "r_norm_l": "Rare и выше (включая аксессуары)",
        "r_high": "Pain / Nightmare / Hell",
        "r_high_s": "Rare и выше",
        "r_high_l": "Special и выше (шанс высокой редкости выше, чем у обычных Boss Chests)",
        "rules_ul": (
            "<li><strong>Порог автоповтора:</strong> если Rush Points падают ниже 5, Auto-Repeat выключается сам. Зайти с 1–4 очками можно, но при 0 сундуки перестают падать.</li>"
            "<li><strong>Plunder Frenzy:</strong> случайный бафф во время забега, сильно ускоряющий атаку и передвижение отряда на 3 волны.</li>"
            "<li><strong>Раздельные лимиты сундуков:</strong> у Supply Rush отдельный лимит сундуков, а обычные лимиты теперь считаются отдельно для каждой сложности.</li>"
            "<li><strong>Supply Rush против обычных этапов:</strong> в Supply Rush фармятся <strong>снаряжение и Boss Tickets</strong>; на обычных этапах — <strong>материалы и Attachments</strong>.</li>"
        ),
        "warn": "<strong>v1.0.11 (17 дек) и график до конца года:</strong> когда Rush Points заканчиваются и отряд возвращается на основной этап, <strong>Stage Repeat отключается автоматически</strong> — не забывайте включать его обратно при AFK-фарме. 17 декабря вышла v1.0.11: <strong>усиление слотов снаряжения</strong>, <strong>три бесплатных рождественских скина</strong> (Santa Girl Diana, Giftcutter Chopper, Gift Elf Geumeum) и снятие штрафов EXP и Soul на низких этапах. В дорожной карте от 17 декабря <strong>глава 6</strong> снята с текущего графика. <strong>24 декабря:</strong> новое подземелье фарма Soul, DLC Trade и новые улучшения Engraving. <strong>31 декабря:</strong> новое подземелье материалов заточки, скины Chopper и Geumeum, правки удобства и переработка характеристик аксессуаров. Источники: <a href=\"" + STEAM_V111 + "\" target=\"_blank\" rel=\"noopener noreferrer\">патчноуты v1.0.11</a> и <a href=\"" + STEAM_ROADMAP + "\" target=\"_blank\" rel=\"noopener noreferrer\">обновление дорожной карты</a>.",
        "more_h": "Другие инструменты Desktop Pension Squad",
        "more_fuse_t": "Калькулятор слияния и разбора DPS →",
        "more_fuse_p": "Шансы слияния 9 предметов для всех 10 диапазонов (таблица v1.0.9, без изменений в v1.0.11) и планировщик цели 90%–99%.",
        "more_wiki_t": "Поиск по вики DPSquad →",
        "more_wiki_p": "Поиск героев, навыков, снаряжения и этапов по выгрузке фанатской вики DPS.",
        "faq_h": "Частые вопросы по Supply Rush",
        "faq": [
            ("Сколько дней нужно, чтобы открыть питомца Rudy?",
             "Нужно потратить 3 000 Rush Points. Со стартовыми 240 очками и восстановлением 240 очков в день (10/час) без простоев на капе Rudy открывается за 11,5 дней (с нуля — за 12,5 дней)."),
            ("Восстанавливаются ли Rush Points, когда игра закрыта?",
             "Да, очки восстанавливаются офлайн со скоростью 10 в час (240 в сутки) вплоть до лимита 720 очков (запас на 3 дня)."),
            ("Сгорают ли Rush Points при поражении в забеге?",
             "Нет: вход бесплатный. Списывается 1 очко за каждого убитого мини-босса (3 всего) и 2 очка за финального босса — каждое потраченное очко гарантирует сундук."),
        ],
        "js": {
            "locale": "ru-RU",
            "leftover": "остаток: {n} очк.",
            "chests_sub": "{s} малых + {l} больших",
            "full_now": "Уже на капе!",
            "full_at": "Кап достигнут",
            "unlocked": "Открыт!",
            "locked": "осталось {n} очк.",
            "ready_now": "Можно открыть сейчас!",
            "d_unit": "д", "runs_u": "забегов",
            "h_unit": "ч",
            "m_unit": "м",
            "pct_cap": "{p}% от капа 720",
            "pct_rudy": "{p}% до Rudy (3 000 очк.)",
        },
    },
}


def build_lang(lang):
    c = COPY[lang]
    home = "Home" if lang == "en" else "Главная"
    home_p = "/" if lang == "en" else "/ru/"
    hub_p = "/desktop-pension-squad/" if lang == "en" else "/ru/desktop-pension-squad/"
    fuse_p = "/desktop-pension-squad/fuse-salvage-calculator/" if lang == "en" else "/ru/desktop-pension-squad/fuse-salvage-calculator/"
    wiki_p = "/desktop-pension-squad/wiki/" if lang == "en" else "/ru/desktop-pension-squad/wiki/"
    canon = "/desktop-pension-squad/supply-rush-calculator/" if lang == "en" else "/ru/desktop-pension-squad/supply-rush-calculator/"
    alt = {
        "en": "/desktop-pension-squad/supply-rush-calculator/",
        "ru": "/ru/desktop-pension-squad/supply-rush-calculator/",
    }

    faq_html = "".join(
        f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(c["faq"])
    )

    faq_cls = "sr-sec hub-section faq hub-faq" if lang == "en" else "sr-sec sr-faq"
    en_sr_guide = (
        '<section class="sr-sec" id="sr-static-guide">'
        '<h2>Supply Rush Static Example &amp; Planning Notes</h2>'
        '<p><strong>Supply Rush</strong> was introduced in <strong>v1.0.10</strong> and unlocks after clearing <strong>Stage 9</strong>, covering <strong>16 routes</strong> across four difficulties and four chapters. Rush Points cap at <strong>720</strong> and regenerate at <strong>10 per hour</strong> even while the game is closed. Each complete run spends <strong>5 points</strong> for <strong>4 guaranteed Gift Chests</strong>, and points are only deducted when a boss dies.</p>'
        '<p><strong>Static default example:</strong> Holding <strong>240 Rush Points</strong> gives you <strong>48 full runs</strong> and <strong>192 guaranteed Gift Chests</strong>, with <strong>2 days</strong> remaining until you hit the 720 cap. If you have spent 240 points and count those 240 stored points toward <strong>Rudy (3,000 pts, Movement Speed +10%)</strong>, you are <strong>2,520 points</strong> away — equal to <strong>504 runs</strong> and <strong>10 days 12 hours</strong> of regeneration. The first pet, <strong>Gift Box</strong>, unlocks after spending just <strong>1 point</strong> (Soul Gain +5%).</p>'
        '<p><strong>Guaranteed chest rarities:</strong> On <strong>Normal</strong>, Small Chests drop <strong>Advanced+</strong> and Large Chests drop <strong>Rare+</strong>. On <strong>Pain, Nightmare, and Hell</strong>, Small Chests drop <strong>Rare+</strong> and Large Chests drop <strong>Special+</strong>.</p>'
        '<p>After opening your Gift Chests, run your spare gear through the <a href="/desktop-pension-squad/fuse-salvage-calculator/">DPS Fuse or Salvage Calculator</a> (v1.0.9 odds table, unchanged in v1.0.11), look up any of the 408 searchable entries in the <a href="/desktop-pension-squad/wiki/">Desktop Pension Squad Wiki Search</a>, or head back to the <a href="/desktop-pension-squad/">Desktop Pension Squad hub</a>.</p>'
        '<div class="sr-tbl-wrap"><table class="sr-tbl"><thead><tr><th>Rush Points</th><th>Full Runs (5 pts)</th><th>Guaranteed Chests (4/run)</th><th>Time to 720 Cap (10/hr)</th></tr></thead><tbody>'
        '<tr><td><strong>0</strong></td><td>0</td><td>0</td><td>3d 0h (72h)</td></tr>'
        '<tr><td><strong>120</strong></td><td>24</td><td>96</td><td>2d 12h (60h)</td></tr>'
        '<tr><td><strong>240 (default)</strong></td><td>48</td><td>192</td><td>2d 0h (48h)</td></tr>'
        '<tr><td><strong>480</strong></td><td>96</td><td>384</td><td>1d 0h (24h)</td></tr>'
        '<tr><td><strong>720 (cap)</strong></td><td>144</td><td>576</td><td>Capped now (0h)</td></tr>'
        '</tbody></table></div>'
        '<div class="sr-tbl-wrap"><table class="sr-tbl"><thead><tr><th>Event Pet</th><th>Unlock Threshold</th><th>Passive Effect</th><th>v1.0.12 Status</th></tr></thead><tbody>'
        '<tr><td><strong>Gift Box</strong></td><td>Spend 1 Rush Point</td><td>Soul Gain +5%</td><td>Active</td></tr>'
        '<tr><td><strong>Rudy</strong></td><td>Spend 3,000 Rush Points</td><td>Movement Speed +10%</td><td>Display bug fixed in v1.0.12</td></tr>'
        '</tbody></table></div>'
        '<p style="font-size:13.5px;color:#334155;margin:10px 0 0"><strong>v1.0.12 note (Dec 24, 2026):</strong> Final-boss chest auto-collect delay on Supply Route Raids was shortened from <strong>300s to 200s</strong>, and the Rudy pet display bug was fixed. No changes to the 720 Rush Points cap or drop rates were announced. Sources: <a href="https://store.steampowered.com/news/app/5135440/view/662755701940029653" target="_blank" rel="noopener noreferrer">Steam v1.0.12 Patch Notes</a> · <a href="https://store.steampowered.com/news/app/5135440/view/1852363463727708" target="_blank" rel="noopener noreferrer">Steam v1.0.10 Patch Notes</a> (checked Dec 26, 2026).</p>'
        '</section>'
    ) if lang == "en" else ""
    body = f"""{STYLE}<main id="main" class="sr-wrap">
{crumbs_html(lang, [("Desktop Pension Squad", hub_p), (c["crumb"], None)])}
<section class="sr-hero">
  <div class="sr-meta"><span class="sr-pill">{c["pill1"]}</span><span class="sr-pill muted">{c["pill2"]}</span></div>
  <h1>{c["h1"]}</h1>
  <p class="lede">{c["lede"]}</p>
</section>

<div class="sr-grid">
  <section class="sr-card">
    <h2>{c["cap_h"]}</h2>
    <p class="sr-sub">{c["cap_sub"]}</p>
    <div class="sr-field">
      <label for="sr-cur">{c["cur_l"]}</label>
      <div class="sr-input-row">
        <input id="sr-cur" class="sr-input" type="number" min="0" max="720" value="240">
        <input id="sr-cur-r" class="sr-range" type="range" min="0" max="720" value="240">
      </div>
      <div class="sr-presets">
        <button type="button" class="sr-preset" data-set-cur="0">{c["p_0"]}</button>
        <button type="button" class="sr-preset" data-set-cur="120">{c["p_120"]}</button>
        <button type="button" class="sr-preset" data-set-cur="240">{c["p_240"]}</button>
        <button type="button" class="sr-preset" data-set-cur="480">{c["p_480"]}</button>
        <button type="button" class="sr-preset" data-set-cur="720">{c["p_720"]}</button>
      </div>
    </div>
    <div class="sr-bar-wrap"><div id="sr-cap-bar" class="sr-bar" style="width:33%"></div></div>
    <div class="sr-bar-lbl"><span id="sr-cap-pct">33%</span><span>720 max</span></div>
    <div class="sr-kpis">
      <div class="sr-kpi accent"><span>{c["k_runs"]}</span><strong id="sr-runs">48</strong><small id="sr-left">0 leftover</small></div>
      <div class="sr-kpi"><span>{c["k_chests"]}</span><strong id="sr-chests">192</strong><small id="sr-chests-sub">144 + 48</small></div>
      <div class="sr-kpi"><span>{c["k_cap_time"]}</span><strong id="sr-cap-time">2d 0h</strong><small>10 pts / hr</small></div>
      <div class="sr-kpi"><span>{c["k_cap_at"]}</span><strong id="sr-cap-at" style="font-size:15px">—</strong><small>720 cap (3 days)</small></div>
    </div>
  </section>

  <section class="sr-card">
    <h2>{c["pet_h"]}</h2>
    <p class="sr-sub">{c["pet_sub"]}</p>
    <div class="sr-field">
      <label for="sr-spent">{c["spent_l"]}</label>
      <div class="sr-input-row">
        <input id="sr-spent" class="sr-input" type="number" min="0" max="3000" value="240">
        <input id="sr-spent-r" class="sr-range" type="range" min="0" max="3000" step="5" value="240">
      </div>
      <label class="sr-check"><input id="sr-inc" type="checkbox" checked><span>{c["inc_cur"]}</span></label>
    </div>
    <div class="sr-bar-wrap"><div id="sr-rudy-bar" class="sr-bar teal" style="width:16%"></div></div>
    <div class="sr-bar-lbl"><span id="sr-rudy-pct">16%</span><span>3,000 pts</span></div>
    <div class="sr-kpis">
      <div class="sr-kpi accent"><span>{c["k_rem"]}</span><strong id="sr-rem">2,520</strong><small id="sr-runs-left">504 runs</small></div>
      <div class="sr-kpi"><span>{c["k_days_left"]}</span><strong id="sr-days">10d 12h</strong><small id="sr-eta">—</small></div>
    </div>
    <div class="sr-pet-row">
      <div id="sr-pet-gb" class="sr-pet unlocked"><strong>{c["gb_name"]}</strong><span>{c["gb_eff"]}</span><span class="badge" id="sr-gb-b">—</span></div>
      <div id="sr-pet-rd" class="sr-pet"><strong>{c["rd_name"]}</strong><span>{c["rd_eff"]}</span><span class="badge" id="sr-rd-b">—</span></div>
    </div>
  </section>
</div>

<section class="sr-sec">
  <h2>{c["mech_h"]}</h2>
  <p>{c["mech_p"]}</p>
  <div class="sr-tbl-wrap">
    <table class="sr-tbl">
      <thead><tr><th>{c["th_diff"]}</th><th>{c["th_small"]}</th><th>{c["th_large"]}</th></tr></thead>
      <tbody>
        <tr><td><strong>{c["r_norm"]}</strong></td><td>{c["r_norm_s"]}</td><td>{c["r_norm_l"]}</td></tr>
        <tr><td><strong>{c["r_high"]}</strong></td><td>{c["r_high_s"]}</td><td>{c["r_high_l"]}</td></tr>
      </tbody>
    </table>
  </div>
  <ul>{c["rules_ul"]}</ul>
  <div class="sr-warn">{c["warn"]}</div>
  <h3>{c["more_h"]}</h3>
  <div class="sr-links">
    <a class="sr-link" href="{fuse_p}"><strong>{c["more_fuse_t"]}</strong><span>{c["more_fuse_p"]}</span></a>
    <a class="sr-link" href="{wiki_p}"><strong>{c["more_wiki_t"]}</strong><span>{c["more_wiki_p"]}</span></a>
  </div>
</section>

{en_sr_guide}
<section class="{faq_cls}" id="faq" style="margin-top:0;padding-bottom:22px">
  <h2>{c["faq_h"]}</h2>
  {faq_html}
</section>
</main>"""

    js_str = json.dumps(c["js"], ensure_ascii=False)
    tail = f"""<script>
(function(){{
  var T={js_str};
  var KEY='bf_dps_sr_v1_{lang}';
  var curEl=document.getElementById('sr-cur');
  var curR=document.getElementById('sr-cur-r');
  var spEl=document.getElementById('sr-spent');
  var spR=document.getElementById('sr-spent-r');
  var incEl=document.getElementById('sr-inc');

  try{{
    var saved=JSON.parse(localStorage.getItem(KEY)||'null');
    if(saved){{
      if(typeof saved.cur==='number'){{curEl.value=saved.cur;curR.value=saved.cur;}}
      if(typeof saved.sp==='number'){{spEl.value=saved.sp;spR.value=saved.sp;}}
      if(typeof saved.inc==='boolean'){{incEl.checked=saved.inc;}}
    }}
  }}catch(e){{}}

  function fmtDur(hours){{
    if(hours<=0) return '0'+T.h_unit;
    var totalMin=Math.round(hours*60);
    var d=Math.floor(totalMin/1440);
    var h=Math.floor((totalMin%1440)/60);
    var m=totalMin%60;
    var out=[];
    if(d>0) out.push(d+T.d_unit);
    if(h>0||d>0) out.push(h+T.h_unit);
    if(d===0&&m>0) out.push(m+T.m_unit);
    return out.join(' ');
  }}

  function fmtDate(ms){{
    return new Date(ms).toLocaleString(T.locale,{{month:'short',day:'numeric',hour:'2-digit',minute:'2-digit'}});
  }}

  function update(){{
    var cur=Math.max(0,Math.min(720,parseInt(curEl.value,10)||0));
    var sp=Math.max(0,Math.min(3000,parseInt(spEl.value,10)||0));
    var inc=!!incEl.checked;
    curR.value=cur; spR.value=sp;

    var runs=Math.floor(cur/5);
    var left=cur%5;
    var small=runs*3;
    var large=runs;
    var pctCap=Math.round((cur/720)*100);
    var hrsToCap=(720-cur)/10;

    document.getElementById('sr-cap-bar').style.width=pctCap+'%';
    document.getElementById('sr-cap-pct').textContent=T.pct_cap.replace('{{p}}',pctCap);
    document.getElementById('sr-runs').textContent=runs.toLocaleString(T.locale);
    document.getElementById('sr-left').textContent=T.leftover.replace('{{n}}',left);
    document.getElementById('sr-chests').textContent=(runs*4).toLocaleString(T.locale);
    document.getElementById('sr-chests-sub').textContent=T.chests_sub.replace('{{s}}',small).replace('{{l}}',large);
    document.getElementById('sr-cap-time').textContent=hrsToCap<=0?T.full_now:fmtDur(hrsToCap);
    document.getElementById('sr-cap-at').textContent=hrsToCap<=0?T.full_at:fmtDate(Date.now()+hrsToCap*3600000);

    var eff=Math.min(3000,sp+(inc?cur:0));
    var rem=Math.max(0,3000-eff);
    var pctRudy=Math.round((eff/3000)*100);
    var runsLeft=Math.ceil(rem/5);
    var hrsRudy=rem/10;

    document.getElementById('sr-rudy-bar').style.width=pctRudy+'%';
    document.getElementById('sr-rudy-pct').textContent=T.pct_rudy.replace('{{p}}',pctRudy);
    document.getElementById('sr-rem').textContent=rem.toLocaleString(T.locale);
    document.getElementById('sr-runs-left').textContent=runsLeft.toLocaleString(T.locale)+' '+T.runs_u;
    document.getElementById('sr-days').textContent=rem<=0?T.ready_now:fmtDur(hrsRudy);
    document.getElementById('sr-eta').textContent=rem<=0?T.unlocked:fmtDate(Date.now()+hrsRudy*3600000);

    var gbOk=eff>=1;
    var rdOk=eff>=3000;
    document.getElementById('sr-pet-gb').classList.toggle('unlocked',gbOk);
    document.getElementById('sr-gb-b').textContent=gbOk?T.unlocked:T.locked.replace('{{n}}',1);
    document.getElementById('sr-pet-rd').classList.toggle('unlocked',rdOk);
    document.getElementById('sr-rd-b').textContent=rdOk?T.unlocked:T.locked.replace('{{n}}',rem.toLocaleString(T.locale));

    try{{localStorage.setItem(KEY,JSON.stringify({{cur:cur,sp:sp,inc:inc}}));}}catch(e){{}}
  }}

  curEl.addEventListener('input',update);
  curR.addEventListener('input',function(){{curEl.value=curR.value;update();}});
  spEl.addEventListener('input',update);
  spR.addEventListener('input',function(){{spEl.value=spR.value;update();}});
  incEl.addEventListener('change',update);
  document.querySelectorAll('[data-set-cur]').forEach(function(btn){{
    btn.addEventListener('click',function(){{
      curEl.value=btn.getAttribute('data-set-cur');
      update();
    }});
  }});
  update();
}})();
</script>"""

    jl = [
        breadcrumb_jsonld(lang, [(home, home_p), ("Desktop Pension Squad", hub_p), (c["crumb"], canon)]),
        {
            "@context": "https://schema.org", "@type": "WebApplication",
            "name": c["title"], "description": c["desc"],
            "url": BASE + canon, "inLanguage": lang,
            "applicationCategory": "GameApplication", "operatingSystem": "Any modern browser",
            "datePublished": "2026-12-16", "dateModified": "2026-12-20",
            "offers": {"@type": "Offer", "price": "0"},
        },
    ]
    out_rel = "desktop-pension-squad/supply-rush-calculator/index.html" if lang == "en" else "ru/desktop-pension-squad/supply-rush-calculator/index.html"
    out_path = os.path.join(ROOT, out_rel)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(page(lang, c["title"], c["desc"], canon, alt, body, jsonld=jl, games=("desktop-pension-squad",), tail=tail))
    print("wrote", out_rel)


def main():
    build_lang("en")
    build_lang("ru")
    print("build_dps_supply_rush done")


if __name__ == "__main__":
    main()
