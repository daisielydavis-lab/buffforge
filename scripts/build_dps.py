#!/usr/bin/env python3
"""Build the Desktop Pension Squad Fusion Calculator V2 (EN + RU).

Official notes checked 20 Dec 2026 are v1.0.11. Fusion odds remain the
verified v1.0.9 Workshop table (https://dpsquad.wiki/workshop, Steam build
27112704, read 2026-12-09); v1.0.10/v1.0.11 did not change those rates.
Includes pre-v1.0.8 comparison (client v1.0.2, build 26611958) and Upgrade
Planner (target confidence calculator). No invented rows, no fabricated Soul prices.

Run:  cd <repo root> && python3 scripts/build_dps.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import BASE, breadcrumb_jsonld, crumbs_html, page  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

COPY = {
    "en": {
        "title": "DPS Fusion Calculator v1.0.11: Odds & Planner — BuffForge",
        "desc": "Desktop Pension Squad v1.0.11 client: 9-item fusion odds remain the verified v1.0.9 table (build 27112704) for all 10 brackets, with Upgrade Planner, pre-v1.0.8 diff, and Soul EV. Soul prices stay user-entered.",
        "crumb": "Fuse or Salvage Calculator",
        "kicker": "Desktop Pension Squad · Client v1.0.11",
        "h1": "DPS Fusion Calculator: v1.0.11 Odds, Upgrade Planner & Salvage",
        "lede": ("Nine unequipped items of the same category, rarity, and level bracket fuse into one. "
                 "Check fusion odds across all 10 brackets (v1.0.9 table, unchanged in v1.0.11), compare old vs. new patch rates, "
                 "plan how many items you need for 90%/95%/99% confidence, or compare expected Soul."),
        "pill": "Verified for client v1.0.12 (checked Dec 26, 2026)",
        "banner": ('Verified against <a href="https://dpsquad.wiki/workshop" target="_blank" rel="noopener noreferrer">DPSquad Wiki</a> '
                   '(game client <strong>v1.0.9, Steam build 27112704</strong>, read 9 Dec 2026). Official v1.0.11 notes checked 20 Dec 2026 did not change these fusion rates. '
                   'Includes the v1.0.8/v1.0.9 fusion buffs (Epic→Legendary raised to 80.00%/80.25%, Legendary→Immortal raised to 50.00%/50.17%) '
                   'with live comparison against the pre-v1.0.8 table (build 26611958). '
                   'Listed percentages are normalized so each roll sums to 100%. Soul salvage prices remain user-entered. '
                   '<a href="#faq">Source notes</a>.'),
        "batch_h": "Your batch",
        "bracket_l": "Level bracket",
        "rarity_l": "Input rarity",
        "rarity_help": "All nine items must share this rarity, one category, and this bracket. Unequip them first.",
        "stock_l": "How many items you have",
        "preset_9": "9 · one fuse",
        "target_l": "Target rarity",
        "target_help": "Chance of this rarity or higher across the fusions your stock allows.",
        "reset": "Reset",
        "copy": "Copy results",
        "results_h": "Results",
        "stat_fusions": "Complete fusions",
        "stat_leftover": "leftover items",
        "stat_expected": "Expected hits",
        "stat_expected_sub": "Average target-or-better items",
        "at_least_h": "At least one target hit",
        "at_least_init": "Set a batch to see the chance.",
        "diff_h": "v1.0.9 vs. pre-v1.0.8 odds",
        "planner_eyebrow": "UPGRADE PLANNER",
        "planner_h": "How many items do I need?",
        "planner_sub": "Pick your desired success probability for hitting your target rarity (or higher):",
        "planner_items": "Items needed",
        "planner_fusions": "Fusions",
        "planner_actual": "Actual chance",
        "planner_apply": "Use this stock",
        "planner_note": "Calculated for independent 9-item fusions without recycling outputs; no pity is modeled. High probability is not a guarantee.",
        "outcomes_h": "Possible outcomes (v1.0.9 table, current in v1.0.11)",
        "curve_h": "Chance over more fusions",
        "soul_sum": "Optional: compare Soul (enter sell prices)",
        "soul_help": "Salvage pays the item’s sell price in Soul. There is no single official “Soul table” — leave fields blank if you don’t know. Blank is unknown, not zero.",
        "soul_in_l": "Soul per input item",
        "soul_ph": "Sell price",
        "salvage_all": "Salvage all",
        "fuse_salvage": "Fuse, then salvage",
        "diff_l": "Difference",
        "enter_in": "Enter input value",
        "enter_out": "Enter output values",
        "decision_init": "Enter the input Soul value and every outcome’s Soul value for a comparison. Usefulness and Steam market prices are not included.",
        "faq_kicker": "Questions",
        "faq_h": "FAQ",
        "faq": [
            ("How do the v1.0.9 fusion odds hold up in client v1.0.11?",
             "Official Steam notes for v1.0.12 (Dec 24, 2026; checked Dec 26, 2026) did not mention any fusion rate changes. Epic → Legendary remains 80.00% (80.25% in the Lv. 10–20 bracket) and Legendary → Immortal remains 50.00% (50.17% in the Lv. 20–30 bracket), sourced from DPSquad Wiki build 27112704 (read Dec 9, 2026)."),
            ("How does the Upgrade Planner reach 96.10% in the default example?",
             "The Upgrade Planner models independent 9-item fusions with no recycling and no pity. For an 80.25% single-fusion chance, 2 fusions (18 input items) reach 1 − (1 − 0.8025)² = 96.10% cumulative probability."),
            ("Why are Soul salvage price fields blank by default?",
             "Soul prices depend on your live in-game sell values, so this calculator leaves them blank for user entry. Blank means unknown — never zero — so you only see a fuse-vs-salvage verdict after entering your own numbers."),
        ],
        "more_h": "More Desktop Pension Squad tools",
        "more_sr_href": "/desktop-pension-squad/supply-rush-calculator/",
        "more_sr_t": "Supply Rush Calculator (v1.0.10)",
        "more_sr_p": "Plan 720 Rush Points cap overflow, Gift Chests (5 pts/run) & Rudy 3,000-pt pet unlock ETA.",
        "more_wiki_href": "/desktop-pension-squad/wiki/",
        "more_wiki_t": "Wiki search",
        "more_wiki_p": "Search characters, skills, gear, and stages across the DPSquad fan wiki extract.",
        "more_hub_href": "/desktop-pension-squad/",
        "more_hub_t": "Desktop Pension Squad Hub",
        "more_hub_p": "All DPS tools, version notes, and quick links in one place.",
        "js": {
            "locale": "en-US",
            "noCube": "No unlock level required for this first bracket.",
            "unlockHero": "Unlocks at Hero Lv. {lv}. Output tier: {tier}.",
            "note15": "This recipe is for Lv. 15 Legendary gear only, not every item in the Lv. 10–15 bracket.",
            "note30": "This recipe is for Lv. 30 Immortal gear only, not every item in the Lv. 20–30 bracket.",
            "note40": "This recipe is for Lv. 40 Ascendant gear only, not every item in the Lv. 30–40 bracket.",
            "note50": "This recipe is for Lv. 50 Primordial gear only, not every item in the Lv. 40–50 bracket.",
            "orHigher": "{g} or higher",
            "caption": "Chance of {target} or better in {n} {fw}. Per-roll chance: {p}.",
            "fuse1": "fusion",
            "fuseN": "fusions",
            "fuseShort1": "fuse",
            "fuseShortN": "fuses",
            "footnote": "{stock} input items → {n} complete nine-piece {fw}. Independent draws assumed; v1.0.9 odds (unchanged in v1.0.11) normalized. No pity is modeled.",
            "expectedBatch": "Expected in this batch: {n}",
            "normalized": "normalized {p}",
            "diffChanged": "Updated in v1.0.8 / verified v1.0.9",
            "diffSame": "Unchanged from pre-v1.0.8 (verified identical in v1.0.9, build 27112704).",
            "diffOld": "Pre-v1.0.8",
            "diffNew": "v1.0.9",
            "diffSingle": "{from} → {to} (exact)",
            "diffTarget": "{target} or higher",
            "planItemsSub": "{n} × 9 items",
            "planFusionsSub": "independent rolls",
            "planActualSub": "at {goal}% target",
            "planApply": "Use {items} items in batch",
            "planImpossible": "Target cannot roll in this recipe.",
            "soulPer": "Soul per {g} output",
            "soulAria": "Soul salvage value of one {g} output item",
            "soulPh": "Sell price",
            "enterIn": "Enter input value",
            "enterOut": "Enter output values",
            "soulInit": "Enter the input Soul value and every outcome’s Soul value for a comparison. Blank fields are unknown, not zero. Item usefulness and Steam prices are excluded.",
            "soulFew": "Fewer than nine items: a fusion is not possible yet, so only salvage is modeled.",
            "soulEqual": "<strong>Equal expected Soul.</strong> Usefulness is not included — fuse if you want the higher-grade item.",
            "soulFuse": "<strong>Fusion leads by {d} expected Soul.</strong> This is an average, not a guarantee. Usefulness and Steam prices are excluded.",
            "soulSalvage": "<strong>Direct salvage leads by {d} Soul on average.</strong> Fusing may still be worthwhile if you want the higher-grade gear, not just Soul.",
            "resetDone": "Calculator reset.",
            "copied": "Results copied.",
            "copyFail": "Copy is blocked in this browser; select and copy the results manually.",
            "copyTitle": "DPS: Desktop Pension Squad — Fusion Calculator v1.0.11 (BuffForge)",
            "copySrc": "Source: dpsquad.wiki/workshop (game client v1.0.9, Steam build 27112704, read 9 Dec 2026; fusion rates unchanged in v1.0.11). Independent rolls, no pity.",
            "listed": "{g}: {p} listed",
            "appliedPlan": "Set batch stock to {items} items ({n} fusions).",
        },
    },
    "ru": {
        "title": "Калькулятор слияния DPS v1.0.11 и планировщик — BuffForge",
        "desc": "Клиент Desktop Pension Squad v1.0.11: шансы слияния 9 предметов остаются таблицей v1.0.9 (сборка 27112704) по всем 10 диапазонам, планировщик цели, сравнение с до v1.0.8 и Soul. Цены Soul вводит игрок.",
        "crumb": "Калькулятор слияния и разбора",
        "kicker": "Desktop Pension Squad · Клиент v1.0.11",
        "h1": "Калькулятор слияния DPS: шансы v1.0.11, планировщик и Soul",
        "lede": ("Девять снятых предметов одной категории, редкости и диапазона сливаются в один. "
                 "Проверьте шансы слияния для всех 10 диапазонов (таблица v1.0.9, без изменений в v1.0.11), сравните с таблицей до v1.0.8, "
                 "рассчитайте запас предметов под шанс 90%/95%/99% или сравните разбор на Soul."),
        "pill": "v1.0.11 · таблица слияния v1.0.9",
        "banner": ('Сверено с <a href="https://dpsquad.wiki/workshop" target="_blank" rel="noopener noreferrer">DPSquad Wiki</a> '
                   '(клиент игры <strong>v1.0.9, сборка Steam 27112704</strong>, чтение 9 дек 2026). Официальные заметки v1.0.11 на 20 дек 2026 эти шансы слияния не меняли. '
                   'Учтены бафы слияния v1.0.8/v1.0.9 (Epic→Legendary повышен до 80,00%/80,25%, Legendary→Immortal до 50,00%/50,17%) '
                   'с наглядным сравнением со старой таблицей до v1.0.8 (сборка 26611958). '
                   'Проценты приведены к сумме 100%. Цены продажи Soul вводит игрок. '
                   '<a href="#faq">Примечания об источниках</a>.'),
        "batch_h": "Ваша партия",
        "bracket_l": "Диапазон уровней",
        "rarity_l": "Редкость входа",
        "rarity_help": "Все девять предметов должны иметь эту редкость, одну категорию и этот диапазон. Сначала снимите их.",
        "stock_l": "Сколько у вас предметов",
        "preset_9": "9 · одно слияние",
        "target_l": "Целевая редкость",
        "target_help": "Шанс получить эту редкость или выше за слияния, на которые хватает запаса.",
        "reset": "Сбросить",
        "copy": "Скопировать результаты",
        "results_h": "Результаты",
        "stat_fusions": "Полных слияний",
        "stat_leftover": "осталось предметов",
        "stat_expected": "Ожидаемо выпадений",
        "stat_expected_sub": "В среднем предметов цели или выше",
        "at_least_h": "Хотя бы одно попадание в цель",
        "at_least_init": "Задайте партию, чтобы увидеть шанс.",
        "diff_h": "Сравнение шансов: v1.0.9 против до v1.0.8",
        "planner_eyebrow": "ПЛАНИРОВЩИК ЦЕЛИ",
        "planner_h": "Сколько предметов нужно подготовить?",
        "planner_sub": "Выберите желаемую вероятность получить целевую редкость (или выше):",
        "planner_items": "Нужно предметов",
        "planner_fusions": "Слияний",
        "planner_actual": "Фактический шанс",
        "planner_apply": "Подставить в расчёт",
        "planner_note": "Расчёт для независимых слияний по 9 предметов без повторного вложения выпавших вещей; pity не моделируется. Высокий шанс не гарантирует успех.",
        "outcomes_h": "Возможные исходы (таблица v1.0.9, актуальна в v1.0.11)",
        "curve_h": "Шанс при большем числе слияний",
        "soul_sum": "Необязательно: сравнить Soul (укажите цены продажи)",
        "soul_help": "Разбор даёт Soul, равный цене продажи предмета. Единой официальной «таблицы Soul» нет — если не знаете цену, оставьте поле пустым. Пустое поле — неизвестно, а не ноль.",
        "soul_in_l": "Soul за один входной предмет",
        "soul_ph": "Цена продажи",
        "salvage_all": "Разобрать всё",
        "fuse_salvage": "Слить, потом разобрать",
        "diff_l": "Разница",
        "enter_in": "Введите цену входа",
        "enter_out": "Введите цены выходов",
        "decision_init": "Введите Soul входа и Soul каждого исхода, чтобы сравнить. Полезность предметов и цены Steam не учитываются.",
        "faq_kicker": "Вопросы",
        "faq_h": "Частые вопросы",
        "faq": [
            ("Что изменилось в шансах слияния в v1.0.9?",
             "По сравнению с таблицей до v1.0.8 (сборка 26611958) шанс Epic→Legendary вырос с 49,88% до 80,00% (или 80,25% на ур. 10–20, где не выпадает Immortal), а Legendary→Immortal — с 33,28% до 50,00% (50,17% на ур. 20–30). Шансы большого успеха (0,25% Immortal, 0,17% Ascendant) и остальные редкости в сборке 27112704 не изменились."),
            ("Как планировщик считает нужное число предметов?",
             "При вероятности p получить целевую редкость или выше за одно слияние минимальное число независимых слияний для уверенности C (90%, 95% или 99%) равно ceil(ln(1 − C) / ln(1 − p)), по 9 предметов на слияние. Выпавшие вещи повторно не вкладываются, pity отсутствует."),
            ("Как работает слияние в Desktop Pension Squad?",
             "Положите девять снятых предметов одной категории, редкости и диапазона уровней в куб мастерской. Все девять расходуются, а выходит один предмет из списка рецепта. Каждый диапазон открывается по уровню вашего самого прокачанного героя (у самой мастерской отдельного уровня нет). Источник: DPSquad Wiki / Workshop."),
            ("Откуда взяты эти вероятности?",
             "Все 10 диапазонов уровней перенесены напрямую со страницы DPSquad Wiki / Workshop для клиента игры v1.0.9, сборка Steam 27112704 (проверено 9 декабря 2026). Официальные заметки v1.0.10 и v1.0.11 эти шансы слияния не меняли. Исторические данные для сравнения — клиент v1.0.2, сборка 26611958. Округлённые проценты нормализованы до 100%. Цены Soul вводит игрок."),
            ("Когда выгоднее разбирать на Soul?",
             "Разбор превращает 1–9 снятых предметов в Soul по их цене продажи. Слияние выигрывает по Soul только если ожидаемая стоимость выхода выше девяти цен входа. Даже если прямой разбор даёт больше Soul, слияние может быть полезно ради самого предмета более высокой редкости."),
        ],
        "more_h": "Другие инструменты по Desktop Pension Squad",
        "more_sr_href": "/ru/desktop-pension-squad/supply-rush-calculator/",
        "more_sr_t": "Калькулятор Supply Rush (v1.0.10)",
        "more_sr_p": "Расчёт капа 720 Rush Points, подарочных сундуков (5 очк./забег) и срока открытия питомца Rudy.",
        "more_wiki_href": "/ru/desktop-pension-squad/wiki/",
        "more_wiki_t": "Поиск по вики",
        "more_wiki_p": "Персонажи, навыки, снаряжение и этапы из выгрузки фанатской вики DPSquad.",
        "more_hub_href": "/ru/desktop-pension-squad/",
        "more_hub_t": "Хаб Desktop Pension Squad",
        "more_hub_p": "Все инструменты DPS, заметки о версиях и быстрые ссылки на одной странице.",
        "js": {
            "locale": "ru-RU",
            "noCube": "Для первого диапазона уровень героя не требуется.",
            "unlockHero": "Открывается на {lv} ур. героя. Тир выхода: {tier}.",
            "note15": "Этот рецепт — только для снаряжения Legendary ур. 15, а не для всех предметов диапазона ур. 10–15.",
            "note30": "Этот рецепт — только для снаряжения Immortal ур. 30, а не для всех предметов диапазона ур. 20–30.",
            "note40": "Этот рецепт — только для снаряжения Ascendant ур. 40, а не для всех предметов диапазона ур. 30–40.",
            "note50": "Этот рецепт — только для снаряжения Primordial ур. 50, а не для всех предметов диапазона ур. 40–50.",
            "orHigher": "{g} или выше",
            "caption": "Шанс получить {target} или выше за {n} {fw}. Шанс за одно слияние: {p}.",
            "fuse1": "слияние",
            "fuseN": "слияний",
            "fuseShort1": "раз",
            "fuseShortN": "раз",
            "footnote": "{stock} входных предметов → {n} полных слияний по 9 шт. Независимые броски; шансы v1.0.9 (без изменений в v1.0.11) нормализованы. Pity не учитывается.",
            "expectedBatch": "Ожидается в этой партии: {n}",
            "normalized": "норм. {p}",
            "diffChanged": "Обновлено в v1.0.8 / сверено в v1.0.9",
            "diffSame": "Без изменений с до v1.0.8 (подтверждено идентичным в v1.0.9, сборка 27112704).",
            "diffOld": "До v1.0.8",
            "diffNew": "v1.0.9",
            "diffSingle": "{from} → {to} (точно)",
            "diffTarget": "{target} или выше",
            "planItemsSub": "{n} × 9 предметов",
            "planFusionsSub": "независимых бросков",
            "planActualSub": "при цели {goal}%",
            "planApply": "Подставить {items} шт. в партию",
            "planImpossible": "Целевая редкость не может выпасть в этом рецепте.",
            "soulPer": "Soul за один {g} на выходе",
            "soulAria": "Soul за разбор одного {g} на выходе",
            "soulPh": "Цена продажи",
            "enterIn": "Введите цену входа",
            "enterOut": "Введите цены выходов",
            "soulInit": "Введите Soul входа и Soul каждого исхода, чтобы сравнить. Пустые поля — неизвестно, а не ноль. Полезность предметов и цены Steam не учитываются.",
            "soulFew": "Меньше девяти предметов: слияние пока невозможно, моделируется только разбор.",
            "soulEqual": "<strong>Ожидаемый Soul равен.</strong> Полезность не учитывается — сливайте, если нужен предмет более высокой редкости.",
            "soulFuse": "<strong>Слияние впереди на {d} ожидаемого Soul.</strong> Это среднее значение, а не гарантия. Полезность и цены Steam не учитываются.",
            "soulSalvage": "<strong>Прямой разбор впереди в среднем на {d} Soul.</strong> Слияние всё равно может стоить того, если нужно снаряжение более высокой редкости, а не только Soul.",
            "resetDone": "Калькулятор сброшен.",
            "copied": "Результаты скопированы.",
            "copyFail": "Копирование заблокировано в этом браузере; выделите и скопируйте результаты вручную.",
            "copyTitle": "DPS: Desktop Pension Squad — Калькулятор слияния v1.0.11 (BuffForge)",
            "copySrc": "Источник: dpsquad.wiki/workshop (клиент v1.0.9, сборка Steam 27112704, чтение 9 дек 2026; шансы слияния без изменений в v1.0.11). Независимые броски, без pity.",
            "listed": "{g}: {p} указано",
            "appliedPlan": "В партию подставлено {items} предметов ({n} слияний).",
        },
    },
}

V2_CSS = (
    "<style>"
    ".dps-diff{margin:16px 0;padding:14px 16px;border-radius:12px;border:1px solid var(--line);background:var(--paper-2)}"
    ".dps-diff.changed{border-color:#FECDD3;background:#FFF5F6}"
    ".dps-diff-hd{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px}"
    ".dps-diff-hd strong{font-size:14px;color:var(--ink)}"
    ".dps-diff-pill{font-size:12px;font-weight:700;padding:2px 8px;border-radius:999px;background:#FFE4E6;color:#BE123C}"
    ".dps-diff-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}"
    ".dps-diff-card{background:#FFF;border:1px solid var(--line);border-radius:10px;padding:10px 12px}"
    ".dps-diff-card em{display:block;font-style:normal;font-size:12.5px;color:var(--muted);margin-bottom:4px}"
    ".dps-diff-vals{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;font-variant-numeric:tabular-nums}"
    ".dps-diff-old{font-size:14px;color:var(--muted);text-decoration:line-through}"
    ".dps-diff-new{font-size:18px;font-weight:800;color:#E11D48}"
    ".dps-diff-delta{font-size:12.5px;font-weight:700;color:#0F766E;background:#CCFBF1;padding:1px 6px;border-radius:6px}"
    ".dps-planner{margin:18px 0;padding:18px;border-radius:14px;border:1px solid #CBD5E1;background:linear-gradient(135deg,#FFFFFF 0%,#F8FAFC 100%)}"
    ".dps-pl-eyebrow{font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#E11D48;margin:0 0 4px}"
    ".dps-planner h3{margin:0 0 6px;font-size:18px;color:var(--ink)}"
    ".dps-pl-pills{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 14px}"
    ".dps-pl-btn{border:1px solid var(--line-strong);background:#FFF;color:var(--body);font-size:14px;font-weight:700;padding:6px 14px;border-radius:999px;cursor:pointer}"
    ".dps-pl-btn.active{background:#E11D48;border-color:#E11D48;color:#FFF}"
    ".dps-pl-kpis{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-bottom:12px}"
    ".dps-pl-kpi{background:#FFF;border:1px solid var(--line);border-radius:11px;padding:12px}"
    ".dps-pl-kpi em{display:block;font-style:normal;font-size:12.5px;color:var(--muted)}"
    ".dps-pl-kpi strong{display:block;font-size:clamp(20px,2.2vw,26px);font-weight:800;color:var(--ink);margin:2px 0;font-variant-numeric:tabular-nums}"
    ".dps-pl-kpi strong.accent{color:#E11D48}"
    ".dps-pl-kpi strong.teal{color:#0D9488}"
    ".dps-pl-kpi span{display:block;font-size:12px;color:var(--muted)}"
    ".dps-pl-foot{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}"
    "@media(max-width:600px){.dps-diff-grid,.dps-pl-kpis{grid-template-columns:1fr}}"
    "</style>"
)

DPS_JS = r"""
<script>
(() => {
  'use strict';
  const STR = __STR__;
  /* Verified fusion recipes from https://dpsquad.wiki/workshop
     Client v1.0.9, Steam build 27112704 (read 2026-12-09).
     Pre-v1.0.8 historical comparison table: client v1.0.2, build 26611958. */
  const grades = ['Common','Uncommon','Rare','Unique','Epic','Legendary','Immortal','Ascendant','Primordial','Mythic'];
  const colors = {
    Common:'#AEB8C9', Uncommon:'#83D59B', Rare:'#72A7FF', Unique:'#AE8DFF', Epic:'#D18DFF',
    Legendary:'#FFCD7B', Immortal:'#FF9279', Ascendant:'#90EBE2', Primordial:'#F9A5E8', Mythic:'#FAE8A3'
  };
  const brackets = [
    {min:1,  label:'Lv. 1–5',   tier:'T1–2',  hero:null},
    {min:5,  label:'Lv. 5–10',  tier:'T2–3',  hero:5},
    {min:10, label:'Lv. 10–15', tier:'T3–4',  hero:10},
    {min:15, label:'Lv. 15–20', tier:'T4–5',  hero:15},
    {min:20, label:'Lv. 20–30', tier:'T5–6',  hero:20},
    {min:30, label:'Lv. 30–40', tier:'T6–7',  hero:30},
    {min:40, label:'Lv. 40–50', tier:'T7–8',  hero:40},
    {min:50, label:'Lv. 50–65', tier:'T8–9',  hero:50},
    {min:65, label:'Lv. 65–80', tier:'T9–10', hero:65},
    {min:80, label:'Lv. 80+',   tier:'T10',   hero:80}
  ];

  const LOW = {
    Common:   [['Uncommon',95.24],['Rare',4.76]],
    Uncommon: [['Rare',96.15],['Unique',3.85]],
    Rare:     [['Unique',97.56],['Epic',2.44]]
  };

  /* v1.0.9 (Steam build 27112704) verified table */
  function recipeV109(index, rarity) {
    if (LOW[rarity]) return LOW[rarity];
    if (rarity === 'Unique') {
      return index < 2 ? [['Epic',100]] : [['Epic',99.01],['Legendary',0.99]];
    }
    if (rarity === 'Epic') {
      if (index < 2) return [['Epic',100]];
      if (index <= 3) return [['Epic',19.75],['Legendary',80.25]];
      return [['Epic',19.75],['Legendary',80.00],['Immortal',0.25]];
    }
    if (rarity === 'Legendary') {
      if (index < 2) return [];
      if (index <= 3) return [['Legendary',100]];
      if (index === 4) return [['Legendary',49.83],['Immortal',50.17]];
      return [['Legendary',49.83],['Immortal',50.00],['Ascendant',0.17]];
    }
    if (rarity === 'Immortal') {
      if (index < 4) return [];
      if (index === 4) return [['Immortal',100]];
      if (index === 5) return [['Immortal',76.84],['Ascendant',23.16]];
      return [['Immortal',76.84],['Ascendant',23.08],['Primordial',0.08]];
    }
    if (rarity === 'Ascendant') {
      if (index < 5) return [];
      if (index === 5) return [['Ascendant',100]];
      if (index === 6) return [['Ascendant',83.29],['Primordial',16.71]];
      return [['Ascendant',83.29],['Primordial',16.70],['Mythic',0.02]];
    }
    if (rarity === 'Primordial') {
      if (index < 6) return [];
      if (index === 6) return [['Primordial',100]];
      return [['Primordial',90.91],['Mythic',9.09]];
    }
    return [];
  }

  /* Pre-v1.0.8 (client v1.0.2, build 26611958) historical table for diff */
  function recipeOld(index, rarity) {
    if (rarity === 'Epic') {
      if (index < 2) return [['Epic',100]];
      if (index === 2) return [['Epic',49.88],['Legendary',50.12]];
      if (index === 3) return [['Epic',49.88],['Legendary',50.13]];
      return [['Epic',49.88],['Legendary',49.88],['Immortal',0.25]];
    }
    if (rarity === 'Legendary') {
      if (index < 2) return [];
      if (index <= 3) return [['Legendary',100]];
      if (index === 4) return [['Legendary',66.56],['Immortal',33.44]];
      return [['Legendary',66.56],['Immortal',33.28],['Ascendant',0.17]];
    }
    return recipeV109(index, rarity);
  }

  function fixedLevelNote(index, rarity) {
    if (index === 2 && rarity === 'Legendary') return STR.note15;
    if (index === 4 && rarity === 'Immortal') return STR.note30;
    if (index === 5 && rarity === 'Ascendant') return STR.note40;
    if (index === 6 && rarity === 'Primordial') return STR.note50;
    return '';
  }

  const $ = id => document.getElementById(id);
  const state = {values:{}, planGoal:0.95, lastPlanItems:18, lastPlanFusions:2};
  const defaultParams = {bracket:4, rarity:'Epic', stock:90, target:'Legendary'};
  const bracketEl = $('bracket'), rarityEl = $('rarity'), stockEl = $('stock'), targetEl = $('target');

  const format = num => new Intl.NumberFormat(STR.locale,{maximumFractionDigits:2}).format(num);
  const percent = num => num >= 99.995 ? '100%' : (num > 0 && num < .01 ? num.toFixed(3) + '%' : num.toFixed(2) + '%');
  const isNum = value => value !== '' && value !== null && Number.isFinite(Number(value)) && Number(value) >= 0;
  const clamp = (num,min,max) => Math.min(max, Math.max(min, num));
  const safeNum = value => clamp(Number(value) || 0, 0, 9e8);

  function raritiesFor(index) {
    return grades.filter(g => recipeV109(index, g).length > 0);
  }

  bracketEl.replaceChildren(...brackets.map((b, i) => new Option(b.label + ' · ' + b.tier, String(i), false, i === defaultParams.bracket)));

  function refreshRarities(prefer) {
    const options = raritiesFor(+bracketEl.value);
    const selected = options.includes(prefer) ? prefer : (options.includes('Epic') ? 'Epic' : options[options.length - 1]);
    rarityEl.replaceChildren(...options.map(g => new Option(g, g, false, g === selected)));
    refreshTargets();
  }
  function refreshTargets() {
    const raw = recipeV109(+bracketEl.value, rarityEl.value);
    const current = targetEl.value;
    const names = raw.map(([g]) => g);
    const nextGrade = grades[grades.indexOf(rarityEl.value) + 1];
    const selected = names.includes(current) ? current : (names.includes(nextGrade) ? nextGrade : names[names.length - 1]);
    targetEl.replaceChildren(...names.map(g => new Option(STR.orHigher.replace('{g}', g), g, false, g === selected)));
    refreshValueFields();
  }
  function refreshValueFields() {
    const entries = recipeV109(+bracketEl.value, rarityEl.value);
    const host = $('outcome-values');
    host.replaceChildren(...entries.map(([g]) => {
      const row = document.createElement('div');
      row.className = 'value-item';
      const text = document.createElement('span');
      text.textContent = STR.soulPer.replace('{g}', g);
      const input = document.createElement('input');
      input.type = 'number'; input.min = '0'; input.step = 'any'; input.inputMode = 'decimal';
      input.placeholder = STR.soulPh; input.id = 'value-' + g; input.dataset.grade = g;
      input.setAttribute('aria-label', STR.soulAria.replace('{g}', g));
      if (state.values[g] !== undefined) input.value = state.values[g];
      row.append(text, input);
      return row;
    }));
  }

  function renderVersionDiff(index, rarity, target, distNew) {
    const box = $('version-diff');
    const rawOld = recipeOld(index, rarity);
    const sumOld = rawOld.reduce((a, v) => a + v[1], 0);
    const distOld = rawOld.map(([grade, weight]) => ({grade, display: weight, prob: weight / sumOld}));
    const changed = JSON.stringify(recipeV109(index, rarity)) !== JSON.stringify(rawOld);
    if (!changed) {
      box.className = 'dps-diff';
      box.innerHTML = '<div class="dps-diff-hd" style="margin:0"><strong>' + STR.diffNew + ' vs ' + STR.diffOld + '</strong><span class="field-help" style="margin:0">' + STR.diffSame + '</span></div>';
      return;
    }
    const targetIdx = grades.indexOf(target);
    const pNew = distNew.reduce((acc, o) => acc + (grades.indexOf(o.grade) >= targetIdx ? o.prob : 0), 0) * 100;
    const pOld = distOld.reduce((acc, o) => acc + (grades.indexOf(o.grade) >= targetIdx ? o.prob : 0), 0) * 100;
    const exactNewRow = distNew.find(o => o.grade === target);
    const exactOldRow = distOld.find(o => o.grade === target);
    const exNew = exactNewRow ? exactNewRow.display : 0;
    const exOld = exactOldRow ? exactOldRow.display : 0;
    const dEx = exNew - exOld;
    const dTgt = pNew - pOld;
    box.className = 'dps-diff changed';
    box.innerHTML =
      '<div class="dps-diff-hd"><strong>' + STR.diffNew + ' vs ' + STR.diffOld + '</strong><span class="dps-diff-pill">' + STR.diffChanged + '</span></div>' +
      '<div class="dps-diff-grid">' +
        '<div class="dps-diff-card"><em>' + STR.diffSingle.replace('{from}', rarity).replace('{to}', target) + '</em>' +
          '<div class="dps-diff-vals"><span class="dps-diff-old">' + percent(exOld) + '</span><span>→</span><span class="dps-diff-new">' + percent(exNew) + '</span>' +
          (Math.abs(dEx) >= 0.01 ? '<span class="dps-diff-delta">' + (dEx > 0 ? '+' : '') + dEx.toFixed(2) + ' pp</span>' : '') + '</div></div>' +
        '<div class="dps-diff-card"><em>' + STR.diffTarget.replace('{target}', target) + '</em>' +
          '<div class="dps-diff-vals"><span class="dps-diff-old">' + percent(pOld) + '</span><span>→</span><span class="dps-diff-new">' + percent(pNew) + '</span>' +
          (Math.abs(dTgt) >= 0.01 ? '<span class="dps-diff-delta">' + (dTgt > 0 ? '+' : '') + dTgt.toFixed(2) + ' pp</span>' : '') + '</div></div>' +
      '</div>';
  }

  function renderPlanner(p) {
    const goal = state.planGoal;
    const itemsEl = $('plan-items'), fusEl = $('plan-fusions'), actEl = $('plan-actual');
    const itemsSub = $('plan-items-sub'), fusSub = $('plan-fusions-sub'), actSub = $('plan-actual-sub');
    const applyBtn = $('plan-apply');
    if (p <= 0) {
      itemsEl.textContent = '—'; fusEl.textContent = '—'; actEl.textContent = '0%';
      itemsSub.textContent = STR.planImpossible; fusSub.textContent = ''; actSub.textContent = '';
      applyBtn.hidden = true;
      return;
    }
    const n = p >= 1 ? 1 : Math.max(1, Math.ceil(Math.log(1 - goal) / Math.log(1 - p)));
    const items = n * 9;
    const actual = p >= 1 ? 1 : -Math.expm1(n * Math.log1p(-p));
    state.lastPlanItems = items;
    state.lastPlanFusions = n;
    itemsEl.textContent = format(items);
    fusEl.textContent = format(n);
    actEl.textContent = percent(actual * 100);
    itemsSub.textContent = STR.planItemsSub.replace('{n}', format(n));
    fusSub.textContent = STR.planFusionsSub;
    actSub.textContent = STR.planActualSub.replace('{goal}', Math.round(goal * 100));
    applyBtn.hidden = false;
    applyBtn.textContent = STR.planApply.replace('{items}', format(items));
  }

  function calculate() {
    const index = +bracketEl.value, rarity = rarityEl.value;
    const raw = recipeV109(index, rarity);
    const sum = raw.reduce((a, v) => a + v[1], 0);
    const dist = raw.map(([grade, weight]) => ({grade, display: weight, prob: weight / sum}));
    const stock = Math.floor(safeNum(stockEl.value));
    const attempts = Math.floor(stock / 9), leftover = stock % 9;
    const target = targetEl.value;
    const targetIndex = grades.indexOf(target);
    const p = dist.reduce((acc, o) => acc + (grades.indexOf(o.grade) >= targetIndex ? o.prob : 0), 0);
    const totalChance = p === 1 && attempts > 0 ? 1 : (attempts === 0 ? 0 : -Math.expm1(attempts * Math.log1p(-p)));
    const expected = attempts * p;
    const b = brackets[index];
    $('cube-level').textContent = b.hero == null ? STR.noCube : STR.unlockHero.replace('{lv}', b.hero).replace('{tier}', b.tier);
    const note = fixedLevelNote(index, rarity);
    const cave = $('recipe-caveat');
    if (note) { cave.hidden = false; cave.textContent = note; }
    else { cave.hidden = true; cave.textContent = ''; }
    $('fusion-count').textContent = format(attempts);
    $('leftover-count').textContent = format(leftover);
    $('expected-count').textContent = format(expected);
    $('target-chance').textContent = percent(totalChance * 100);
    const fw = attempts === 1 ? STR.fuse1 : STR.fuseN;
    $('target-caption').textContent = STR.caption.replace('{target}', target).replace('{n}', format(attempts)).replace('{fw}', fw).replace('{p}', percent(p * 100));
    $('chance-circle').style.background = 'conic-gradient(var(--teal) 0 ' + (totalChance * 100) + '%, #DDE3EA ' + (totalChance * 100) + '% 100%)';
    $('probability-footnote').textContent = STR.footnote.replace('{stock}', format(stock)).replace('{n}', format(attempts)).replace('{fw}', fw);
    renderVersionDiff(index, rarity, target, dist);
    renderPlanner(p);
    $('outcomes').innerHTML = dist.map(o => {
      const listed = percent(o.display);
      const norm = percent(o.prob * 100);
      const showNorm = listed !== norm;
      return '<div class="outcome-row"><div class="outcome-meta"><span class="rarity-label"><i class="rarity-dot" style="--swatch:' + colors[o.grade] + '"></i>' + o.grade + '</span><strong>' + listed + (showNorm ? ' <small>' + STR.normalized.replace('{p}', norm) + '</small>' : '') + '</strong></div><div class="meter"><div class="meter-inner" style="--swatch:' + colors[o.grade] + ';--pct:' + (o.prob * 100) + '%"></div></div><div class="outcome-detail">' + STR.expectedBatch.replace('{n}', format(attempts * o.prob)) + '</div></div>';
    }).join('');
    const counts = [...new Set([1, 2, 5, 10, Math.max(1, attempts)])].sort((a,b) => a - b).slice(0, 5);
    $('chance-curve').innerHTML = counts.map(n => {
      const ch = p === 1 ? 1 : -Math.expm1(n * Math.log1p(-p));
      const fsw = n === 1 ? STR.fuseShort1 : STR.fuseShortN;
      return '<div class="curve-item"><div class="curve-height"><div class="curve-fill" style="height:' + (ch * 100) + '%"></div></div><strong>' + percent(ch * 100) + '</strong><span>' + format(n) + ' ' + fsw + '</span></div>';
    }).join('');
    computeValues(dist, stock, attempts, leftover);
    return {index, rarity, stock, attempts, leftover, target, p, totalChance, expected, dist};
  }

  function computeValues(dist, stock, attempts, leftover) {
    const input = $('input-soul').value;
    const hasInput = isNum(input);
    const inputValue = hasInput ? Number(input) : 0;
    const readyOutputs = dist.every(o => isNum(state.values[o.grade]));
    const totalSalvage = hasInput ? stock * inputValue : null;
    const totalFuse = readyOutputs && (hasInput || leftover === 0)
      ? attempts * dist.reduce((a, o) => a + o.prob * Number(state.values[o.grade]), 0) + leftover * inputValue
      : null;
    const delta = totalSalvage !== null && totalFuse !== null ? totalFuse - totalSalvage : null;
    $('salvage-total').textContent = totalSalvage === null ? STR.enterIn : format(totalSalvage) + ' Soul';
    $('fuse-total').textContent = totalFuse === null ? STR.enterOut : format(totalFuse) + ' Soul';
    $('value-diff').textContent = delta === null ? '—' : ((delta > 0 ? '+' : '') + format(delta) + ' Soul');
    const decision = $('decision');
    let msg = STR.soulInit;
    if (delta !== null) {
      if (attempts === 0) msg = STR.soulFew;
      else if (Math.abs(delta) < 1e-9) msg = STR.soulEqual;
      else if (delta > 0) msg = STR.soulFuse.replace('{d}', format(delta));
      else msg = STR.soulSalvage.replace('{d}', format(Math.abs(delta)));
    }
    decision.innerHTML = '<span class="decision-icon" aria-hidden="true">i</span><div>' + msg + '</div>';
  }

  function reset() {
    state.values = {};
    state.planGoal = 0.95;
    document.querySelectorAll('[data-goal]').forEach(b => b.classList.toggle('active', Number(b.dataset.goal) === 0.95));
    bracketEl.value = defaultParams.bracket;
    stockEl.value = defaultParams.stock;
    $('input-soul').value = '';
    refreshRarities(defaultParams.rarity);
    targetEl.value = defaultParams.target;
    calculate();
    $('action-status').textContent = STR.resetDone;
  }

  async function copyResults() {
    const r = calculate();
    const lines = [
      STR.copyTitle,
      brackets[r.index].label + ' | ' + r.rarity + ' | ' + r.stock,
      'Fusions: ' + r.attempts + ' | Leftover: ' + r.leftover,
      STR.orHigher.replace('{g}', r.target) + ' | ' + percent(r.p * 100) + ' / roll | ' + percent(r.totalChance * 100) + ' total',
      ...r.dist.map(o => STR.listed.replace('{g}', o.grade).replace('{p}', percent(o.display))),
      'Salvage: ' + $('salvage-total').textContent + ' | Fuse: ' + $('fuse-total').textContent,
      STR.copySrc
    ];
    const text = lines.join('\n');
    try {
      if (navigator.clipboard && window.isSecureContext) await navigator.clipboard.writeText(text);
      else {
        const ta = document.createElement('textarea');
        ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.select();
        if (!document.execCommand('copy')) throw Error('Copy unavailable');
        ta.remove();
      }
      $('action-status').textContent = STR.copied;
    } catch (err) {
      $('action-status').textContent = STR.copyFail;
    }
  }

  bracketEl.addEventListener('change', () => { refreshRarities(rarityEl.value); calculate(); });
  rarityEl.addEventListener('change', () => { refreshTargets(); calculate(); });
  targetEl.addEventListener('change', calculate);
  stockEl.addEventListener('input', calculate);
  $('input-soul').addEventListener('input', calculate);
  $('outcome-values').addEventListener('input', e => {
    if (e.target.dataset.grade) { state.values[e.target.dataset.grade] = e.target.value; calculate(); }
  });
  document.querySelectorAll('[data-stock]').forEach(btn => btn.addEventListener('click', () => {
    stockEl.value = btn.dataset.stock;
    calculate();
  }));
  document.querySelectorAll('[data-goal]').forEach(btn => btn.addEventListener('click', () => {
    state.planGoal = Number(btn.dataset.goal) || 0.95;
    document.querySelectorAll('[data-goal]').forEach(b => b.classList.toggle('active', b === btn));
    calculate();
  }));
  $('plan-apply').addEventListener('click', () => {
    stockEl.value = state.lastPlanItems;
    calculate();
    $('action-status').textContent = STR.appliedPlan.replace('{items}', format(state.lastPlanItems)).replace('{n}', format(state.lastPlanFusions));
  });
  $('reset').addEventListener('click', reset);
  $('copy-summary').addEventListener('click', copyResults);

  refreshRarities(defaultParams.rarity);
  targetEl.value = defaultParams.target;
  calculate();
})();
</script>
"""


def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", rel)


def dps_page(lang):
    c = COPY[lang]
    canon = ("/desktop-pension-squad/fuse-salvage-calculator/"
             if lang == "en"
             else "/ru/desktop-pension-squad/fuse-salvage-calculator/")
    alt = {"en": "/desktop-pension-squad/fuse-salvage-calculator/",
           "ru": "/ru/desktop-pension-squad/fuse-salvage-calculator/"}
    home_label = "Home" if lang == "en" else "Главная"
    home_path = "/" if lang == "en" else "/ru/"
    hub_path = ("/desktop-pension-squad/" if lang == "en"
                else "/ru/desktop-pension-squad/")
    crumbs = crumbs_html(lang, [("Desktop Pension Squad", hub_path),
                                (c["crumb"], None)])
    faq_html = "".join(
        '<details%s><summary><h3>%s</h3><span class="plus" aria-hidden="true">'
        '<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6">'
        '<path d="M6 1v10M1 6h10"/></svg></span></summary><p>%s</p></details>'
        % (" open" if i == 0 else "", q, a)
        for i, (q, a) in enumerate(c["faq"])
    )
    inner = (
        V2_CSS
        + '<header class="tool-hero">'
        + '<p class="kicker">%s</p><h1>%s</h1><p class="lede">%s</p>' % (c["kicker"], c["h1"], c["lede"])
        + '<div class="data-banner"><span class="source-pill">%s</span><span>%s</span></div>' % (c["pill"], c["banner"])
        + '</header>'
        + '<div class="calc" id="calc">'
        + '<form class="panel" id="calc-form" action="#" onsubmit="return false;">'
        + '<div class="panel-title"><h2>%s</h2></div>' % c["batch_h"]
        + '<div class="fields">'
        + '<div class="field"><label for="bracket">%s</label><div class="select-wrap"><select id="bracket" name="bracket"></select></div><p class="field-help" id="cube-level"></p></div>' % c["bracket_l"]
        + '<div class="field"><label for="rarity">%s</label><div class="select-wrap"><select id="rarity" name="rarity"></select></div><p class="field-help">%s</p></div>' % (c["rarity_l"], c["rarity_help"])
        + '<div class="field"><label for="stock">%s</label><input type="number" id="stock" name="stock" min="0" max="900000000" step="1" inputmode="numeric" value="90">'
          '<div class="presets" role="group" aria-label="Quick counts">'
          '<button type="button" class="preset-btn" data-stock="9">%s</button>'
          '<button type="button" class="preset-btn" data-stock="27">27</button>'
          '<button type="button" class="preset-btn" data-stock="90">90</button>'
          '<button type="button" class="preset-btn" data-stock="180">180</button></div></div>' % (c["stock_l"], c["preset_9"])
        + '<div class="field"><label for="target">%s</label><div class="select-wrap"><select id="target" name="target"></select></div><p class="field-help">%s</p></div>' % (c["target_l"], c["target_help"])
        + '</div><p class="caveat" id="recipe-caveat" hidden></p>'
        + '<div class="actions">'
        + '<button type="button" class="btn btn-secondary" id="reset" style="height:40px;padding:0 16px;font-size:var(--fs-small)">%s</button>' % c["reset"]
        + '<button type="button" class="btn btn-ghost" id="copy-summary">%s</button>' % c["copy"]
        + '</div><p class="sr-status" id="action-status" role="status" aria-live="polite"></p></form>'
        + '<div class="panel" aria-live="polite">'
        + '<div class="panel-title"><h2>%s</h2></div>' % c["results_h"]
        + '<div class="stats">'
        + '<div class="stat"><em>%s</em><strong id="fusion-count">—</strong><span><span id="leftover-count">0</span> %s</span></div>' % (c["stat_fusions"], c["stat_leftover"])
        + '<div class="stat"><em>%s</em><strong id="expected-count">—</strong><span>%s</span></div>' % (c["stat_expected"], c["stat_expected_sub"])
        + '</div>'
        + '<div class="chance-block"><div class="chance-ring" id="chance-circle" aria-hidden="true"><b id="target-chance">—</b></div>'
        + '<div class="chance-copy"><strong>%s</strong><p id="target-caption">%s</p></div></div>' % (c["at_least_h"], c["at_least_init"])
        + '<div id="version-diff" class="dps-diff" aria-label="%s"></div>' % c["diff_h"]
        + '<div class="dps-planner" id="upgrade-planner">'
        + '<p class="dps-pl-eyebrow">%s</p><h3>%s</h3><p class="field-help" style="margin:0">%s</p>' % (c["planner_eyebrow"], c["planner_h"], c["planner_sub"])
        + '<div class="dps-pl-pills" role="group" aria-label="%s">'
          '<button type="button" class="dps-pl-btn" data-goal="0.5">50%%</button>'
          '<button type="button" class="dps-pl-btn" data-goal="0.8">80%%</button>'
          '<button type="button" class="dps-pl-btn" data-goal="0.9">90%%</button>'
          '<button type="button" class="dps-pl-btn active" data-goal="0.95">95%%</button>'
          '<button type="button" class="dps-pl-btn" data-goal="0.99">99%%</button></div>' % c["planner_h"]
        + '<div class="dps-pl-kpis">'
        + '<div class="dps-pl-kpi"><em>%s</em><strong id="plan-items" class="accent">18</strong><span id="plan-items-sub"></span></div>' % c["planner_items"]
        + '<div class="dps-pl-kpi"><em>%s</em><strong id="plan-fusions">2</strong><span id="plan-fusions-sub"></span></div>' % c["planner_fusions"]
        + '<div class="dps-pl-kpi"><em>%s</em><strong id="plan-actual" class="teal">96.10%%</strong><span id="plan-actual-sub"></span></div>' % c["planner_actual"]
        + '</div>'
        + '<div class="dps-pl-foot"><p class="field-help" style="margin:0;flex:1;min-width:200px">%s</p>'
          '<button type="button" class="btn btn-secondary" id="plan-apply" style="height:36px;padding:0 14px;font-size:13.5px">%s</button></div>' % (c["planner_note"], c["planner_apply"])
        + '</div>'
        + '<h3 class="sec-label" style="margin-bottom:10px">%s</h3>' % c["outcomes_h"]
        + '<div class="outcomes" id="outcomes"></div>'
        + '<p class="field-help" id="probability-footnote" style="margin:10px 0 16px"></p>'
        + '<h3 class="sec-label" style="margin-bottom:8px">%s</h3>' % c["curve_h"]
        + '<div class="curve" id="chance-curve"></div>'
        + '<details class="soul-box"><summary>%s</summary>' % c["soul_sum"]
        + '<p class="field-help" style="margin-bottom:10px">%s</p>' % c["soul_help"]
        + '<div class="field" style="margin-bottom:10px"><label for="input-soul">%s</label>'
          '<input type="number" id="input-soul" min="0" step="any" inputmode="decimal" placeholder="%s"></div>' % (c["soul_in_l"], c["soul_ph"])
        + '<div class="value-grid" id="outcome-values"></div>'
        + '<div class="comparison">'
        + '<div class="comparison-box"><em>%s</em><strong id="salvage-total">%s</strong></div>' % (c["salvage_all"], c["enter_in"])
        + '<div class="comparison-box"><em>%s</em><strong id="fuse-total">%s</strong></div>' % (c["fuse_salvage"], c["enter_out"])
        + '<div class="comparison-box"><em>%s</em><strong id="value-diff">—</strong></div>' % c["diff_l"]
        + '</div>'
        + '<div class="decision" id="decision"><span class="decision-icon" aria-hidden="true">i</span><div>%s</div></div>' % c["decision_init"]
        + '</details></div></div>'
        + (
            '<style>.dps-screens{margin:28px 0 34px}.dps-screens-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:18px;margin-top:14px}'
            '.dps-fig{margin:0;background:var(--surface,#fff);border:1px solid var(--line,#e2e8f0);border-radius:14px;overflow:hidden;box-shadow:0 2px 10px rgba(15,23,42,.04)}'
            '.dps-fig img{display:block;width:100%%;height:auto;background:#0f172a}'
            '.dps-fig figcaption{padding:12px 14px;font-size:13px;line-height:1.55;color:var(--muted,#475569)}'
            '.dps-fig figcaption strong{display:block;color:var(--ink,#0f172a);margin-bottom:3px;font-size:14px}</style>'
            '<section class="dps-screens" id="ingame-ui">'
            '<p class="sec-label">%s</p><h2>%s</h2>'
            '<div class="dps-screens-grid">'
            '<figure class="dps-fig"><img src="/assets/dps/workshop-fuse-ui.webp" alt="%s" width="800" height="450" loading="lazy">'
            '<figcaption><strong>%s</strong>%s</figcaption></figure>'
            '<figure class="dps-fig"><img src="/assets/dps/primordial-gear-lv80.webp" alt="%s" width="943" height="567" loading="lazy">'
            '<figcaption><strong>%s</strong>%s</figcaption></figure>'
            '</div></section>'
            % (
                ("Скриншоты из игры" if lang == "ru" else "In-Game Reference"),
                ("Как слияние и снаряжение выглядят в игре" if lang == "ru" else "How Workshop Fusion & Endgame Gear Look In-Game"),
                ("Интерфейс мастерской Desktop Pension Squad: 9 слотов слияния, вкладки Fuse и Salvage" if lang == "ru" else "Desktop Pension Squad Workshop 9-slot Fuse and Salvage panel with Gear and Level dropdowns"),
                ("Мастерская: сетка 9 слотов и выбор диапазона" if lang == "ru" else "Workshop 9-Slot Fuse Grid & Bracket Selector"),
                ("Девять снятых предметов одной редкости и диапазона (Gear / Accessory) объединяются в один — точные проценты игра не показывает." if lang == "ru" else "Nine unequipped items of the same rarity and level bracket go into the anvil (Auto Fill / Fuse), while the game never displays exact upgrade odds."),
                ("Сравнение снаряжения Primordial ур. 65 и ур. 80 в Desktop Pension Squad" if lang == "ru" else "Desktop Pension Squad Primordial Grade Tyrant Dragon Helm Lv.80 vs Celestial Helm Lv.65 with Marketplace values"),
                ("Эндгейм-снаряжение Primordial и цена на рынке" if lang == "ru" else "Endgame Primordial Gear & Real Marketplace Values"),
                ("На высоких диапазонах (ур. 65–80 и 80+) цена продажи сильно растёт — вводите реальную цену в поле Soul выше, чтобы сравнить выгоду слияния и разбора." if lang == "ru" else "High-bracket gear (Lv. 65–80 and 80+) carries steep Marketplace values — enter your live in-game prices in the Soul panel above to compare EV."),
            )
        )
        + (
            '<section class="hub-section" id="fusion-guide" style="margin:24px 0">'
            '<p class="sec-label">Static Example &amp; Methodology</p>'
            '<h2>How Desktop Pension Squad 9-Item Fusion Math Works</h2>'
            '<p>In <strong>Desktop Pension Squad</strong> (free Steam Early Access since <strong>November 11, 2026</strong>), the Workshop fuses <strong>9 unequipped items</strong> of the same category, rarity, and level bracket into 1 item across <strong>10 level brackets</strong>. '
            'The probability table comes from <strong>DPSquad Wiki (v1.0.9, Steam build 27112704, read December 9, 2026)</strong>, and official patch notes checked on <strong>December 20, 2026</strong> confirm <strong>v1.0.11</strong> did not change these fusion rates.</p>'
            '<p><strong>Key rates &amp; static default example:</strong> Epic → Legendary sits at <strong>80.00%</strong> (<strong>80.25%</strong> in the Lv. 10–20 bracket), while Legendary → Immortal sits at <strong>50.00%</strong> (<strong>50.17%</strong> in the Lv. 20–30 bracket). '
            'With the default stock of <strong>90 items</strong>, you get <strong>10 complete fusions</strong> (0 leftover). In the Upgrade Planner, <strong>18 items (2 independent fusions)</strong> reach a <strong>96.10%</strong> cumulative chance without recycling outputs and without modeling pity.</p>'
            '<p><strong>Soul salvage policy:</strong> Because there is no single universal Soul price list, every Soul field is user-entered and <strong>blank means unknown, not zero</strong>. '
            'Need gear drops to feed your next fusion batch? Plan your Rush Points on the <a href="/desktop-pension-squad/supply-rush-calculator/">Supply Rush Calculator</a>, check all 408 searchable entries in the <a href="/desktop-pension-squad/wiki/">Desktop Pension Squad Wiki Search</a>, or return to the <a href="/desktop-pension-squad/">Desktop Pension Squad hub</a>.</p>'
            '<div style="overflow-x:auto;margin:14px 0">'
            '<table style="width:100%;border-collapse:collapse;background:#fff;border:1px solid #E2E8F0;border-radius:12px;font-size:13.5px">'
            '<thead><tr style="background:#F8FAFC"><th style="padding:9px 10px;text-align:left;border-bottom:1px solid #E2E8F0">Bracket</th><th style="padding:9px 10px;text-align:left;border-bottom:1px solid #E2E8F0">Tier</th><th style="padding:9px 10px;text-align:left;border-bottom:1px solid #E2E8F0">Epic → Leg+ (v1.0.9 / Old)</th><th style="padding:9px 10px;text-align:left;border-bottom:1px solid #E2E8F0">Leg → Imm+ (v1.0.9 / Old)</th><th style="padding:9px 10px;text-align:left;border-bottom:1px solid #E2E8F0">Imm → Asc+ (v1.0.9)</th></tr></thead><tbody>'
            '<tr><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">Lv. 1–5</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">T1–2</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">0% (100% Epic)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">—</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">—</td></tr>'
            '<tr><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">Lv. 5–10</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">T2–3</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">0% (100% Epic)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">—</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">—</td></tr>'
            '<tr><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">Lv. 10–15</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">T3–4</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">80.25% (old 50.12%)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">0% (100% Leg)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">—</td></tr>'
            '<tr><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">Lv. 15–20</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">T4–5</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">80.25% (old 50.13%)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">0% (100% Leg)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">—</td></tr>'
            '<tr><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">Lv. 20–30</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">T5–6</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">80.00% + 0.25% Imm (old 49.88% + 0.25%)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">50.17% (old 33.44%)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">0% (100% Imm)</td></tr>'
            '<tr><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">Lv. 30–40</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">T6–7</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">80.00% + 0.25% Imm (old 49.88% + 0.25%)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">50.00% + 0.17% Asc (old 33.28% + 0.17%)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">23.16%</td></tr>'
            '<tr><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">Lv. 40–50</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">T7–8</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">80.00% + 0.25% Imm (old 49.88% + 0.25%)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">50.00% + 0.17% Asc (old 33.28% + 0.17%)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">23.08% + 0.08% Pri</td></tr>'
            '<tr><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">Lv. 50–65</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">T8–9</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">80.00% + 0.25% Imm (old 49.88% + 0.25%)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">50.00% + 0.17% Asc (old 33.28% + 0.17%)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">23.08% + 0.08% Pri</td></tr>'
            '<tr><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">Lv. 65–80</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">T9–10</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">80.00% + 0.25% Imm (old 49.88% + 0.25%)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">50.00% + 0.17% Asc (old 33.28% + 0.17%)</td><td style="padding:8px 10px;border-bottom:1px solid #EEF2F6">23.08% + 0.08% Pri</td></tr>'
            '<tr><td style="padding:8px 10px">Lv. 80+</td><td style="padding:8px 10px">T10</td><td style="padding:8px 10px">80.00% + 0.25% Imm (old 49.88% + 0.25%)</td><td style="padding:8px 10px">50.00% + 0.17% Asc (old 33.28% + 0.17%)</td><td style="padding:8px 10px">23.08% + 0.08% Pri</td></tr>'
            '</tbody></table></div>'
            '<p style="font-size:13px;color:#475569;margin:0">Note: <strong>v1.0.12 (Dec 24, 2026)</strong> did not announce any fusion rate changes; this table remains the verified v1.0.9 client baseline (Steam build 27112704, read Dec 9, 2026). Sources: <a href="https://dpsquad.wiki/workshop" target="_blank" rel="noopener noreferrer">DPSquad Wiki / Workshop</a> · <a href="https://store.steampowered.com/news/app/5135440/view/662755701940029653" target="_blank" rel="noopener noreferrer">Steam v1.0.12 Patch Notes</a> (checked Dec 26, 2026).</p>'
            '</section>'
            if lang == "en" else ""
        )
        + '<section class="%s" id="faq" style="padding-top:0"><p class="sec-label">%s</p><h2>%s</h2>%s</section>' % ("hub-section faq hub-faq" if lang == "en" else "faq", c["faq_kicker"], c["faq_h"], faq_html)
        + '<section class="related"><h2>%s</h2><div class="related-grid">' % c["more_h"]
        + '<a class="rel" href="%s"><b>%s</b><span>%s</span></a>' % (c["more_sr_href"], c["more_sr_t"], c["more_sr_p"])
        + '<a class="rel" href="%s"><b>%s</b><span>%s</span></a>' % (c["more_wiki_href"], c["more_wiki_t"], c["more_wiki_p"])
        + '<a class="rel" href="%s"><b>%s</b><span>%s</span></a>' % (c["more_hub_href"], c["more_hub_t"], c["more_hub_p"])
        + '</div></section>'
    )
    js = DPS_JS.replace("__STR__", json.dumps(c["js"], ensure_ascii=False))
    body = '<main id="main"><div class="wrap">%s%s</div></main>%s' % (crumbs, inner, js)
    faq_ld = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
            for q, a in c["faq"]
        ],
    }
    jl = [
        {"@context": "https://schema.org", "@type": "WebApplication",
         "name": c["title"], "url": BASE + canon, "inLanguage": lang,
         "description": c["desc"], "applicationCategory": "GameApplication",
         "operatingSystem": "Web browser",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
        breadcrumb_jsonld(lang, [(home_label, home_path),
                                 ("Desktop Pension Squad", hub_path),
                                 (c["crumb"], canon)]),
        faq_ld,
    ]
    return page(lang, c["title"], c["desc"], canon, alt, body, jsonld=jl,
                games=("desktop-pension-squad",))


def main():
    write("desktop-pension-squad/fuse-salvage-calculator/index.html", dps_page("en"))
    write("ru/desktop-pension-squad/fuse-salvage-calculator/index.html", dps_page("ru"))
    print("build_dps v2 done")


if __name__ == "__main__":
    main()
