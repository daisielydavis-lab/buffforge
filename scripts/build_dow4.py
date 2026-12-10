#!/usr/bin/env python3
"""Warhammer 40,000: Dawn of War IV — Last Stand XP & Level Planner (EN + RU).

Run: cd <repo root> && python3 scripts/build_dow4.py
Data verified 2026-12-04 against live community databases (DoW4 Stats patch 1.0.3,
Dawn of War 4 DB, XPJournal, AllThings.How) and Steam launch guides:
- 5 launch commanders: Cyrus (Captain), Ezrael (Chaplain), Gorgutz (Warboss),
  Thothmek (Chronomancer), Potentia-Delta-9 (Technoarcheologist).
- 30 commander levels, 251,010 total XP to max level.
- 20 survival waves, Wave 20 base reward 5,100 XP (cumulative milestone per run).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import (BASE, breadcrumb_jsonld, crumbs_html, page)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

XP = [
    0, 0, 600, 1800, 3360, 5350, 7840, 10890, 14550, 18850, 23790,
    29470, 36010, 43200, 51110, 59810, 69380, 79430, 89980, 101050, 112680,
    124890, 137710, 150850, 164320, 178120, 192270, 206630, 221210, 236010, 251010,
]
WAVE = [
    0, 100, 200, 300, 500, 650, 800, 950, 1250, 1450, 1650,
    1850, 2250, 2500, 2750, 3000, 3600, 3900, 4200, 4500, 5100,
]

STYLE = """<style>
.dw-wrap{max-width:1160px;margin:0 auto;padding:20px 20px 64px}
.dw-hero{position:relative;overflow:hidden;background:#fff;border:1px solid #E2E8F0;border-top:3px solid #E11D48;border-radius:16px;padding:26px 28px;margin-bottom:20px;box-shadow:0 8px 24px rgba(15,23,42,.05);display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,0.7fr);gap:24px;align-items:center}
.dw-eyebrow{display:inline-flex;align-items:center;gap:8px;font-family:var(--mono);font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#BE123C;background:#FFF1F2;border:1px solid rgba(225,29,72,.22);padding:4px 10px;border-radius:999px;margin-bottom:12px}
.dw-hero h1{margin:0 0 10px;font-size:clamp(1.8rem,3.1vw,2.45rem);line-height:1.14;letter-spacing:-.025em;color:#0F172A}
.dw-hero p{margin:0 0 16px;font-size:15.5px;line-height:1.62;color:#334155}
.dw-pills{display:flex;flex-wrap:wrap;gap:8px}
.dw-pill{font-family:var(--mono);font-size:12px;font-weight:600;color:#334155;background:#F3F6FA;border:1px solid #E2E8F0;padding:5px 10px;border-radius:8px}
.dw-art{border-radius:12px;overflow:hidden;border:1px solid #E2E8F0;background:#0F172A}
.dw-art img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.dw-layout{display:grid;grid-template-columns:1.05fr .95fr;gap:18px;align-items:start}
.dw-panel{background:#fff;border:1px solid #E2E8F0;border-radius:16px;padding:22px 24px;box-shadow:0 4px 14px rgba(15,23,42,.04);min-width:0}
.dw-panel h2{margin:0 0 4px;font-size:20px;color:#0F172A;letter-spacing:-.015em}
.dw-sub{margin:0 0 18px;font-size:14.5px;color:#64748B}
.dw-fields{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.dw-wide{grid-column:1/-1}
.dw-panel label{display:block;font-size:14px;font-weight:600;color:#1E293B;margin-bottom:6px}
.dw-panel input,.dw-panel select{width:100%;min-width:0;border:1.5px solid #CBD5E1;background:#fff;color:#0F172A;border-radius:10px;padding:9px 12px;min-height:44px;font-size:16px;font-family:inherit;outline:none}
.dw-panel input:focus,.dw-panel select:focus{border-color:#E11D48;box-shadow:0 0 0 3px rgba(225,29,72,.12)}
.dw-help{font-size:13px;line-height:1.5;color:#64748B;margin:5px 0 0}
.dw-line{border-top:1px solid #EEF2F6;margin:18px 0 16px}
.dw-seg{display:flex;gap:4px;padding:4px;background:#F3F6FA;border:1px solid #E2E8F0;border-radius:10px;margin:8px 0 14px}
.dw-seg button{flex:1;border:0;background:transparent;color:#475569;border-radius:8px;padding:9px;font-size:14px;font-weight:600;cursor:pointer}
.dw-seg button[aria-pressed=true]{background:#E11D48;color:#fff;font-weight:700}
.dw-actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}
.dw-btn{border:1.5px solid #CBD5E1;border-radius:10px;background:#fff;color:#0F172A;padding:9px 15px;font-weight:700;font-size:14px;cursor:pointer;transition:all .15s ease}
.dw-btn:hover{border-color:#0F172A}
.dw-btn.pri{background:#E11D48;border-color:#E11D48;color:#fff}
.dw-btn.pri:hover{background:#BE123C;border-color:#BE123C}
.dw-btn.warn{background:#FFF1F2;border-color:#E11D48;color:#BE123C}
.dw-btn:disabled{opacity:.45;cursor:not-allowed}
.dw-err{color:#BE123C;min-height:20px;font-size:13.5px;font-weight:600;margin:8px 0 0}
.dw-status{color:#0F766E;font-size:13.5px;font-weight:600;min-height:18px;margin:8px 0 0}
.dw-res{border-top:3px solid #E11D48;background:linear-gradient(180deg,#FFF8F9 0%,#FFFFFF 45%)}
.dw-res-top{display:flex;justify-content:space-between;align-items:center;gap:8px}
.dw-res-top span{font-family:var(--mono);font-size:11.5px;font-weight:700;color:#BE123C;background:#FFF1F2;padding:3px 9px;border-radius:999px;border:1px solid rgba(225,29,72,.2)}
.dw-big{font-family:var(--mono);font-size:clamp(34px,5.2vw,50px);letter-spacing:-1.5px;line-height:1.12;color:#E11D48;font-weight:800;font-variant-numeric:tabular-nums;margin-top:14px}
.dw-prog{height:11px;background:#E2E8F0;border-radius:999px;overflow:hidden;margin:14px 0 7px}
.dw-fill{background:linear-gradient(90deg,#E11D48,#0D9488);height:100%;width:0%;transition:width .25s ease}
.dw-between{display:flex;justify-content:space-between;gap:10px;font-size:13.5px;color:#475569;margin-bottom:5px}
.dw-between strong{color:#0F172A;font-family:var(--mono)}
.dw-metrics{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:18px 0}
.dw-metric{border:1px solid #E2E8F0;background:#F8FAFC;border-radius:12px;padding:12px 14px}
.dw-metric span{display:block;font-size:12.5px;color:#64748B;font-weight:600}
.dw-metric b{display:block;font-family:var(--mono);font-size:23px;font-variant-numeric:tabular-nums;margin-top:3px;line-height:1.2;color:#0F172A}
.dw-metric small{font-size:12px;color:#64748B}
.dw-note{font-size:13.5px;color:#475569;border-left:3px solid #E11D48;background:#F8FAFC;padding:10px 13px;border-radius:0 8px 8px 0;margin:12px 0;line-height:1.55}
.dw-sec{margin-top:20px}
.dw-profiles{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;margin-top:14px}
.dw-profile{border:1.5px solid #E2E8F0;border-radius:12px;padding:13px;background:#F8FAFC;color:#0F172A;text-align:left;cursor:pointer;transition:all .15s ease;min-width:0}
.dw-profile:hover{border-color:#CBD5E1;background:#fff}
.dw-profile[aria-pressed=true]{border-color:#E11D48;background:#FFF1F2;box-shadow:0 4px 12px rgba(225,29,72,.10)}
.dw-profile strong{display:block;font-size:14px;overflow-wrap:anywhere;color:#0F172A}
.dw-profile small{display:block;font-size:12px;color:#64748B}
.dw-profile b{display:block;font-family:var(--mono);color:#BE123C;font-size:18px;margin:5px 0}
.dw-tgrid{display:grid;grid-template-columns:1.05fr .95fr;gap:18px;margin-top:20px}
.dw-chart{height:120px;display:flex;align-items:flex-end;gap:3px;border-bottom:1px solid #CBD5E1;padding-top:8px;margin:10px 0}
.dw-bar{flex:1;min-width:2px;background:#CBD5E1;border-radius:3px 3px 0 0}
.dw-bar.reached{background:#0D9488}
.dw-bar.goalbar{background:#E11D48}
.dw-twrap{overflow:auto;max-height:460px;margin-top:12px;border:1px solid #E2E8F0;border-radius:12px}
.dw-tbl{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;font-size:14px}
.dw-tbl th,.dw-tbl td{padding:9px 12px;text-align:right;border-bottom:1px solid #EEF2F6;white-space:nowrap}
.dw-tbl th:first-child,.dw-tbl td:first-child{text-align:left}
.dw-tbl thead th{position:sticky;top:0;background:#F8FAFC;color:#475569;font-size:12px;text-transform:uppercase;letter-spacing:.04em;z-index:1}
.dw-tbl tbody tr:nth-child(even){background:#FAFCFF}
.dw-tbl tbody tr.current{background:#F0FDFA}
.dw-tbl tbody tr.goal{background:#FFF1F2;font-weight:700}
.dw-tbtn{color:#BE123C;background:none;border:0;padding:3px 0;font-size:13px;font-weight:700;cursor:pointer}
.dw-tbtn:hover{text-decoration:underline}
.dw-faq details{border-top:1px solid #E2E8F0;padding:13px 0}
.dw-faq details:first-of-type{border-top:0}
.dw-faq summary{cursor:pointer;font-weight:700;font-size:16px;color:#0F172A}
.dw-faq p{margin:8px 0 0;font-size:15px;line-height:1.62;color:#334155}
.dw-src a{color:#BE123C;font-weight:600}
.dw-src li{margin:6px 0;font-size:15px;color:#334155}
[hidden]{display:none!important}
@media(max-width:860px){.dw-hero,.dw-layout,.dw-tgrid{grid-template-columns:1fr}.dw-profiles{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:480px){.dw-fields,.dw-metrics{grid-template-columns:1fr}}
</style>"""

COPY = {
    "en": {
        "title": "Dawn of War 4 Last Stand XP Calculator (Lv.1–30) — BuffForge",
        "desc": "Calculate Dawn of War IV Last Stand XP to any commander level (1–30, 251,010 max), plan runs and playtime across 20 waves, and track 5 commanders.",
        "eyebrow": "Warhammer 40,000 · Dawn of War IV",
        "h1": "Last Stand XP & Level Planner",
        "lede": "Know exactly how much XP you need for your next wargear unlock or level 30. Estimate remaining runs and playtime from your own match results, or compare wave 1–20 reward scenarios across all five launch commanders.",
        "pills": ["30 commander levels", "251,010 XP to max", "20 survival waves", "Patch 1.0.3 checked"],
        "plan_h": "Plan your progression",
        "plan_sub": "Select a commander and enter your current level and XP.",
        "cmd_lbl": "Commander",
        "cmd_opts": [
            "Cyrus — Captain (Space Marines)",
            "Ezrael — Chaplain (Space Marines)",
            "Gorgutz — Warboss (Orks)",
            "Thothmek — Chronomancer (Necrons)",
            "Potentia-Delta-9 — Technoarcheologist (Adeptus Mechanicus)",
        ],
        "cur_lv": "Current level",
        "goal_lv": "Target level",
        "within_lbl": "XP earned toward the next level",
        "method_lbl": "Run reward method",
        "m_manual": "Actual average XP",
        "m_wave": "Wave estimate",
        "gain_lbl": "Average total XP per run",
        "gain_help": "Use Total XP from your match results, including bonuses. 3,500 is an editable example, not a game-wide average.",
        "wave_lbl": "Last wave completed",
        "bonus_lbl": "Estimated XP bonus (%)",
        "bonus_help": "Enter an effective total bonus from your results (e.g., players report Thothmek's lv.15 +10% team XP aura or Potentia-Delta-9's +20% commander item). Does not assume bonuses stack.",
        "mins_lbl": "Minutes per run",
        "hrs_lbl": "Play hours per day",
        "copy": "Copy plan",
        "share": "Share link",
        "reset": "Reset commander",
        "reset_confirm": "Click again to confirm reset",
        "res_h": "Your XP estimate",
        "rem_lbl": "XP remaining to target",
        "runs_lbl": "Estimated runs", "runs_sub": "Rounded up",
        "time_lbl": "Estimated playtime", "time_sub": "Excludes lobby time",
        "rate_lbl": "XP per hour", "rate_sub": "Based on your inputs",
        "days_lbl": "Calendar days", "days_sub": "At your daily play budget",
        "earned_lbl": "Total XP earned",
        "next_lbl": "Next level XP remaining",
        "note": "XP thresholds are verified community data (patch 1.0.3). Runs and playtime are estimates, not guaranteed rewards. Each commander progresses separately.",
        "log_h": "Record a completed run",
        "log_sub": "Add actual Total XP from the results screen to this commander's saved progress.",
        "log_lbl": "Actual XP earned",
        "log_btn": "Add XP",
        "prof_h": "Commander progress",
        "prof_sub": "Switch between all five launch commanders. Your entered progress stays in this browser locally.",
        "xp_h": "Level 1–30 XP chart",
        "xp_sub": "Cumulative XP and the amount needed from the previous level. Click Set target to plan directly.",
        "xp_th": ["Level", "XP for level", "Total XP", "Plan"],
        "set_target": "Set target",
        "wave_h": "Last Stand wave XP",
        "wave_sub": "Base reward for the last wave you cleared. These are cumulative milestones per run, not amounts to add together.",
        "wave_th": ["Last cleared", "Base XP", "Plan"],
        "use_wave": "Use wave",
        "wave_note": "A defeat during wave 12 after clearing wave 11 uses the wave 11 base reward (1,850 XP). Bonus XP and match scoring can change the final total.",
        "faq_h": "How Last Stand XP works",
        "faq_intro": "Choose a target level, subtract the XP you already earned, then divide the remaining amount by your expected Total XP per run.",
        "faq": [
            ("How much XP do I need to reach level 30?", "Starting at level 1, a commander needs 251,010 XP. For example, at the start of level 15 (59,810 XP), 191,200 XP remains to reach level 30."),
            ("How many full clears are needed from level 1?", "At 5,100 base XP per Wave 20 full clear with no bonus, the estimate is 50 runs. With an assumed effective 60% bonus (8,160 XP per run), the estimate is 31 runs. Actual rewards can differ."),
            ("What does XP earned toward the next level mean?", "Enter only the XP earned since you reached your current level. For example, at level 2 with 300 XP toward level 3, your lifetime total is 900 XP. Do not enter your cumulative total into this field."),
            ("Does this tool read my Steam account?", "No. This is an independent manual planner that saves your entered commander progress locally in your browser. It never connects to Steam or modifies game files."),
            ("Why did I receive different XP than the wave estimate?", "The wave scenario uses the base wave reward multiplied by your entered effective bonus. Match scoring, bonus wargear (such as team XP auras), and exact wave cleared affect your real Total XP."),
        ],
        "src_h": "Data sources & methodology",
        "src_sub": "Reference check: December 4, 2026 · Independent community data cross-checked across four live databases.",
        "src_p": "Level 1–30 thresholds and Wave 1–20 base rewards were cross-checked against live community databases reporting patch 1.0.3. Published numbers may change in future patches.",
        "formula": "Formula: remaining XP = max(0, target threshold − current threshold − within-level XP). Estimated runs = ceiling(remaining XP ÷ reward per run). Wave scenario reward = floor(base XP × (1 + bonus ÷ 100)). Calendar days = ceiling(estimated playtime ÷ daily play hours).",
        "js": {
            "factions": ["Space Marines", "Space Marines", "Orks", "Necrons", "Adeptus Mechanicus"],
            "lv_fmt": "Level ", "wave_fmt": "Wave ", "full_clear": " (full clear)",
            "max_reached": "Maximum level reached.", "within_help": "Enter 0–{max} XP (not your lifetime total).",
            "wave_help": "Wave {w} base reward: {base} XP", "wave_est": " · estimated total: {tot} XP",
            "err_within": "Enter valid XP within the current level.",
            "err_reward": "Enter a valid run reward or bonus.",
            "err_time": "Enter valid run minutes and daily hours.",
            "max_lv": "Max level", "target_xp": "target XP",
            "saved_ok": "Progress saved locally on this device.",
            "saved_no": "Local storage unavailable; progress lasts until this tab closes.",
            "reset_done": "Commander progress reset.",
            "log_err": "Enter a positive whole XP amount.",
            "log_ok": "Recorded {add} XP. Now level {lv}.",
            "log_cap": " XP capped at level 30.",
            "copied": "Plan copied to clipboard.",
            "copy_err": "Clipboard unavailable in this browser.",
            "h_unit": " h",
        },
    },
    "ru": {
        "title": "Калькулятор опыта Last Stand в Dawn of War 4 (уровни 1–30) — BuffForge",
        "desc": "Рассчитайте опыт (XP) до любого уровня командира в Warhammer 40,000: Dawn of War IV (Last Stand). Полная таблица уровней 1–30 (251 010 XP), награды за 20 волн и расчёт числа забегов.",
        "eyebrow": "Warhammer 40,000 · Dawn of War IV",
        "h1": "Калькулятор опыта Last Stand (1–30 ур.)",
        "lede": "Точно посчитайте, сколько XP осталось до нужного снаряжения или 30-го уровня. Оцените число забегов и время игры по своим реальным матчам или сравните награды за 1–20 волны для всех 5 стартовых командиров.",
        "pills": ["30 уровней командира", "251 010 XP до максимума", "20 волн выживания", "Проверено на патче 1.0.3"],
        "plan_h": "Настройка прогресса",
        "plan_sub": "Выберите командира и укажите текущий уровень и опыт.",
        "cmd_lbl": "Командир",
        "cmd_opts": [
            "Cyrus — Captain (Space Marines)",
            "Ezrael — Chaplain (Space Marines)",
            "Gorgutz — Warboss (Orks)",
            "Thothmek — Chronomancer (Necrons)",
            "Potentia-Delta-9 — Technoarcheologist (Adeptus Mechanicus)",
        ],
        "cur_lv": "Текущий уровень",
        "goal_lv": "Целевой уровень",
        "within_lbl": "Накоплено XP внутри текущего уровня",
        "method_lbl": "Способ расчёта награды за забег",
        "m_manual": "Свой средний XP",
        "m_wave": "Расчёт по волне",
        "gain_lbl": "Средний итоговый XP за забег",
        "gain_help": "Укажите итоговый Total XP с экрана результатов матча (включая бонусы). 3 500 — редактируемый пример.",
        "wave_lbl": "Последняя пройденная волна",
        "bonus_lbl": "Бонус к опыту (%)",
        "bonus_help": "Укажите эффективный бонус из ваших результатов (например, игроки отмечают ауру Thothmek +10% XP на 15 ур. и предмет Potentia-Delta-9 на +20% XP).",
        "mins_lbl": "Минут на один забег",
        "hrs_lbl": "Часов игры в день",
        "copy": "Скопировать план",
        "share": "Ссылка на план",
        "reset": "Сбросить командира",
        "reset_confirm": "Нажмите ещё раз для сброса",
        "res_h": "Ваш расчёт опыта",
        "rem_lbl": "Осталось XP до цели",
        "runs_lbl": "Примерно забегов", "runs_sub": "С округлением вверх",
        "time_lbl": "Время в матчах", "time_sub": "Без учёта лобби",
        "rate_lbl": "XP в час", "rate_sub": "По вашим параметрам",
        "days_lbl": "Календарных дней", "days_sub": "При вашем дневном лимите",
        "earned_lbl": "Всего набрано XP",
        "next_lbl": "До следующего уровня",
        "note": "Пороги уровней сверены по открытым базам (патч 1.0.3). Число забегов и время — расчётная оценка. У каждого командира отдельный прогресс.",
        "log_h": "Записать пройденный забег",
        "log_sub": "Добавьте реальный Total XP с экрана итогов к сохранённому прогрессу командира.",
        "log_lbl": "Получено XP за матч",
        "log_btn": "Добавить XP",
        "prof_h": "Прогресс командиров",
        "prof_sub": "Переключайтесь между всеми пятью стартовыми командирами — данные сохраняются локально в браузере.",
        "xp_h": "Таблица опыта (уровни 1–30)",
        "xp_sub": "Накопительный XP и шаг от предыдущего уровня. Нажмите «Выбрать», чтобы задать цель.",
        "xp_th": ["Уровень", "XP на уровень", "Всего XP", "Цель"],
        "set_target": "Выбрать",
        "wave_h": "Базовый опыт за волны (1–20)",
        "wave_sub": "Базовая награда за последнюю полностью пройденную волну (не суммируются между собой).",
        "wave_th": ["Пройдена волна", "Базовый XP", "Расчёт"],
        "use_wave": "Подставить",
        "wave_note": "Поражение на 12-й волне после зачистки 11-й даёт базовую награду 11-й волны (1 850 XP). Итоговый XP зависит от бонусов и счёта.",
        "faq_h": "Как работает опыт в Last Stand",
        "faq_intro": "Выберите целевой уровень, вычтите уже набранный опыт и разделите остаток на ваш ожидаемый XP за забег.",
        "faq": [
            ("Сколько всего XP нужно до 30 уровня?", "С 1-го до 30-го уровня командиру нужно 251 010 XP. Например, в начале 15-го уровня (59 810 XP) до максимума остаётся 191 200 XP."),
            ("Сколько полных зачисток (20 волн) нужно с 1 уровня?", "При базовых 5 100 XP без бонусов потребуется 50 полных забегов. При эффективном бонусе +60% (8 160 XP) — 31 забег."),
            ("Что вводить в поле «Накоплено XP внутри текущего уровня»?", "Только опыт, полученный после взятия текущего уровня, а не общую сумму за всё время игры."),
            ("Подключается ли калькулятор к моему аккаунту Steam?", "Нет. Это независимый ручной планировщик: прогресс хранится только в вашем браузере."),
            ("Почему в матче выпало меньше или больше XP, чем в расчёте по волне?", "Расчёт по волне умножает базовую награду на введённый бонус; на итог влияют счёт матча и бонусная экипировка."),
        ],
        "src_h": "Источники данных и формула",
        "src_sub": "Проверка данных: 4 декабря 2026 · Сверено по четырём открытым базам сообщества.",
        "src_p": "Пороги уровней 1–30 и награды за 20 волн сверены с актуальными базами по патчу 1.0.3. В будущих патчах значения могут меняться.",
        "formula": "Формула: остаток XP = max(0, порог цели − порог текущего уровня − накоплено внутри уровня). Забеги = ceil(остаток ÷ XP за забег). Награда по волне = floor(база × (1 + бонус ÷ 100)).",
        "js": {
            "factions": ["Space Marines", "Space Marines", "Orks", "Necrons", "Adeptus Mechanicus"],
            "lv_fmt": "Уровень ", "wave_fmt": "Волна ", "full_clear": " (полная зачистка)",
            "max_reached": "Достигнут максимальный уровень.", "within_help": "Введите 0–{max} XP (не общую сумму).",
            "wave_help": "База волны {w}: {base} XP", "wave_est": " · с бонусом: {tot} XP",
            "err_within": "Введите корректный XP внутри текущего уровня.",
            "err_reward": "Введите корректную награду или бонус.",
            "err_time": "Введите корректное время забега и часов в день.",
            "max_lv": "Макс. уровень", "target_xp": "до цели",
            "saved_ok": "Прогресс сохранён локально в этом браузере.",
            "saved_no": "Локальное хранилище недоступно; данные сохранятся до закрытия вкладки.",
            "reset_done": "Прогресс командира сброшен.",
            "log_err": "Введите положительное целое число XP.",
            "log_ok": "Записано {add} XP. Теперь уровень {lv}.",
            "log_cap": " Достигнут потолок 30 уровня.",
            "copied": "План скопирован в буфер обмена.",
            "copy_err": "Буфер обмена недоступен в этом браузере.",
            "h_unit": " ч",
        },
    },
}


def build_lang(lang):
    c = COPY[lang]
    is_ru = (lang == "ru")
    canon = "/dawn-of-war-4/last-stand-xp-calculator/" if not is_ru else "/ru/dawn-of-war-4/last-stand-xp-calculator/"
    alt = {"en": "/dawn-of-war-4/last-stand-xp-calculator/", "ru": "/ru/dawn-of-war-4/last-stand-xp-calculator/"}
    hub_href = "/dawn-of-war-4/" if not is_ru else "/ru/dawn-of-war-4/"
    home_lbl = "Home" if not is_ru else "Главная"
    home_href = "/" if not is_ru else "/ru/"

    cmd_opts = "".join(f'<option value="{i}">{lbl}</option>' for i, lbl in enumerate(c["cmd_opts"]))
    lv_opts = "".join(f'<option value="{i}">{c["js"]["lv_fmt"]}{i}</option>' for i in range(1, 31))
    goal_opts = "".join(f'<option value="{i}"{" selected" if i == 30 else ""}>{c["js"]["lv_fmt"]}{i}</option>' for i in range(1, 31))
    wave_opts = "".join(
        f'<option value="{i}"{" selected" if i == 20 else ""}>{c["js"]["wave_fmt"]}{i}{c["js"]["full_clear"] if i == 20 else ""}</option>'
        for i in range(1, 21)
    )

    xp_rows = "".join(
        f'<tr data-level="{lv}"><th scope="row">{lv}</th><td>{(0 if lv == 1 else XP[lv] - XP[lv - 1]):,}</td>'
        f'<td>{XP[lv]:,}</td><td><button class="dw-tbtn target" data-target="{lv}" type="button">{c["set_target"]}</button></td></tr>'
        for lv in range(1, 31)
    )
    wave_rows = "".join(
        f'<tr><th scope="row">{c["js"]["wave_fmt"]}{w}</th><td>{WAVE[w]:,}</td>'
        f'<td><button class="dw-tbtn waveTarget" data-wave="{w}" type="button">{c["use_wave"]}</button></td></tr>'
        for w in range(1, 21)
    )
    faq_html = "".join(
        f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(c["faq"])
    )
    pills_html = "".join(f'<span class="dw-pill">{p}</span>' for p in c["pills"])

    js_cfg = json.dumps({
        "xp": XP, "wave": WAVE, "s": c["js"],
        "resetLbl": c["reset"], "resetConfirm": c["reset_confirm"],
    }, ensure_ascii=False)

    script = f"""<script>
(function(){{
  var CFG={js_cfg};
  var XP=CFG.xp, WAVE=CFG.wave, S=CFG.s;
  var names=['Cyrus','Ezrael','Gorgutz','Thothmek','Potentia-Delta-9'], factions=S.factions;
  var $=function(id){{return document.getElementById(id);}};
  var fmt=function(n){{return n.toLocaleString('en-US',{{maximumFractionDigits:1}});}};
  var key='buffforge-dow4-xp-v1';
  var defaults=function(){{return {{level:1,within:0,goal:30}};}};
  var profiles=names.map(defaults), active=0, mode='manual', storage=true, last=null, resetArmed=false;

  function validProfile(p){{
    return p&&Number.isInteger(p.level)&&p.level>=1&&p.level<=30&&Number.isInteger(p.within)&&p.within>=0&&p.within<=(p.level===30?0:XP[p.level+1]-XP[p.level]-1)&&Number.isInteger(p.goal)&&p.goal>=1&&p.goal<=30;
  }}
  try{{
    var saved=JSON.parse(localStorage.getItem(key)||'null');
    if(saved&&Array.isArray(saved.profiles)&&saved.profiles.length===5){{
      profiles=saved.profiles.map(function(p){{return validProfile(p)?p:defaults();}});
      if(Number.isInteger(saved.active)&&saved.active>=0&&saved.active<5) active=saved.active;
    }}
  }}catch(e){{storage=false;}}

  function save(){{
    try{{localStorage.setItem(key,JSON.stringify({{profiles:profiles,active:active}}));}}catch(e){{storage=false;}}
    $('storageNote').textContent=storage?S.saved_ok:S.saved_no;
  }}
  function num(id,min,max,isInt){{
    var v=$(id).valueAsNumber;
    if(!Number.isFinite(v)||v<min||v>max||(isInt&&!Number.isInteger(v))) return null;
    return v;
  }}
  function setText(id,t){{$(id).textContent=t;}}
  function disarmReset(){{resetArmed=false;$('reset').textContent=CFG.resetLbl;$('reset').classList.remove('warn');}}
  function setMode(v){{
    mode=v;
    $('manualMode').setAttribute('aria-pressed',String(v==='manual'));
    $('waveMode').setAttribute('aria-pressed',String(v==='wave'));
    $('manualFields').hidden=v!=='manual';
    $('waveFields').hidden=v!=='wave';
    update();
  }}
  function renderProfiles(){{
    $('profiles').innerHTML=profiles.map(function(p,i){{
      return '<button class="dw-profile" type="button" data-profile="'+i+'" aria-pressed="'+(i===active)+'"><strong>'+names[i]+'</strong><small>'+factions[i]+'</small><b>Lv. '+p.level+'</b><small>'+fmt(XP[p.level]+p.within)+' / '+fmt(XP[30])+' XP</small></button>';
    }}).join('');
  }}
  function update(){{
    var lv=Number($('level').value), goal=Number($('goal').value), max=lv===30?0:XP[lv+1]-XP[lv]-1;
    $('within').max=max; $('within').disabled=lv===30;
    if(lv===30) $('within').value=0;
    setText('withinHelp', lv===30?S.max_reached:S.within_help.replace('{{max}}',fmt(max)));
    var within=num('within',0,max,true);
    var gain=mode==='manual'?num('gain',1,10000000,true):null;
    var w=Number($('wave').value), bonus=num('bonus',0,1000);
    var reward=mode==='manual'?gain:(bonus===null?null:Math.floor(WAVE[w]*(1+bonus/100)+1e-8));
    var mins=num('minutes',0.1,1440), hours=num('hours',0.1,24);
    var wHelp=S.wave_help.replace('{{w}}',w).replace('{{base}}',fmt(WAVE[w]));
    if(reward!==null&&mode!=='manual') wHelp+=S.wave_est.replace('{{tot}}',fmt(reward));
    setText('waveHelp',wHelp+'.');

    var errors=[];
    if(within===null) errors.push(S.err_within);
    if(reward===null||reward<1) errors.push(S.err_reward);
    if(mins===null||hours===null) errors.push(S.err_time);
    setText('error',errors.join(' '));
    if(within!==null){{profiles[active]={{level:lv,within:within,goal:goal}};save();}}
    renderProfiles();
    document.querySelectorAll('[data-level]').forEach(function(tr){{
      tr.classList.toggle('current',Number(tr.dataset.level)===lv);
      tr.classList.toggle('goal',Number(tr.dataset.level)===goal);
    }});
    $('chart').innerHTML=XP.slice(1).map(function(x,i){{
      var cls=(i+1===goal?'goalbar':(i+1<=lv?'reached':''));
      return '<div class="dw-bar '+cls+'" title="Lv.'+(i+1)+': '+fmt(x)+' XP" style="height:'+Math.max(2,x/XP[30]*100)+'%"></div>';
    }}).join('');
    if(errors.length){{
      last=null;
      ['remain','runs','time','rate','days','earned','next','progressText','pct'].forEach(function(i){{setText(i,'—');}});
      $('fill').style.width='0%'; $('progress').setAttribute('aria-valuenow','0');
      $('copy').disabled=true; $('add').disabled=within===null; return;
    }}
    var total=XP[lv]+within, remaining=Math.max(0,XP[goal]-total);
    var runs=Math.ceil(remaining/reward), time=runs*mins/60, rate=reward*60/mins;
    var days=Math.ceil(time/hours), pct=XP[goal]===0?100:Math.min(100,total/XP[goal]*100);
    last={{lv:lv,goal:goal,total:total,remaining:remaining,runs:runs,time:time,reward:reward,days:days}};
    setText('remain',fmt(remaining)+' XP');
    setText('runs',fmt(runs));
    setText('time',fmt(time)+S.h_unit);
    setText('rate',fmt(rate));
    setText('days',fmt(days));
    setText('earned',fmt(total)+' XP');
    setText('next',lv===30?S.max_lv:fmt(XP[lv+1]-total)+' XP');
    setText('progressText',fmt(Math.min(total,XP[goal]))+' / '+fmt(XP[goal])+' '+S.target_xp);
    setText('pct',fmt(pct)+'%');
    $('fill').style.width=pct+'%'; $('progress').setAttribute('aria-valuenow',String(Math.round(pct)));
    $('copy').disabled=false; $('add').disabled=lv===30;
  }}
  function load(){{
    disarmReset();
    var p=profiles[active];
    $('hero').value=active; $('level').value=p.level; $('within').value=p.within; $('goal').value=p.goal;
    update();
  }}
  $('level').addEventListener('change',function(){{$('within').value=0;if(Number($('goal').value)<Number($('level').value))$('goal').value=$('level').value;update();}});
  ['goal','within','gain','wave','bonus','minutes','hours'].forEach(function(i){{$(i).addEventListener('input',update);}});
  $('hero').addEventListener('change',function(){{active=Number($('hero').value);load();}});
  $('manualMode').addEventListener('click',function(){{setMode('manual');}});
  $('waveMode').addEventListener('click',function(){{setMode('wave');}});
  $('profiles').addEventListener('click',function(e){{var b=e.target.closest('[data-profile]');if(b){{active=Number(b.dataset.profile);load();}}}});
  document.querySelectorAll('.target').forEach(function(b){{b.addEventListener('click',function(){{$('goal').value=b.dataset.target;update();$('calculator').scrollIntoView({{behavior:'smooth'}});}});}});
  document.querySelectorAll('.waveTarget').forEach(function(b){{b.addEventListener('click',function(){{$('wave').value=b.dataset.wave;setMode('wave');$('calculator').scrollIntoView({{behavior:'smooth'}});}});}});
  $('reset').addEventListener('click',function(){{
    if(!resetArmed){{resetArmed=true;$('reset').textContent=CFG.resetConfirm;$('reset').classList.add('warn');return;}}
    profiles[active]=defaults(); load(); setText('status',S.reset_done);
  }});
  $('add').addEventListener('click',function(){{
    var a=num('actual',1,10000000,true), p=profiles[active];
    if(a===null){{setText('logstatus',S.log_err);return;}}
    var old=XP[p.level]+p.within, total=Math.min(XP[30],old+a), lv=30;
    while(lv>1&&XP[lv]>total) lv--;
    profiles[active]={{level:lv,within:total-XP[lv],goal:p.goal}};
    $('actual').value=''; load();
    setText('logstatus',S.log_ok.replace('{{add}}',fmt(total-old)).replace('{{lv}}',lv)+(total<old+a?S.log_cap:''));
  }});
  $('copy').addEventListener('click',function(){{
    if(!last) return;
    var t='Dawn of War IV Last Stand — '+names[active]+'\\nLevel '+last.lv+' -> '+last.goal+'\\nXP remaining: '+fmt(last.remaining)+'\\nReward/run: '+fmt(last.reward)+' XP\\nRuns: '+last.runs+'\\nPlaytime: '+fmt(last.time)+' h\\nBuffForge';
    if(navigator.clipboard&&navigator.clipboard.writeText){{
      navigator.clipboard.writeText(t).then(function(){{setText('status',S.copied);}},function(){{setText('status',S.copy_err);}});
    }}else{{
      var area=document.createElement('textarea');area.value=t;document.body.appendChild(area);area.select();
      var ok=false;try{{ok=document.execCommand('copy');}}catch(e){{}}area.remove();
      setText('status',ok?S.copied:S.copy_err);
    }}
  }});

  (function loadQuery(){{
    try{{
      var q=new URLSearchParams(window.location.search);
      if(!q.has('c')&&!q.has('lv')) return;
      var ci=parseInt(q.get('c'),10); if(ci>=0&&ci<5) active=ci;
      var lv=parseInt(q.get('lv'),10), g=parseInt(q.get('g'),10), w=parseInt(q.get('w'),10);
      if(lv>=1&&lv<=30) profiles[active].level=lv;
      if(g>=1&&g<=30) profiles[active].goal=g;
      if(w>=0) profiles[active].within=w;
      if(q.get('m')==='wave') mode='wave';
      if(q.has('wv')) $('wave').value=q.get('wv');
      if(q.has('b')) $('bonus').value=q.get('b');
      if(q.has('xp')) $('gain').value=q.get('xp');
    }}catch(e){{}}
  }})();
  $('shareLink').addEventListener('click',function(){{
    var p=profiles[active];
    var q=new URLSearchParams({{c:active,lv:p.level,w:p.within,g:p.goal,m:mode,wv:$('wave').value,b:$('bonus').value,xp:$('gain').value}});
    var u=window.location.origin+window.location.pathname+'?'+q.toString();
    try{{window.history.replaceState(null,'',u);}}catch(e){{}}
    if(navigator.clipboard&&navigator.clipboard.writeText){{
      navigator.clipboard.writeText(u).then(function(){{setText('status',S.copied);}},function(){{setText('status',S.copy_err);}});
    }}else{{setText('status',u);}}
  }});
  if(mode==='wave'){{setMode('wave');}}
  load();
}})();
</script>"""

    body = (
        f'{STYLE}<main id="main" class="dw-wrap">'
        + crumbs_html(lang, [("Dawn of War IV", hub_href), (c["h1"], None)])
        + '<section class="dw-hero"><div>'
        + f'<span class="dw-eyebrow">{c["eyebrow"]}</span>'
        + f'<h1>{c["h1"]}</h1><p>{c["lede"]}</p>'
        + f'<div class="dw-pills">{pills_html}</div></div>'
        + '<div class="dw-art"><img src="/assets/games/dawn-of-war-4-wide.jpg" alt="Warhammer 40,000: Dawn of War IV"></div></section>'

        + '<div class="dw-layout" id="calculator">'
        + f'<section class="dw-panel"><h2>{c["plan_h"]}</h2><p class="dw-sub">{c["plan_sub"]}</p>'
        + '<div class="dw-fields">'
        + f'<div class="dw-wide"><label for="hero">{c["cmd_lbl"]}</label><select id="hero">{cmd_opts}</select></div>'
        + f'<div><label for="level">{c["cur_lv"]}</label><select id="level">{lv_opts}</select></div>'
        + f'<div><label for="goal">{c["goal_lv"]}</label><select id="goal">{goal_opts}</select></div>'
        + f'<div class="dw-wide"><label for="within">{c["within_lbl"]}</label><input id="within" type="number" min="0" step="1" value="0" aria-describedby="withinHelp"><p class="dw-help" id="withinHelp"></p></div>'
        + '</div><div class="dw-line"></div>'
        + f'<label>{c["method_lbl"]}</label>'
        + f'<div class="dw-seg" role="group"><button id="manualMode" type="button" aria-pressed="true">{c["m_manual"]}</button>'
        + f'<button id="waveMode" type="button" aria-pressed="false">{c["m_wave"]}</button></div>'
        + '<div class="dw-fields">'
        + f'<div class="dw-wide" id="manualFields"><label for="gain">{c["gain_lbl"]}</label><input id="gain" type="number" min="1" max="10000000" step="1" value="3500"><p class="dw-help">{c["gain_help"]}</p></div>'
        + f'<div class="dw-wide" id="waveFields" hidden><div class="dw-fields"><div><label for="wave">{c["wave_lbl"]}</label><select id="wave">{wave_opts}</select></div>'
        + f'<div><label for="bonus">{c["bonus_lbl"]}</label><input id="bonus" type="number" min="0" max="1000" step="0.1" value="0"></div></div>'
        + f'<p class="dw-help" id="waveHelp"></p><p class="dw-help">{c["bonus_help"]}</p></div>'
        + f'<div><label for="minutes">{c["mins_lbl"]}</label><input id="minutes" type="number" min="0.1" max="1440" step="0.1" value="25"></div>'
        + f'<div><label for="hours">{c["hrs_lbl"]}</label><input id="hours" type="number" min="0.1" max="24" step="0.1" value="2"></div>'
        + '</div><p class="dw-err" id="error" role="alert"></p>'
        + f'<div class="dw-actions"><button class="dw-btn pri" id="copy" type="button">{c["copy"]}</button><button class="dw-btn" id="shareLink" type="button">{c["share"]}</button>'
        + f'<button class="dw-btn" id="reset" type="button">{c["reset"]}</button></div>'
        + '<p class="dw-status" id="status" aria-live="polite"></p></section>'

        + f'<section class="dw-panel dw-res"><div class="dw-res-top"><h2>{c["res_h"]}</h2><span>LIVE RESULT</span></div>'
        + f'<div aria-live="polite"><div class="dw-big" id="remain">—</div><div class="dw-sub" style="margin-bottom:0">{c["rem_lbl"]}</div>'
        + '<div class="dw-prog" role="progressbar" id="progress" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><div class="dw-fill" id="fill"></div></div>'
        + '<div class="dw-between"><span id="progressText">—</span><span id="pct">—</span></div>'
        + '<div class="dw-metrics">'
        + f'<div class="dw-metric"><span>{c["runs_lbl"]}</span><b id="runs">—</b><small>{c["runs_sub"]}</small></div>'
        + f'<div class="dw-metric"><span>{c["time_lbl"]}</span><b id="time">—</b><small>{c["time_sub"]}</small></div>'
        + f'<div class="dw-metric"><span>{c["rate_lbl"]}</span><b id="rate">—</b><small>{c["rate_sub"]}</small></div>'
        + f'<div class="dw-metric"><span>{c["days_lbl"]}</span><b id="days">—</b><small>{c["days_sub"]}</small></div>'
        + '</div>'
        + f'<div class="dw-between"><span>{c["earned_lbl"]}</span><strong id="earned">—</strong></div>'
        + f'<div class="dw-between"><span>{c["next_lbl"]}</span><strong id="next">—</strong></div>'
        + f'<p class="dw-note">{c["note"]}</p></div><div class="dw-line"></div>'
        + f'<h3 style="margin:0 0 6px;font-size:16.5px">{c["log_h"]}</h3><p class="dw-sub">{c["log_sub"]}</p>'
        + f'<div class="dw-fields"><div><label for="actual">{c["log_lbl"]}</label><input id="actual" type="number" min="1" max="10000000" step="1" placeholder="2590"></div>'
        + f'<div style="align-self:end"><button type="button" class="dw-btn" id="add" style="width:100%;min-height:44px">{c["log_btn"]}</button></div></div>'
        + '<p class="dw-status" id="logstatus" aria-live="polite"></p></section></div>'

        + f'<section class="dw-panel dw-sec"><h2>{c["prof_h"]}</h2><p class="dw-sub">{c["prof_sub"]}</p>'
        + '<div class="dw-profiles" id="profiles"></div><p class="dw-help" id="storageNote"></p></section>'

        + '<div class="dw-tgrid">'
        + f'<section class="dw-panel" id="xp-chart"><h2>{c["xp_h"]}</h2><p class="dw-sub">{c["xp_sub"]}</p>'
        + '<div class="dw-chart" id="chart" aria-hidden="true"></div>'
        + '<div class="dw-between"><span>Lv. 1</span><span>Lv. 15</span><span>Lv. 30</span></div>'
        + '<div class="dw-twrap"><table class="dw-tbl"><thead><tr>'
        + "".join(f'<th scope="col">{h}</th>' for h in c["xp_th"])
        + f'</tr></thead><tbody>{xp_rows}</tbody></table></div></section>'
        + f'<section class="dw-panel" id="wave-chart"><h2>{c["wave_h"]}</h2><p class="dw-sub">{c["wave_sub"]}</p>'
        + '<div class="dw-twrap"><table class="dw-tbl"><thead><tr>'
        + "".join(f'<th scope="col">{h}</th>' for h in c["wave_th"])
        + f'</tr></thead><tbody>{wave_rows}</tbody></table></div>'
        + f'<p class="dw-note">{c["wave_note"]}</p></section></div>'

        + ('<section class="dw-panel dw-sec" id="ingame-ui"><h2>' + ('Экран начисления опыта Last Stand в игре' if lang == 'ru' else 'In-Game Last Stand Post-Match XP Breakdown') + '</h2><figure style="margin:12px 0 0;background:var(--surface,#fff);border:1px solid var(--line,#e2e8f0);border-radius:12px;overflow:hidden;max-width:860px"><img src="/assets/dow4/last-stand-wave9-xp.webp" alt="' + ('Экран результатов Dawn of War IV Last Stand (Волна 9): 1250 базового XP + 30% бонуса за очки (+380 XP) = 1630 XP' if lang == 'ru' else 'Dawn of War IV Last Stand Wave 9 progression screen showing 1,250 base XP plus 30% Score Bonus (+380 XP) totaling 1,630 XP for Technoarcheologist Lv.7') + '" width="979" height="535" loading="lazy" style="display:block;width:100%;height:auto"><figcaption style="padding:11px 14px;font-size:13px;line-height:1.55;color:var(--muted,#475569)"><strong style="display:block;color:var(--ink,#0f172a);margin-bottom:3px">' + ('Волна 9: базовый опыт 1 250 XP + бонус за счёт 30% (+380 XP) = 1 630 XP' if lang == 'ru' else 'Wave 9 Example: 1,250 Base XP + 30% Score Bonus (+380 XP) = 1,630 Total XP') + '</strong>'+ ('На экране прогресса Last Stand (Technoarcheologist ур. 7: 914 / 3 660 XP) видно, как итоговый опыт складывается из базовой награды волны и процента за набранные очки.' if lang == 'ru' else 'Real Dawn of War IV Last Stand post-match screen (Technoarcheologist Lv. 7, 914 / 3,660 XP) illustrating how Total XP combines Wave Base XP and the Score Bonus multiplier.')+ '</figcaption></figure></section>')
        + f'<section class="dw-panel dw-sec dw-faq" id="faq"><h2>{c["faq_h"]}</h2><p class="dw-sub">{c["faq_intro"]}</p>{faq_html}</section>'
        + f'<section class="dw-panel dw-sec dw-src" id="sources"><h2>{c["src_h"]}</h2><p class="dw-sub">{c["src_sub"]}</p>'
        + f'<p>{c["src_p"]}</p>'
        + '<ul>'
        + '<li><a href="https://dow4stats.com/last-stand/waves" target="_blank" rel="noopener noreferrer">DoW4 Stats — level &amp; wave XP reference (patch 1.0.3)</a></li>'
        + '<li><a href="https://www.dawnofwar4db.com/last-stand" target="_blank" rel="noopener noreferrer">Dawn of War 4 DB — level thresholds &amp; wave rewards</a></li>'
        + '<li><a href="https://xpjournal.com/dawn-of-war-4-last-stand/" target="_blank" rel="noopener noreferrer">XPJournal — Last Stand wave XP chart</a></li>'
        + '<li><a href="https://allthings.how/dawn-of-war-4-last-stand/" target="_blank" rel="noopener noreferrer">AllThings.How — level 1–30 XP requirements</a></li>'
        + '</ul>'
        + f'<p class="dw-help">{c["formula"]}</p></section></main>'
    )

    jl = [
        breadcrumb_jsonld(lang, [(home_lbl, home_href), ("Dawn of War IV", hub_href), (c["h1"], canon)]),
        {
            "@context": "https://schema.org", "@type": "WebApplication",
            "name": c["title"], "description": c["desc"], "url": BASE + canon,
            "applicationCategory": "GameApplication", "operatingSystem": "Web", "inLanguage": lang,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "publisher": {"@type": "Organization", "name": "BuffForge", "url": BASE},
        },
        {
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in c["faq"]
            ],
        },
    ]
    html_out = page(lang, c["title"], c["desc"], canon, alt, body, jsonld=jl, games=("dawn-of-war-4",), tail=script)
    out_path = os.path.join(ROOT, canon.lstrip("/"), "index.html")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("wrote", os.path.relpath(out_path, ROOT))


def main():
    build_lang("en")
    build_lang("ru")
    print("dow4 last stand xp calculator done")


if __name__ == "__main__":
    main()
