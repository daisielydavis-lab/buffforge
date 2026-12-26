#!/usr/bin/env python3
"""AION 2 World Market & Exchange 20% Tax Profit Calculator (EN + RU).

Run: cd <repo root> && python3 scripts/build_aion_market.py
Source verified 29 Nov 2026: AION 2 Nov 25, 2026 Global Patch opened
World Market & World Exchange with a 20% sales tax (Metammo / IGN / Steam).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import (BASE, breadcrumb_jsonld, crumbs_html, page)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
METAMMO_URL = "https://metammo.com/aion-2-guide/updates"
IGN_PATCH_URL = "https://www.ign.com/wikis/aion-2/Aion_2_November_25_2026_Patch_Notes"
STEAM_PATCH_URL = "https://store.steampowered.com/news/app/3393110/view/675138605143818271"

COPY = {
    "en": {
        "title": "AION 2 World Market 20% Tax & Profit Calculator — BuffForge",
        "desc": "Calculate AION 2 World Market and World Exchange 20% sales tax, net Kinah payout, break-even listing price, and crafting flip ROI. Verified for the Nov 25, 2026 patch.",
        "h1": "AION 2 World Market 20% Tax Calculator",
        "lede": "The November 25, 2026 global patch opened the World Market and World Exchange with a 20% sales tax. Enter your listing price or target net payout to calculate exact tax deducted, break-even price, and flip profit.",
        "mode_sell": "Calculate Net Payout",
        "mode_rev": "Reverse: Target Net Price",
        "list_lbl": "Listing price per item",
        "target_lbl": "Target net payout per item (after tax)",
        "cost_lbl": "Buy / craft cost per item (optional)",
        "qty_lbl": "Quantity",
        "tax_lbl": "Market tax rate (%)",
        "preset_wm": "World Market (20%)",
        "preset_10": "Custom 10%",
        "preset_5": "Custom 5%",
        "res_gross": "Gross sale total",
        "res_tax": "Market tax deducted",
        "res_net": "Net payout received",
        "res_profit": "Net profit & ROI",
        "res_minlist": "Minimum listing price needed",
        "res_be": "Break-even listing price (0% profit)",
        "tbl_h": "Quick Profit Margin Listing Table (from your cost)",
        "tbl_th": ["Target Margin", "List Price / Item", "20% Tax / Item", "Net Profit / Item"],
        "tracker_cta": "Also check your daily resets → <a href=\"/aion-2/daily-tracker/\">AION 2 Daily &amp; Weekly Tracker</a> (updated for the Nov 25 Daily Dungeon).",
        "guide_html": (
            '<section class="am-src"><h2 style="margin:0 0 10px;font-size:18px">How the 20% World Market Tax Works &amp; Default Example</h2>'
            '<p style="margin:0 0 10px">The AION 2 <strong>World Market</strong> opened on <strong>November 25, 2026</strong> for membership players with <strong>10 daily listing slots</strong> and a flat <strong>20% sales tax</strong>. With the default input of <strong>100,000 Kinah</strong>, the market deducts <strong>20,000 Kinah</strong> in tax and pays out <strong>80,000 Kinah</strong> net.</p>'
            '<p style="margin:0 0 10px">Three formulas cover every flip or craft decision:</p>'
            '<ul style="margin:0 0 12px 18px;line-height:1.65">'
            '<li><strong>Net payout:</strong> <code>listing price × 0.8</code> (e.g., 100,000 → 80,000 net after 20,000 tax)</li>'
            '<li><strong>Reverse listing price:</strong> <code>target net payout ÷ 0.8</code> (to net <strong>100,000</strong>, list at <strong>125,000</strong>)</li>'
            '<li><strong>Break-even listing price:</strong> <code>buy price ÷ 0.8</code> (requires a <strong>+25% markup</strong> just to break even)</li>'
            '</ul>'
            '<p style="margin:0 0 12px"><strong>Worked flip example:</strong> Buy an item for <strong>80,000 Kinah</strong> and resell it at <strong>105,000 Kinah</strong>. After the 20% sales tax, your net payout is <strong>84,000 Kinah</strong> (<code>105,000 × 0.8</code>), leaving <strong>4,000 Kinah</strong> profit. Always check your numbers before spending one of your 10 daily listing slots, especially after <strong>Season 2</strong> launched on <strong>December 16, 2026</strong> with the new <strong>Brawler</strong> class.</p>'
            '<div style="overflow-x:auto"><table class="am-tbl"><thead><tr><th>Tier (Listing / Buy)</th><th>20% Tax (at Listing)</th><th>Net Payout (×0.8)</th><th>Break-Even List (÷0.8)</th></tr></thead><tbody>'
            '<tr data-load="10000" title="Click to load 10,000"><td>10,000</td><td>2,000</td><td>8,000</td><td>12,500</td></tr>'
            '<tr data-load="50000" title="Click to load 50,000"><td>50,000</td><td>10,000</td><td>40,000</td><td>62,500</td></tr>'
            '<tr data-load="100000" title="Click to load 100,000 (default)"><td>100,000 (default)</td><td>20,000</td><td>80,000</td><td>125,000</td></tr>'
            '<tr data-load="500000" title="Click to load 500,000"><td>500,000</td><td>100,000</td><td>400,000</td><td>625,000</td></tr>'
            '<tr data-load="1000000" title="Click to load 1,000,000"><td>1,000,000</td><td>200,000</td><td>800,000</td><td>1,250,000</td></tr>'
            '</tbody></table></div>'
            '<p style="margin:10px 0 0;font-size:13px;color:#475569">Official references: <a href="https://aion2.plaync.com/en-us/board/update/view?articleId=6b0fd000aeebab965ff06ba5" target="_blank" rel="noopener noreferrer">NC Update Notice</a> · <a href="https://www.ncsoft.com/en/games/aion2" target="_blank" rel="noopener noreferrer">NCSOFT AION 2</a> (checked Dec 26, 2026).</p>'
            '<p style="margin:12px 0 0">Pair market flips with your daily reset schedule on the <a href="/aion-2/daily-tracker/">AION 2 Daily &amp; Weekly Tracker</a> (07:00 UTC daily / Wednesday 07:00 UTC weekly), or return to the <a href="/aion-2/">AION 2 tools hub</a> for all global server guides.</p>'
            '</section>'
            '<section class="am-src hub-section faq hub-faq" id="faq" style="margin:20px 0 0;padding-bottom:20px">'
            '<p class="sec-label">Questions</p>'
            '<h2>AION 2 World Market Tax FAQ</h2>'
            '<details open><summary><h3>What is the exact AION 2 World Market tax formula?</h3></summary>'
            '<p>The World Market takes a flat 20% sales tax, so <strong>net payout = listing price × 0.8</strong>. For the default 100,000 Kinah listing, tax is 20,000 and you receive 80,000 net.</p></details>'
            '<details><summary><h3>How much do I need to list an item to break even?</h3></summary>'
            '<p>Divide your buy price by 0.8 (a +25% markup). If you want to net exactly 100,000 Kinah, list at 125,000. Listing at only +20% above cost loses money after the 20% tax.</p></details>'
            '<details><summary><h3>When did the World Market open and what are its listing rules?</h3></summary>'
            '<p>The World Market opened on November 25, 2026 for membership players with 10 daily listing slots and a 20% sales tax. Use the calculator above to verify net profit before listing.</p></details>'
            '</section>'
        ),
        "src_h": "Sources & patch verification",
        "src_p": f"Reviewed 29 Nov 2026 against the Nov 25, 2026 AION 2 Global Patch (<a href=\"{METAMMO_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">Metammo Patch History</a>, <a href=\"{IGN_PATCH_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">IGN Nov 25 Patch Notes</a>, <a href=\"{STEAM_PATCH_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">Steam Official Notice</a>). Default tax is set to 20% for World Market &amp; World Exchange; you can adjust the percentage anytime if rates change.",
    },
    "ru": {
        "title": "Калькулятор налога 20% Мирового рынка AION 2 — BuffForge",
        "desc": "Расчёт налога 20% в World Market и World Exchange в AION 2 (патч от 25 ноября 2026): чистая выручка, цена безубыточности и прибыль с перепродажи или крафта.",
        "h1": "Калькулятор налога 20% рынка AION 2",
        "lede": "В глобальном патче от 25 ноября 2026 открылись World Market и World Exchange с комиссией 20%. Введите цену продажи или желаемую чистую сумму — калькулятор мгновенно покажет налог, безубыточность и прибыль.",
        "mode_sell": "Расчёт чистой выручки",
        "mode_rev": "Обратный: нужная сумма на руки",
        "list_lbl": "Цена выставления за 1 шт.",
        "target_lbl": "Желаемая сумма на руки за 1 шт.",
        "cost_lbl": "Себестоимость / цена покупки (необяз.)",
        "qty_lbl": "Количество",
        "tax_lbl": "Ставка налога (%)",
        "preset_wm": "World Market (20%)",
        "preset_10": "Своя 10%",
        "preset_5": "Своя 5%",
        "res_gross": "Общая сумма продажи",
        "res_tax": "Удержанный налог",
        "res_net": "Чистая выручка на руки",
        "res_profit": "Чистая прибыль и ROI",
        "res_minlist": "Минимальная цена выставления",
        "res_be": "Цена безубыточности (0% прибыли)",
        "tbl_h": "Таблица цен для быстрой наценки (от себестоимости)",
        "tbl_th": ["Целевая прибыль", "Цена выставления", "Налог за шт.", "Прибыль за шт."],
        "tracker_cta": "Также проверьте таймеры сброса → <a href=\"/ru/aion-2/daily-tracker/\">Трекер ежедневных и еженедельных заданий AION 2</a>.",
                "guide_html": (
            '<section class="am-src"><h2 style="margin:0 0 10px;font-size:18px">Как работает комиссия 20% на World Market (обновление 2 сезона)</h2>'
            '<p style="margin:0 0 10px">И <strong>World Market</strong>, и <strong>World Exchange</strong> удерживают фиксированные <strong>20%</strong> от итоговой цены продажи — на руки остаётся <strong>80%</strong>. Чтобы выйти в ноль, цену закупки или крафта нужно умножать на <strong>1,25×</strong> (<code>себестоимость ÷ 0,80</code>). Наценка +20% уводит сделку в минус (<code>1,20 × 0,80 = 0,96</code>).</p>'
            '<p style="margin:0 0 12px">Во <strong>2 сезоне (16 декабря 2026)</strong> NCSoft добавила <strong>динамические лимиты цен</strong> на бирже и исключила аккаунты с отрицательной киной из еженедельных рейтингов.</p>'
            '<table class="am-tbl"><thead><tr><th>Закупка / крафт</th><th>В ноль (0%)</th><th>+10% чистыми</th><th>+25% чистыми</th></tr></thead><tbody>'
            '<tr><td>10 000</td><td>12 500</td><td>13 750</td><td>15 625</td></tr>'
            '<tr><td>50 000</td><td>62 500</td><td>68 750</td><td>78 125</td></tr>'
            '<tr><td>100 000</td><td>125 000</td><td>137 500</td><td>156 250</td></tr>'
            '<tr><td>500 000</td><td>625 000</td><td>687 500</td><td>781 250</td></tr>'
            '<tr><td>1 000 000</td><td>1 250 000</td><td>1 375 000</td><td>1 562 500</td></tr>'
            '</tbody></table>'
            '<h3 style="margin:16px 0 8px;font-size:16px">Частые вопросы о налоге рынка</h3>'
            '<p style="margin:0 0 8px"><strong>Какая комиссия на World Market в AION 2?</strong> 20% от цены продажи, удерживается автоматически при выкупе лота (действует с глобального патча от 25 ноября 2026).</p>'
            '<p style="margin:0 0 8px"><strong>Как быстро посчитать цену безубыточности в уме?</strong> Разделите себестоимость на 0,8 (или умножьте на 1,25). Например, при покупке за 80 000 кины нужно выставить лот за 100 000, чтобы просто вернуть свои деньги.</p>'
            '<p style="margin:0"><strong>Можно ли поменять ставку налога в калькуляторе?</strong> Да — введите любой процент вручную или нажмите пресеты 10% / 5%.</p></section>'
        ),
        "src_h": "Источники и дата проверки",
        "src_p": f"Проверено 29 ноября 2026 по патчу от 25 ноября 2026 (<a href=\"{METAMMO_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">Metammo</a>, <a href=\"{IGN_PATCH_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">IGN</a>, <a href=\"{STEAM_PATCH_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">Steam</a>). По умолчанию установлена комиссия 20% для World Market / World Exchange; ставку можно изменить вручную.",
    },
}


def build_lang_en_mag(c, canon, alt, hub_href, home_lbl, home_href):
    style_block = """<style>
body{background:#F7F3EC!important;color:#181512!important}
.hdr,.site-hdr,.site-header,body>header{background:#F7F3EC!important;border-bottom:1.5px solid #181512!important;color:#181512!important}
.site-header .logo .mark rect,.site-footer .mark rect{rx:0!important;ry:0!important;fill:#181512!important}
.site-header .word,.site-footer .word{font-family:Georgia,serif!important;font-weight:700!important;color:#181512!important}
.site-header .lang{border:1px solid #181512!important;border-radius:0!important;background:transparent!important;padding:0!important;display:inline-flex!important;overflow:hidden!important}
.site-header .lang a{border-radius:0!important;padding:4px 10px!important;font-family:var(--mono)!important;font-size:11.5px!important;font-weight:700!important;background:transparent!important;color:#181512!important;border:0!important}
.site-header .lang a.current{background:#181512!important;color:#F7F3EC!important}
.site-footer .legal,.site-footer p,.site-footer li{color:#4A433B!important}
.hdr a,.site-hdr a,header a{color:#181512!important}
.hdr a:hover,.site-hdr a:hover,header a:hover{color:#9F1239!important}
footer,.ftr,.site-ftr{background:#EFE9DD!important;border-top:2px solid #181512!important;color:#4E473E!important}
footer a,.ftr a,.site-ftr a{color:#181512!important}

.mg-page{--paper:#F7F3EC;--paper2:#EFE9DD;--ink:#181512;--ink-soft:#4A433B;--muted:#6D6458;--rule:#CEC5B7;--rule-dk:#181512;--accent:#9F1239;--accent-bg:#FBECEF;--teal:#0F766E;--serif:Georgia,"Iowan Old Style","Palatino Linotype",serif;
color:var(--ink);padding-bottom:84px;background:var(--paper)}
.mg-wrap{max-width:1180px;margin:0 auto;padding:0 28px}

/* Editorial masthead & wide art plate */
.mg-top{padding:22px 0 14px;border-bottom:1px solid var(--rule);display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}
.mg-top .crumbs,.mg-top nav[aria-label*="bread" i]{margin:0;font-size:12px;color:var(--muted)}
.mg-top .crumbs a,.mg-top nav a{color:var(--ink);text-decoration:none;border-bottom:1px solid var(--rule)}
.mg-issue{font-family:var(--mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--accent);font-weight:700}

.mg-hero{padding:30px 0 28px;border-bottom:2px solid var(--rule-dk)}
.mg-hero-grid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:32px;align-items:end;margin-bottom:24px}
.mg-kicker{font-family:var(--mono);font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--accent);margin:0 0 12px;display:flex;align-items:center;gap:10px}
.mg-kicker::before{content:"";width:26px;height:2px;background:var(--accent);display:inline-block}
.mg-hero h1{margin:0;font-family:var(--serif);font-size:clamp(2.2rem,4.4vw,3.45rem);line-height:1.05;letter-spacing:-.02em;color:var(--ink);font-weight:700}
.mg-deck{margin:0;font-family:var(--serif);font-size:17.5px;line-height:1.58;color:var(--ink-soft);border-left:2px solid var(--ink);padding-left:18px}
.mg-meta{display:flex;flex-wrap:wrap;gap:22px;padding:12px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);font-family:var(--mono);font-size:11.5px;letter-spacing:.05em;color:var(--muted);text-transform:uppercase}
.mg-meta b{color:var(--ink);margin-right:6px;font-weight:700}

.mg-plate{margin:20px 0 0}
.mg-plate-frame{position:relative;overflow:hidden;border:1px solid var(--ink);aspect-ratio:21/8;background:#1A1D24}
.mg-plate-frame img{width:100%;height:100%;object-fit:cover;object-position:center 42%;display:block}
.mg-plate figcaption{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;padding:8px 0 0;font-family:var(--mono);font-size:11.5px;color:var(--muted);border-bottom:1px dotted var(--rule);padding-bottom:8px}
.mg-plate figcaption b{color:var(--ink);text-transform:uppercase;letter-spacing:.08em}

/* Asymmetric interactive desk: broad settlement ledger + narrow order slip */
.mg-desk{display:grid;grid-template-columns:minmax(0,1fr) 356px;gap:36px;padding:34px 0 38px;border-bottom:1px solid var(--ink);align-items:start}
.mg-sec-head{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid var(--ink);padding-bottom:7px;margin-bottom:18px}
.mg-sec-head span:first-child{font-family:var(--mono);font-size:11.5px;letter-spacing:.15em;text-transform:uppercase;font-weight:700;color:var(--ink)}
.mg-sec-head span:last-child{font-family:var(--mono);font-size:11px;letter-spacing:.08em;color:var(--muted);text-transform:uppercase}

.mg-kpi-band{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;padding-bottom:18px;border-bottom:1px solid var(--rule)}
.mg-kpi-lbl{display:block;font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);font-weight:700;margin-bottom:6px}
.mg-kpi-val{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.mg-kpi-val strong{font-family:var(--serif);font-size:clamp(2.5rem,4.6vw,3.75rem);line-height:.95;color:var(--ink);font-variant-numeric:tabular-nums;letter-spacing:-.02em}
.mg-kpi-val em{font-style:italic;font-family:var(--serif);font-size:17px;color:var(--muted)}
.mg-copy{appearance:none;border:1.5px solid var(--ink);background:transparent;color:var(--ink);font-family:var(--mono);font-size:11.5px;font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:9px 14px;border-radius:0;cursor:pointer;white-space:nowrap;transition:all .14s}
.mg-copy:hover{background:var(--ink);color:var(--paper)}
.mg-copy.done{background:var(--teal);border-color:var(--teal);color:#fff}

.mg-ledger{margin:18px 0 18px;display:flex;flex-direction:column;gap:10px}
.mg-led-row{display:flex;align-items:baseline;gap:10px;font-size:14.5px;color:var(--ink-soft)}
.mg-led-row .dots{flex:1;border-bottom:1px dotted #A89E8E;transform:translateY(-3px)}
.mg-led-row strong{font-family:var(--mono);font-variant-numeric:tabular-nums;font-size:15.5px;color:var(--ink)}
.mg-led-row.neg strong{color:var(--accent)}
.mg-led-row.pos strong{color:var(--teal)}

.mg-bar-meta{display:flex;justify-content:space-between;font-family:var(--mono);font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);margin-bottom:5px}
.mg-bar{height:5px;background:#DCD3C6;display:flex;overflow:hidden;margin-bottom:24px}
.mg-bar-net{background:var(--teal);transition:width .2s ease}
.mg-bar-tax{background:var(--accent);transition:width .2s ease}

.mg-tbl{width:100%;border-collapse:collapse;font-size:13.5px}
.mg-tbl th,.mg-tbl td{padding:9px 10px;border-bottom:1px solid var(--rule);text-align:left;vertical-align:middle}
.mg-tbl th{font-family:var(--mono);font-size:10.5px;font-weight:700;text-transform:uppercase;letter-spacing:.11em;color:var(--ink);border-top:1px solid var(--ink);border-bottom:1px solid var(--ink);background:transparent}
.mg-tbl th:not(:first-child),.mg-tbl td:not(:first-child){text-align:right}
.mg-tbl td{font-family:var(--mono);font-variant-numeric:tabular-nums;color:var(--ink)}
.mg-tbl tbody tr:nth-child(even){background:rgba(24,21,18,.03)}
.mg-tbl tbody tr:hover{background:#EFE9DD}
.mg-tbl tr[data-load]{cursor:pointer}
.mg-tbl tr[data-load] td:first-child{color:var(--accent);font-weight:700}

.mg-note{margin-top:16px;font-size:13.5px;color:var(--ink-soft)}
.mg-note a{color:var(--accent);font-weight:700;text-decoration:none;border-bottom:1px solid rgba(159,18,57,.4)}
.mg-note a:hover{border-bottom-color:var(--accent)}

/* Right-hand order slip */
.mg-slip{background:var(--paper2);border-top:3px solid var(--ink);border-bottom:1px solid var(--ink);padding:20px 22px}
.mg-seg{display:grid;grid-template-columns:1fr 1fr;border-bottom:1px solid var(--rule);margin-bottom:18px;gap:6px}
.mg-seg button{appearance:none;border:0;border-bottom:2px solid transparent;background:transparent;color:var(--muted);font-family:inherit;font-size:13px;font-weight:700;padding:8px 4px 10px;cursor:pointer;transition:color .14s,border-color .14s}
.mg-seg button:hover{color:var(--ink)}
.mg-seg button.active{color:var(--accent);border-bottom-color:var(--accent)}
.mg-field{padding:10px 0;border-bottom:1px solid var(--rule)}
.mg-field:last-of-type{border-bottom:0}
.mg-field label{display:block;font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-soft);font-weight:700;margin-bottom:6px}
.mg-field input{width:100%;border:0;border-bottom:1.5px solid var(--ink);background:rgba(255,255,255,.55);border-radius:0;padding:8px 10px;font-size:19px;font-family:var(--mono);font-variant-numeric:tabular-nums;color:var(--ink);outline:none;transition:border-color .14s,background .14s}
.mg-field input:focus{background:#fff;border-bottom-color:var(--accent)}
.mg-quick{display:flex;margin-top:8px;border:1px solid var(--ink)}
.mg-qbtn{flex:1;appearance:none;border:0;border-right:1px solid var(--ink);background:transparent;color:var(--ink);font-family:var(--mono);font-size:11.5px;font-weight:700;padding:6px 2px;cursor:pointer;transition:all .12s}
.mg-qbtn:last-child{border-right:0}
.mg-qbtn:hover{background:var(--ink);color:var(--paper)}
.mg-row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.mg-presets{display:flex;gap:6px;flex-wrap:wrap;margin-top:12px}
.mg-preset{appearance:none;border:1px solid var(--rule);background:var(--paper);color:var(--ink-soft);font-family:var(--mono);font-size:11.5px;font-weight:600;padding:5px 10px;border-radius:0;cursor:pointer;transition:all .12s}
.mg-preset:hover{border-color:var(--ink);color:var(--ink)}
.mg-preset.active{border-color:var(--ink);background:var(--ink);color:var(--paper)}

/* Asymmetric editorial body + narrow sidebar */
.mg-editorial{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(260px,.72fr);gap:48px;padding:42px 0 16px;align-items:start}
.mg-prose h2{font-family:var(--serif);font-size:1.7rem;line-height:1.2;color:var(--ink);margin:0 0 16px;padding-bottom:10px;border-bottom:2px solid var(--ink)}
.mg-prose p{font-size:16px;line-height:1.75;color:#2C2620;margin:0 0 16px}
.mg-prose p.mg-drop::first-letter{float:left;font-family:var(--serif);font-size:3.55rem;line-height:.84;padding-right:10px;padding-top:4px;font-weight:700;color:var(--accent)}
.mg-prose ul{margin:0 0 18px 20px;padding:0;line-height:1.75;color:#2C2620}
.mg-prose code{font-family:var(--mono);font-size:13.5px;background:var(--paper2);color:var(--ink);padding:2px 6px}
.mg-pull{margin:24px 0;padding:18px 0;border-top:2px solid var(--ink);border-bottom:1px solid var(--ink);font-family:var(--serif);font-size:17px;line-height:1.62;color:var(--ink)}
.mg-pull strong{color:var(--accent)}
.mg-prose a{color:var(--accent);font-weight:600;text-decoration:none;border-bottom:1px solid rgba(159,18,57,.4)}
.mg-prose a:hover{border-bottom-color:var(--accent)}
.mg-tbl-scroll{overflow-x:auto;margin:18px 0 14px}

.mg-aside{position:sticky;top:84px;display:flex;flex-direction:column;gap:26px}
.mg-aside-box{border-top:2px solid var(--ink);padding-top:12px}
.mg-aside-box h3{font-family:var(--mono);font-size:11px;letter-spacing:.15em;text-transform:uppercase;color:var(--accent);margin:0 0 10px;font-weight:700}
.mg-rule-list{list-style:none;margin:0;padding:0;font-size:13.5px}
.mg-rule-list li{display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-bottom:1px solid var(--rule);color:var(--ink-soft)}
.mg-rule-list li b{font-family:var(--mono);color:var(--ink);font-weight:700;text-align:right}
.mg-aside-fig{margin:0}
.mg-aside-fig img{width:100%;height:auto;display:block;border:1px solid var(--ink)}
.mg-aside-fig figcaption{margin-top:7px;font-family:var(--mono);font-size:11px;line-height:1.45;color:var(--muted)}
.mg-ref-line{font-size:13px;line-height:1.6;color:var(--ink-soft);margin:0}
.mg-ref-line a{color:var(--ink);font-weight:700;text-decoration:none;border-bottom:1px solid var(--rule)}
.mg-ref-line a:hover{border-bottom-color:var(--accent);color:var(--accent)}

/* Ruled FAQ */
.mg-faq{margin-top:34px;padding-top:24px;border-top:2px solid var(--ink)}
.mg-faq .sec-label{font-family:var(--mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--accent);font-weight:700;margin:0 0 6px}
.mg-faq h2{font-family:var(--serif);font-size:1.65rem;color:var(--ink);margin:0 0 16px}
.mg-faq details{border-top:1px solid var(--rule);padding:14px 0}
.mg-faq details:last-of-type{border-bottom:1px solid var(--rule)}
.mg-faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:16px}
.mg-faq summary::-webkit-details-marker{display:none}
.mg-faq summary h3{margin:0;font-family:var(--serif);font-size:16.5px;font-weight:700;color:var(--ink);line-height:1.35}
.mg-faq summary::after{content:"+";font-family:var(--mono);font-size:20px;color:var(--ink);flex-shrink:0}
.mg-faq details[open] summary::after{content:"−";color:var(--accent)}
.mg-faq details p{margin:10px 0 2px;font-size:15px;line-height:1.7;color:var(--ink-soft);max-width:72ch}

@media(max-width:940px){
  .mg-hero-grid,.mg-desk,.mg-editorial{grid-template-columns:1fr;gap:24px}
  .mg-plate-frame{aspect-ratio:16/9}
  .mg-aside{position:static}
}
@media(max-width:600px){
  .mg-wrap{padding:0 16px}
  .mg-kpi-band{flex-direction:column;align-items:flex-start}
  .mg-slip{padding:16px}
}
</style>"""

    script_block = f"""<script>
(function(){{
  var mode='sell';
  var fPrice=document.getElementById('am-price'),fCost=document.getElementById('am-cost'),fQty=document.getElementById('am-qty'),fTax=document.getElementById('am-tax');
  function fmt(n){{return Math.round(n).toLocaleString();}}
  function calc(){{
    var p=Math.max(0,parseFloat(fPrice.value)||0);
    var cost=Math.max(0,parseFloat(fCost.value)||0);
    var qty=Math.max(1,parseInt(fQty.value,10)||1);
    var taxPct=Math.min(99,Math.max(0,parseFloat(fTax.value)||0));
    var rate=taxPct/100;
    var listPer=(mode==='sell')?p:(rate<1?p/(1-rate):0);
    var gross=listPer*qty;
    var taxAmt=gross*rate;
    var net=gross-taxAmt;
    var totalCost=cost*qty;
    var profit=net-totalCost;
    var roi=totalCost>0?((profit/totalCost)*100):0;
    var be=rate<1?(cost/(1-rate)):0;

    document.getElementById('am-main-lbl').textContent=(mode==='sell')?'{c["res_net"]}':'{c["res_minlist"]}';
    document.getElementById('am-main-val').textContent=(mode==='sell')?fmt(net):fmt(listPer);
    document.getElementById('am-gross').textContent=fmt(gross);
    document.getElementById('am-tax-out').textContent='-'+fmt(taxAmt);
    document.getElementById('am-be').textContent=fmt(be);
    var prEl=document.getElementById('am-profit-box');
    var prVal=document.getElementById('am-profit');
    prVal.textContent=(profit>=0?'+':'')+fmt(profit)+(totalCost>0?' ('+roi.toFixed(1)+'%)':'');
    prEl.className='mg-led-row '+(profit>=0?'pos':'neg');
    document.getElementById('am-bar-net').style.width=(100-taxPct)+'%';
    document.getElementById('am-bar-tax').style.width=taxPct+'%';

    var rows=[5,10,20,35,50].map(function(m){{
      var wantNet=cost*(1+m/100);
      var lp=rate<1?(wantNet/(1-rate)):0;
      var tx=lp*rate;
      var pf=wantNet-cost;
      return '<tr><td>+'+m+'%</td><td>'+fmt(lp)+'</td><td>-'+fmt(tx)+'</td><td>+'+fmt(pf)+'</td></tr>';
    }}).join('');
    document.getElementById('am-tbl-body').innerHTML=rows;
  }}
  document.querySelectorAll('#am-mode button').forEach(function(b){{
    b.addEventListener('click',function(){{
      mode=b.getAttribute('data-m');
      document.querySelectorAll('#am-mode button').forEach(function(x){{x.classList.toggle('active',x===b);}});
      document.getElementById('am-price-lbl').textContent=(mode==='sell')?'{c["list_lbl"]}':'{c["target_lbl"]}';
      calc();
    }});
  }});
  document.querySelectorAll('.mg-preset').forEach(function(b){{
    b.addEventListener('click',function(){{
      fTax.value=b.getAttribute('data-t');
      document.querySelectorAll('.mg-preset').forEach(function(x){{x.classList.toggle('active',x===b);}});
      calc();
    }});
  }});
  document.querySelectorAll('.mg-qbtn').forEach(function(b){{
    b.addEventListener('click',function(){{
      fPrice.value=b.getAttribute('data-v');
      calc();
    }});
  }});
  document.querySelectorAll('.mg-tbl tr[data-load]').forEach(function(tr){{
    tr.addEventListener('click',function(){{
      fPrice.value=tr.getAttribute('data-load');
      calc();
      fPrice.focus({{preventScroll:true}});
      window.scrollTo({{top:0,behavior:'smooth'}});
    }});
  }});
  var copyBtn=document.getElementById('am-copy');
  if(copyBtn){{
    copyBtn.addEventListener('click',function(){{
      var txt='AION 2 World Market ('+fTax.value+'% tax): List '+document.getElementById('am-gross').textContent
        +' -> Tax '+document.getElementById('am-tax-out').textContent
        +' -> Net '+document.getElementById('am-main-val').textContent
        +' Kinah | Break-even '+document.getElementById('am-be').textContent;
      if(navigator.clipboard&&navigator.clipboard.writeText){{
        navigator.clipboard.writeText(txt).catch(function(){{}});
      }}
      copyBtn.textContent='Copied ✓';
      copyBtn.classList.add('done');
      setTimeout(function(){{copyBtn.textContent='Copy summary';copyBtn.classList.remove('done');}},1600);
    }});
  }}
  [fPrice,fCost,fQty,fTax].forEach(function(el){{el.addEventListener('input',calc);}});
  calc();
}})();
</script>"""

    body = (
        f'{style_block}<main id="main" class="mg-page"><div class="mg-wrap">'
        '<div class="mg-top">'
        + crumbs_html("en", [("AION 2", hub_href), (c["h1"], None)])
        + '<span class="mg-issue">AION 2 · Economy Dossier</span></div>'
        + '<header class="mg-hero">'
        + '<div class="mg-hero-grid">'
        + f'<div><p class="mg-kicker">World Market · Global Patch</p><h1>{c["h1"]}</h1></div>'
        + f'<p class="mg-deck">{c["lede"]}</p>'
        + '</div>'
        + '<div class="mg-meta">'
        + '<span><b>TAX</b>20% flat sales tax</span>'
        + '<span><b>DAILY SLOTS</b>10 listings</span>'
        + '<span><b>OPENED</b>Nov 25, 2026</span>'
        + '<span><b>SEASON 2</b>Dec 16, 2026 · Brawler</span>'
        + '</div>'
        + '<figure class="mg-plate"><div class="mg-plate-frame">'
        + '<img src="/assets/aion-2/duty-daily-reset-ui.webp" alt="AION 2 in-game Duty interface and world map" width="1200" height="457">'
        + '</div><figcaption><b>In-Game Reference</b><span>AION 2 Duty &amp; daily reset panel showing live currency rewards and world map context.</span></figcaption></figure>'
        + '</header>'
        + '<section class="mg-desk" aria-label="World Market Tax Calculator">'
        + '<div>'
        + '<div class="mg-sec-head"><span>Settlement Ledger</span><span>Live Output</span></div>'
        + f'<div class="mg-kpi-band"><div><span class="mg-kpi-lbl" id="am-main-lbl">{c["res_net"]}</span>'
        + '<div class="mg-kpi-val"><strong id="am-main-val">80,000</strong><em>Kinah</em></div></div>'
        + '<button class="mg-copy" id="am-copy" type="button">Copy summary</button></div>'
        + '<div class="mg-ledger">'
        + f'<div class="mg-led-row"><span>{c["res_gross"]}</span><span class="dots"></span><strong id="am-gross">100,000</strong></div>'
        + f'<div class="mg-led-row neg"><span>{c["res_tax"]}</span><span class="dots"></span><strong id="am-tax-out">-20,000</strong></div>'
        + f'<div class="mg-led-row pos" id="am-profit-box"><span>{c["res_profit"]}</span><span class="dots"></span><strong id="am-profit">+15,000</strong></div>'
        + f'<div class="mg-led-row"><span>{c["res_be"]}</span><span class="dots"></span><strong id="am-be">81,250</strong></div>'
        + '</div>'
        + '<div class="mg-bar-meta"><span>Net kept</span><span>Tax deducted</span></div>'
        + '<div class="mg-bar"><div class="mg-bar-net" id="am-bar-net" style="width:80%"></div><div class="mg-bar-tax" id="am-bar-tax" style="width:20%"></div></div>'
        + f'<div class="mg-sec-head" style="margin-top:8px"><span>{c["tbl_h"]}</span><span>Auto-scaled</span></div>'
        + '<table class="mg-tbl"><thead><tr>' + "".join(f"<th>{h}</th>" for h in c["tbl_th"]) + '</tr></thead>'
        + '<tbody id="am-tbl-body"></tbody></table>'
        + f'<p class="mg-note">{c["tracker_cta"]}</p>'
        + '</div>'
        + '<aside class="mg-slip">'
        + '<div class="mg-sec-head"><span>Order Ticket</span><span>Inputs</span></div>'
        + f'<div class="mg-seg" id="am-mode"><button class="active" type="button" data-m="sell">{c["mode_sell"]}</button>'
        + f'<button type="button" data-m="rev">{c["mode_rev"]}</button></div>'
        + f'<div class="mg-field"><label id="am-price-lbl" for="am-price">{c["list_lbl"]}</label>'
        + '<input id="am-price" type="number" min="0" step="100" value="100000">'
        + '<div class="mg-quick"><button class="mg-qbtn" type="button" data-v="10000">10k</button><button class="mg-qbtn" type="button" data-v="50000">50k</button><button class="mg-qbtn" type="button" data-v="100000">100k</button><button class="mg-qbtn" type="button" data-v="500000">500k</button><button class="mg-qbtn" type="button" data-v="1000000">1M</button></div></div>'
        + f'<div class="mg-field"><label for="am-cost">{c["cost_lbl"]}</label>'
        + '<input id="am-cost" type="number" min="0" step="100" value="65000"></div>'
        + '<div class="mg-row2">'
        + f'<div class="mg-field"><label for="am-qty">{c["qty_lbl"]}</label><input id="am-qty" type="number" min="1" value="1"></div>'
        + f'<div class="mg-field"><label for="am-tax">{c["tax_lbl"]}</label><input id="am-tax" type="number" min="0" max="99" step="0.5" value="20"></div>'
        + '</div>'
        + f'<div class="mg-presets"><button class="mg-preset active" type="button" data-t="20">{c["preset_wm"]}</button>'
        + f'<button class="mg-preset" type="button" data-t="10">{c["preset_10"]}</button>'
        + f'<button class="mg-preset" type="button" data-t="5">{c["preset_5"]}</button></div>'
        + '</aside></section>'
        + '<section class="mg-editorial">'
        + '<article class="mg-prose">'
        + '<h2>How the 20% World Market Tax Works &amp; Default Example</h2>'
        + '<p class="mg-drop">The AION 2 <strong>World Market</strong> opened on <strong>November 25, 2026</strong> for membership players with <strong>10 daily listing slots</strong> and a flat <strong>20% sales tax</strong>. With the default input of <strong>100,000 Kinah</strong>, the market deducts <strong>20,000 Kinah</strong> in tax and pays out <strong>80,000 Kinah</strong> net.</p>'
        + '<p>Three formulas cover every flip or craft decision:</p>'
        + '<ul>'
        + '<li><strong>Net payout:</strong> <code>listing price × 0.8</code> (e.g., 100,000 → 80,000 net after 20,000 tax)</li>'
        + '<li><strong>Reverse listing price:</strong> <code>target net payout ÷ 0.8</code> (to net <strong>100,000</strong>, list at <strong>125,000</strong>)</li>'
        + '<li><strong>Break-even listing price:</strong> <code>buy price ÷ 0.8</code> (requires a <strong>+25% markup</strong> just to break even)</li>'
        + '</ul>'
        + '<div class="mg-pull"><strong>Worked flip example:</strong> Buy an item for <strong>80,000 Kinah</strong> and resell it at <strong>105,000 Kinah</strong>. After the 20% sales tax, your net payout is <strong>84,000 Kinah</strong> (<code>105,000 × 0.8</code>), leaving <strong>4,000 Kinah</strong> profit. Always check your numbers before spending one of your 10 daily listing slots, especially after <strong>Season 2</strong> launched on <strong>December 16, 2026</strong> with the new <strong>Brawler</strong> class.</div>'
        + '<p style="font-size:13.5px;color:var(--muted);margin-bottom:8px">Click any tier row below to load that listing price into the calculator above:</p>'
        + '<div class="mg-tbl-scroll"><table class="mg-tbl"><thead><tr><th>Tier (Listing / Buy)</th><th>20% Tax (at Listing)</th><th>Net Payout (×0.8)</th><th>Break-Even List (÷0.8)</th></tr></thead><tbody>'
        + '<tr data-load="10000" title="Click to load 10,000"><td>10,000</td><td>2,000</td><td>8,000</td><td>12,500</td></tr>'
        + '<tr data-load="50000" title="Click to load 50,000"><td>50,000</td><td>10,000</td><td>40,000</td><td>62,500</td></tr>'
        + '<tr data-load="100000" title="Click to load 100,000 (default)"><td>100,000 (default)</td><td>20,000</td><td>80,000</td><td>125,000</td></tr>'
        + '<tr data-load="500000" title="Click to load 500,000"><td>500,000</td><td>100,000</td><td>400,000</td><td>625,000</td></tr>'
        + '<tr data-load="1000000" title="Click to load 1,000,000"><td>1,000,000</td><td>200,000</td><td>800,000</td><td>1,250,000</td></tr>'
        + '</tbody></table></div>'
        + '<p>Pair market flips with your daily reset schedule on the <a href="/aion-2/daily-tracker/">AION 2 Daily &amp; Weekly Tracker</a> (07:00 UTC daily / Wednesday 07:00 UTC weekly), or return to the <a href="/aion-2/">AION 2 tools hub</a> for all global server guides.</p>'
        + '</article>'
        + '<aside class="mg-aside">'
        + '<div class="mg-aside-box"><h3>Exchange Rules</h3><ul class="mg-rule-list">'
        + '<li><span>Market Opened</span><b>Nov 25, 2026</b></li>'
        + '<li><span>Access</span><b>Membership</b></li>'
        + '<li><span>Daily Slots</span><b>10 / day</b></li>'
        + '<li><span>Sales Tax</span><b>20% flat</b></li>'
        + '<li><span>Break-Even</span><b>× 1.25</b></li>'
        + '</ul></div>'
        + '<figure class="mg-aside-fig"><img src="/assets/aion-2/season-missions-kr-ui.webp" alt="AION 2 Season Missions interface" loading="lazy" width="640" height="360"><figcaption>Season missions &amp; weekly reward progression UI.</figcaption></figure>'
        + '<div class="mg-aside-box"><h3>Official Patch Links</h3>'
        + '<p class="mg-ref-line"><a href="https://aion2.plaync.com/en-us/board/update/view?articleId=6b0fd000aeebab965ff06ba5" target="_blank" rel="noopener noreferrer">NC Update Notice</a> · <a href="https://www.ncsoft.com/en/games/aion2" target="_blank" rel="noopener noreferrer">NCSOFT AION 2</a></p></div>'
        + '</aside></section>'
        + '<section class="mg-faq hub-section faq hub-faq" id="faq">'
        + '<p class="sec-label">Questions</p>'
        + '<h2>AION 2 World Market Tax FAQ</h2>'
        + '<details open><summary><h3>What is the exact AION 2 World Market tax formula?</h3></summary>'
        + '<p>The World Market takes a flat 20% sales tax, so <strong>net payout = listing price × 0.8</strong>. For the default 100,000 Kinah listing, tax is 20,000 and you receive 80,000 net.</p></details>'
        + '<details><summary><h3>How much do I need to list an item to break even?</h3></summary>'
        + '<p>Divide your buy price by 0.8 (a +25% markup). If you want to net exactly 100,000 Kinah, list at 125,000. Listing at only +20% above cost loses money after the 20% tax.</p></details>'
        + '<details><summary><h3>When did the World Market open and what are its listing rules?</h3></summary>'
        + '<p>The World Market opened on November 25, 2026 for membership players with 10 daily listing slots and a 20% sales tax. Use the calculator above to verify net profit before listing.</p></details>'
        + '</section>'
        + '</div></main>'
    )
    jl = [
        breadcrumb_jsonld("en", [(home_lbl, home_href), ("AION 2", hub_href), (c["h1"], canon)]),
        {
            "@context": "https://schema.org", "@type": "WebApplication",
            "name": c["h1"], "description": c["desc"], "url": BASE + canon,
            "applicationCategory": "GameApplication", "operatingSystem": "Web", "inLanguage": "en",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        },
    ]
    html_out = page("en", c["title"], c["desc"], canon, alt, body, jsonld=jl, games=("aion-2",), tail=script_block)
    out_path = os.path.join(ROOT, canon.lstrip("/"), "index.html")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("wrote", os.path.relpath(out_path, ROOT))

def build_lang(lang):
    c = COPY[lang]
    is_ru = (lang == "ru")
    canon = "/aion-2/market-tax-calculator/" if not is_ru else "/ru/aion-2/market-tax-calculator/"
    alt = {"en": "/aion-2/market-tax-calculator/", "ru": "/ru/aion-2/market-tax-calculator/"}
    hub_href = "/aion-2/" if not is_ru else "/ru/aion-2/"
    home_lbl = "Home" if not is_ru else "Главная"
    home_href = "/" if not is_ru else "/ru/"
    if not is_ru:
        return build_lang_en_mag(c, canon, alt, hub_href, home_lbl, home_href)

    style_block = """<style>
.am-wrap{max-width:1040px;margin:0 auto;padding:20px 20px 64px}
.am-hero{padding:10px 0 18px;margin-bottom:18px;border-bottom:1px solid #DCE3EC}
.am-meta-row{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px;align-items:center}
.am-badge{display:inline-flex;align-items:center;gap:5px;font-family:var(--mono);font-size:11.5px;font-weight:600;padding:3px 9px;border-radius:6px;border:1px solid #DCE3EC;background:#F8FAFC;color:#334155;letter-spacing:.02em}
.am-badge.live{background:#FFF1F2;border-color:#FECDD3;color:#BE123C}
.am-hero h1{margin:0 0 8px;font-size:clamp(1.65rem,2.8vw,2.15rem);line-height:1.15;letter-spacing:-.025em;color:#0F172A;font-weight:700}
.am-hero p{margin:0;font-size:15px;line-height:1.58;color:#475569;max-width:68ch}
.am-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.08fr);gap:16px;align-items:start}
.am-card{background:#fff;border:1px solid #DCE3EC;border-radius:12px;padding:18px 20px}
.am-seg{display:grid;grid-template-columns:1fr 1fr;background:#F1F5F9;border:1px solid #E2E8F0;border-radius:8px;padding:3px;gap:3px;margin-bottom:16px}
.am-seg button{appearance:none;border:0;background:transparent;color:#475569;font-family:inherit;font-size:13.5px;font-weight:600;padding:8px 10px;border-radius:6px;cursor:pointer;transition:background .15s,color .15s}
.am-seg button:hover{color:#0F172A}
.am-seg button.active{background:#E11D48;color:#fff}
.am-field{margin-bottom:13px}
.am-field label{display:flex;justify-content:space-between;align-items:center;font-size:13px;font-weight:600;color:#1E293B;margin-bottom:5px}
.am-field input{width:100%;border:1px solid #CBD5E1;background:#FAFCFE;border-radius:8px;padding:9px 12px;font-size:16px;font-family:var(--mono);font-variant-numeric:tabular-nums;color:#0F172A;outline:none;transition:border-color .15s,box-shadow .15s,background .15s}
.am-field input:focus{background:#fff;border-color:#E11D48;box-shadow:0 0 0 3px rgba(225,29,72,.12)}
.am-quick{display:flex;gap:5px;flex-wrap:wrap;margin-top:6px}
.am-qbtn{appearance:none;border:1px solid #E2E8F0;background:#F8FAFC;color:#334155;font-family:var(--mono);font-size:12px;font-weight:600;padding:4px 9px;border-radius:6px;cursor:pointer;transition:border-color .15s,background .15s,color .15s}
.am-qbtn:hover{border-color:#E11D48;color:#BE123C;background:#FFF1F2}
.am-row2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.am-presets{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px;padding-top:12px;border-top:1px solid #EEF2F6}
.am-preset{appearance:none;border:1px solid #DCE3EC;background:#fff;color:#334155;font-family:inherit;font-size:12.5px;font-weight:600;padding:5px 10px;border-radius:6px;cursor:pointer;transition:all .15s}
.am-preset:hover{border-color:#94A3B8}
.am-preset.active{background:#FFF1F2;border-color:#E11D48;color:#BE123C}
.am-kpi-top{display:flex;justify-content:space-between;align-items:flex-end;gap:12px;background:#F8FAFC;border:1px solid #DCE3EC;border-left:3px solid #E11D48;border-radius:8px;padding:14px 16px;margin-bottom:12px}
.am-kpi-top span{display:block;font-size:11.5px;font-weight:700;color:#64748B;text-transform:uppercase;letter-spacing:.06em;margin-bottom:2px}
.am-kpi-top strong{font-family:var(--mono);font-size:28px;line-height:1.1;color:#0F172A;font-variant-numeric:tabular-nums}
.am-copy{appearance:none;border:1px solid #CBD5E1;background:#fff;color:#0F172A;font-family:inherit;font-size:12.5px;font-weight:600;padding:7px 11px;border-radius:7px;cursor:pointer;white-space:nowrap;transition:all .15s}
.am-copy:hover{border-color:#E11D48;color:#BE123C;background:#FFF1F2}
.am-copy.done{background:#0D9488;border-color:#0D9488;color:#fff}
.am-kpis{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:12px}
.am-kpi{background:#fff;border:1px solid #E2E8F0;border-radius:8px;padding:10px 12px}
.am-kpi small{display:block;font-size:12px;color:#64748B;margin-bottom:2px}
.am-kpi strong{font-family:var(--mono);font-size:16.5px;color:#0F172A;font-variant-numeric:tabular-nums}
.am-kpi.pos{background:#F0FDFA;border-color:#99F6E4}.am-kpi.pos strong{color:#0F766E}
.am-kpi.neg{background:#FFF1F2;border-color:#FECDD3}.am-kpi.neg strong{color:#BE123C}
.am-bar-meta{display:flex;justify-content:space-between;font-family:var(--mono);font-size:11.5px;color:#475569;margin-bottom:4px}
.am-bar{height:8px;background:#E2E8F0;border-radius:4px;overflow:hidden;display:flex;margin-bottom:12px}
.am-bar-net{background:#0D9488;transition:width .2s ease}.am-bar-tax{background:#E11D48;transition:width .2s ease}
.am-note{background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:10px 12px;font-size:13.5px;color:#334155}
.am-note a{color:#BE123C;font-weight:600;text-decoration:none}.am-note a:hover{text-decoration:underline}
.am-tbl-wrap{margin-top:16px;background:#fff;border:1px solid #DCE3EC;border-radius:12px;padding:18px 20px;overflow-x:auto}
.am-tbl{width:100%;border-collapse:collapse;font-size:14px}
.am-tbl th,.am-tbl td{padding:9px 12px;border-bottom:1px solid #EEF2F6;text-align:left;vertical-align:middle}
.am-tbl th{font-size:11.5px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:#64748B;background:#F8FAFC;border-bottom:1px solid #DCE3EC}
.am-tbl th:not(:first-child),.am-tbl td:not(:first-child){text-align:right}
.am-tbl td{font-family:var(--mono);font-variant-numeric:tabular-nums;color:#0F172A}
.am-tbl tbody tr:nth-child(even){background:#FAFCFE}
.am-tbl tbody tr:hover{background:#FFF1F2}
.am-tbl tr[data-load]{cursor:pointer}
.am-src{margin-top:16px;background:#fff;border:1px solid #DCE3EC;border-radius:12px;padding:18px 20px;font-size:14.5px;line-height:1.62;color:#334155}
.am-src a{color:#BE123C;font-weight:600}
.hub-faq details{border-top:1px solid #EEF2F6;padding:11px 0}.hub-faq details:first-of-type{border-top:0}
.hub-faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:12px;font-weight:600;color:#0F172A}
.hub-faq summary::-webkit-details-marker{display:none}
.hub-faq summary::after{content:"+";font-family:var(--mono);font-size:18px;color:#64748B;flex-shrink:0}
.hub-faq details[open] summary::after{content:"−";color:#E11D48}
.hub-faq summary h3{margin:0;font-size:15px;font-weight:600;line-height:1.4}
.hub-faq details p{margin:8px 0 0;font-size:14.5px;color:#475569}
@media(max-width:780px){.am-grid{grid-template-columns:1fr}.am-kpi-top{flex-direction:column;align-items:flex-start}.am-wrap{padding:14px 14px 48px}}
</style>"""

    script_block = f"""<script>
(function(){{
  var mode='sell';
  var fPrice=document.getElementById('am-price'),fCost=document.getElementById('am-cost'),fQty=document.getElementById('am-qty'),fTax=document.getElementById('am-tax');
  function fmt(n){{return Math.round(n).toLocaleString();}}
  function calc(){{
    var p=Math.max(0,parseFloat(fPrice.value)||0);
    var cost=Math.max(0,parseFloat(fCost.value)||0);
    var qty=Math.max(1,parseInt(fQty.value,10)||1);
    var taxPct=Math.min(99,Math.max(0,parseFloat(fTax.value)||0));
    var rate=taxPct/100;
    var listPer=(mode==='sell')?p:(rate<1?p/(1-rate):0);
    var gross=listPer*qty;
    var taxAmt=gross*rate;
    var net=gross-taxAmt;
    var totalCost=cost*qty;
    var profit=net-totalCost;
    var roi=totalCost>0?((profit/totalCost)*100):0;
    var be=rate<1?(cost/(1-rate)):0;

    document.getElementById('am-main-lbl').textContent=(mode==='sell')?'{c["res_net"]}':'{c["res_minlist"]}';
    document.getElementById('am-main-val').textContent=(mode==='sell')?fmt(net):fmt(listPer);
    document.getElementById('am-gross').textContent=fmt(gross);
    document.getElementById('am-tax-out').textContent='-'+fmt(taxAmt);
    document.getElementById('am-be').textContent=fmt(be);
    var prEl=document.getElementById('am-profit-box');
    var prVal=document.getElementById('am-profit');
    prVal.textContent=(profit>=0?'+':'')+fmt(profit)+(totalCost>0?' ('+roi.toFixed(1)+'%)':'');
    prEl.className='am-kpi '+(profit>=0?'pos':'neg');
    document.getElementById('am-bar-net').style.width=(100-taxPct)+'%';
    document.getElementById('am-bar-tax').style.width=taxPct+'%';

    var rows=[5,10,20,35,50].map(function(m){{
      var wantNet=cost*(1+m/100);
      var lp=rate<1?(wantNet/(1-rate)):0;
      var tx=lp*rate;
      var pf=wantNet-cost;
      return '<tr><td>+'+m+'%</td><td>'+fmt(lp)+'</td><td>-'+fmt(tx)+'</td><td>+'+fmt(pf)+'</td></tr>';
    }}).join('');
    document.getElementById('am-tbl-body').innerHTML=rows;
  }}
  document.querySelectorAll('#am-mode button').forEach(function(b){{
    b.addEventListener('click',function(){{
      mode=b.getAttribute('data-m');
      document.querySelectorAll('#am-mode button').forEach(function(x){{x.classList.toggle('active',x===b);}});
      document.getElementById('am-price-lbl').textContent=(mode==='sell')?'{c["list_lbl"]}':'{c["target_lbl"]}';
      calc();
    }});
  }});
  document.querySelectorAll('.am-preset').forEach(function(b){{
    b.addEventListener('click',function(){{
      fTax.value=b.getAttribute('data-t');
      document.querySelectorAll('.am-preset').forEach(function(x){{x.classList.toggle('active',x===b);}});
      calc();
    }});
  }});
  document.querySelectorAll('.am-qbtn').forEach(function(b){{
    b.addEventListener('click',function(){{
      fPrice.value=b.getAttribute('data-v');
      calc();
    }});
  }});
  document.querySelectorAll('.am-tbl tr[data-load]').forEach(function(tr){{
    tr.addEventListener('click',function(){{
      fPrice.value=tr.getAttribute('data-load');
      calc();
      fPrice.focus({{preventScroll:true}});
      window.scrollTo({{top:0,behavior:'smooth'}});
    }});
  }});
  var copyBtn=document.getElementById('am-copy');
  if(copyBtn){{
    copyBtn.addEventListener('click',function(){{
      var txt='AION 2 World Market ('+fTax.value+'% tax): List '+document.getElementById('am-gross').textContent
        +' -> Tax '+document.getElementById('am-tax-out').textContent
        +' -> Net '+document.getElementById('am-main-val').textContent
        +' Kinah | Break-even '+document.getElementById('am-be').textContent;
      if(navigator.clipboard&&navigator.clipboard.writeText){{
        navigator.clipboard.writeText(txt).catch(function(){{}});
      }}
      copyBtn.textContent='Copied ✓';
      copyBtn.classList.add('done');
      setTimeout(function(){{copyBtn.textContent='Copy summary';copyBtn.classList.remove('done');}},1600);
    }});
  }}
  [fPrice,fCost,fQty,fTax].forEach(function(el){{el.addEventListener('input',calc);}});
  calc();
}})();
</script>"""

    body = (
        f'{style_block}<main id="main" class="am-wrap">'
        + crumbs_html(lang, [("AION 2", hub_href), (c["h1"], None)])
        + f'<section class="am-hero"><div class="am-meta-row"><span class="am-badge live">20% TAX · ACTIVE</span><span class="am-badge">World Market · Nov 25, 2026</span><span class="am-badge">Checked Dec 26, 2026</span></div><h1>{c["h1"]}</h1><p>{c["lede"]}</p></section>'
        + '<section class="am-grid">'
        + '<div class="am-card">'
        + f'<div class="am-seg" id="am-mode"><button class="active" type="button" data-m="sell">{c["mode_sell"]}</button>'
        + f'<button type="button" data-m="rev">{c["mode_rev"]}</button></div>'
        + f'<div class="am-field"><label id="am-price-lbl" for="am-price">{c["list_lbl"]}</label>'
        + '<input id="am-price" type="number" min="0" step="100" value="100000"><div class="am-quick"><button class="am-qbtn" type="button" data-v="10000">10k</button><button class="am-qbtn" type="button" data-v="50000">50k</button><button class="am-qbtn" type="button" data-v="100000">100k</button><button class="am-qbtn" type="button" data-v="500000">500k</button><button class="am-qbtn" type="button" data-v="1000000">1M</button></div></div>'
        + f'<div class="am-field"><label for="am-cost">{c["cost_lbl"]}</label>'
        + '<input id="am-cost" type="number" min="0" step="100" value="65000"></div>'
        + '<div class="am-row2">'
        + f'<div class="am-field"><label for="am-qty">{c["qty_lbl"]}</label><input id="am-qty" type="number" min="1" value="1"></div>'
        + f'<div class="am-field"><label for="am-tax">{c["tax_lbl"]}</label><input id="am-tax" type="number" min="0" max="99" step="0.5" value="20"></div>'
        + '</div>'
        + f'<div class="am-presets"><button class="am-preset active" type="button" data-t="20">{c["preset_wm"]}</button>'
        + f'<button class="am-preset" type="button" data-t="10">{c["preset_10"]}</button>'
        + f'<button class="am-preset" type="button" data-t="5">{c["preset_5"]}</button></div>'
        + '</div>'
        + '<div class="am-card">'
        + f'<div class="am-kpi-top"><div><span id="am-main-lbl">{c["res_net"]}</span><strong id="am-main-val">80,000</strong></div><button class="am-copy" id="am-copy" type="button">Copy summary</button></div>'
        + '<div class="am-kpis">'
        + f'<div class="am-kpi"><small>{c["res_gross"]}</small><strong id="am-gross">100,000</strong></div>'
        + f'<div class="am-kpi neg"><small>{c["res_tax"]}</small><strong id="am-tax-out">-20,000</strong></div>'
        + f'<div class="am-kpi pos" id="am-profit-box"><small>{c["res_profit"]}</small><strong id="am-profit">+15,000</strong></div>'
        + f'<div class="am-kpi"><small>{c["res_be"]}</small><strong id="am-be">81,250</strong></div>'
        + '</div>'
        + '<div class="am-bar-meta"><span>Net kept</span><span>Tax deducted</span></div><div class="am-bar"><div class="am-bar-net" id="am-bar-net" style="width:80%"></div><div class="am-bar-tax" id="am-bar-tax" style="width:20%"></div></div>'
        + f'<div class="am-note">{c["tracker_cta"]}</div>'
        + '</div></section>'
        + f'<section class="am-tbl-wrap"><h2 style="margin:0 0 12px;font-size:18px">{c["tbl_h"]}</h2>'
        + '<table class="am-tbl"><thead><tr>' + "".join(f"<th>{h}</th>" for h in c["tbl_th"]) + '</tr></thead>'
        + '<tbody id="am-tbl-body"></tbody></table></section>'
        + c["guide_html"]
        + f'<section class="am-src"><h2 style="margin:0 0 8px;font-size:17px">{c["src_h"]}</h2><p style="margin:0">{c["src_p"]}</p></section>'
        + '</main>'
    )
    jl = [
        breadcrumb_jsonld(lang, [(home_lbl, home_href), ("AION 2", hub_href), (c["h1"], canon)]),
        {
            "@context": "https://schema.org", "@type": "WebApplication",
            "name": c["h1"], "description": c["desc"], "url": BASE + canon,
            "applicationCategory": "GameApplication", "operatingSystem": "Web", "inLanguage": lang,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        },
    ]
    html_out = page(lang, c["title"], c["desc"], canon, alt, body, jsonld=jl, games=("aion-2",), tail=script_block)
    out_path = os.path.join(ROOT, canon.lstrip("/"), "index.html")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("wrote", os.path.relpath(out_path, ROOT))


def main():
    build_lang("en")
    build_lang("ru")
    print("aion market calculator done")


if __name__ == "__main__":
    main()
