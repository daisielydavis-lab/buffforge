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


def build_lang_en_v2(c, canon, alt, hub_href, home_lbl, home_href):
    style_block = """<style>
body{background:#090C11!important;color:#E6E1D6!important}
.hdr,.site-hdr,header{background:rgba(9,12,17,.92)!important;border-bottom:1px solid rgba(217,177,95,.22)!important;backdrop-filter:blur(10px)}
.hdr a,.site-hdr a,header a{color:#D6D0C4!important}
.hdr a:hover,.site-hdr a:hover,header a:hover{color:#F3CF7A!important}
footer,.ftr,.site-ftr{background:#07090D!important;border-top:1px solid rgba(217,177,95,.18)!important;color:#9A9488!important}
footer a,.ftr a,.site-ftr a{color:#C9BFA9!important}

.ax-page{--bg:#090C11;--bg2:#0F141C;--line:rgba(217,177,95,.22);--line-soft:rgba(255,255,255,.09);--gold:#D9B15F;--gold-hi:#F3CF7A;--ivory:#F5F0E6;--muted:#9CA3AF;--crimson:#E11D48;--teal:#2DD4BF;--serif:Georgia,"Iowan Old Style","Palatino Linotype",serif;
color:var(--ivory);padding-bottom:84px;background:radial-gradient(ellipse 90% 420px at 50% 0%,rgba(217,177,95,.09),transparent 70%),var(--bg)}
.ax-hero{position:relative;overflow:hidden;border-bottom:1px solid var(--line);background:#0B0E14}
.ax-hero::before{content:"";position:absolute;inset:0;background:url('/assets/aion-2/duty-daily-reset-ui.webp') right 18% center/cover no-repeat;opacity:.22;filter:saturate(.85) contrast(1.08);pointer-events:none}
.ax-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#090C11 0%,rgba(9,12,17,.94) 42%,rgba(9,12,17,.58) 76%,rgba(9,12,17,.88) 100%),linear-gradient(180deg,rgba(9,12,17,.35) 0%,rgba(9,12,17,0) 40%,#090C11 100%);pointer-events:none}
.ax-hero-in{position:relative;z-index:1;max-width:1200px;margin:0 auto;padding:20px 24px 36px}
.ax-hero-in .crumbs,.ax-hero-in nav[aria-label*="bread" i]{margin-bottom:22px;font-size:12px;color:var(--muted)}
.ax-hero-in .crumbs a,.ax-hero-in nav a{color:var(--gold);text-decoration:none}
.ax-eyebrow{display:flex;align-items:center;gap:10px;font-family:var(--mono);font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);margin-bottom:12px}
.ax-eyebrow::before{content:"";display:inline-block;width:28px;height:1px;background:var(--gold)}
.ax-eyebrow .dot{width:6px;height:6px;background:var(--crimson);transform:rotate(45deg);display:inline-block}
.ax-hero h1{margin:0 0 12px;font-family:var(--serif);font-size:clamp(2rem,4vw,3.1rem);font-weight:700;line-height:1.08;letter-spacing:-.01em;color:#FAF6EE;max-width:18ch;text-shadow:0 2px 24px rgba(0,0,0,.6)}
.ax-hero p{margin:0;font-size:15.5px;line-height:1.62;color:#C7C2B8;max-width:58ch}
.ax-meta-strip{display:flex;flex-wrap:wrap;gap:20px;margin-top:24px;padding-top:16px;border-top:1px solid var(--line-soft);font-family:var(--mono);font-size:11.5px;color:#A8A298;letter-spacing:.04em}
.ax-meta-strip b{color:var(--gold-hi);font-weight:600;margin-right:6px}

.ax-shell{max-width:1200px;margin:0 auto;padding:34px 24px 0}
.ax-desk{display:grid;grid-template-columns:380px minmax(0,1fr);gap:0;border:1px solid var(--line);background:var(--bg2)}
.ax-controls{padding:24px;border-right:1px solid var(--line);background:#0C1017}
.ax-sec-tag{font-family:var(--mono);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);margin:0 0 14px;display:flex;justify-content:space-between;align-items:center}
.ax-seg{display:grid;grid-template-columns:1fr 1fr;border-bottom:1px solid var(--line-soft);margin-bottom:20px;gap:4px}
.ax-seg button{appearance:none;border:0;border-bottom:2px solid transparent;background:transparent;color:#9CA3AF;font-family:inherit;font-size:13px;font-weight:600;padding:10px 6px 12px;cursor:pointer;transition:color .15s,border-color .15s;text-align:center}
.ax-seg button:hover{color:var(--ivory)}
.ax-seg button.active{color:var(--gold-hi);border-bottom-color:var(--gold)}

.ax-field{padding:11px 0;border-bottom:1px solid var(--line-soft)}
.ax-field:last-of-type{border-bottom:0}
.ax-field label{display:block;font-size:12px;letter-spacing:.04em;text-transform:uppercase;color:#B4AEA3;margin-bottom:6px;font-weight:600}
.ax-field input{width:100%;border:0;border-bottom:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.03);border-radius:0;padding:8px 10px;font-size:20px;font-family:var(--mono);font-variant-numeric:tabular-nums;color:#FAF6EE;outline:none;transition:border-color .15s,background .15s}
.ax-field input:focus{border-bottom-color:var(--gold);background:rgba(217,177,95,.07)}
.ax-quick{display:flex;gap:0;margin-top:8px;border:1px solid var(--line-soft)}
.ax-qbtn{flex:1;appearance:none;border:0;border-right:1px solid var(--line-soft);background:transparent;color:#B4AEA3;font-family:var(--mono);font-size:11.5px;padding:6px 4px;cursor:pointer;transition:background .15s,color .15s}
.ax-qbtn:last-child{border-right:0}
.ax-qbtn:hover{background:rgba(217,177,95,.14);color:var(--gold-hi)}
.ax-row2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ax-presets{display:flex;gap:6px;flex-wrap:wrap;margin-top:14px}
.ax-preset{appearance:none;border:1px solid var(--line-soft);background:transparent;color:#A8A298;font-family:var(--mono);font-size:11.5px;padding:6px 10px;border-radius:2px;cursor:pointer;transition:all .15s}
.ax-preset:hover{border-color:var(--gold);color:var(--ivory)}
.ax-preset.active{border-color:var(--gold);background:rgba(217,177,95,.14);color:var(--gold-hi)}

.ax-stage{padding:26px 30px;display:flex;flex-direction:column;justify-content:space-between;background:linear-gradient(180deg,#111722 0%,#0D121A 100%)}
.ax-hero-kpi{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;padding-bottom:20px;border-bottom:1px solid var(--line)}
.ax-kpi-kicker{font-family:var(--mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);margin-bottom:6px;display:block}
.ax-kpi-num{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.ax-kpi-num strong{font-family:var(--mono);font-size:clamp(2.3rem,4.2vw,3.4rem);line-height:1;color:#FAF6EE;font-variant-numeric:tabular-nums;letter-spacing:-.02em}
.ax-kpi-num em{font-style:normal;font-family:var(--serif);font-size:14px;letter-spacing:.18em;color:var(--gold);text-transform:uppercase}
.ax-copy{appearance:none;border:1px solid var(--gold);background:rgba(217,177,95,.1);color:var(--gold-hi);font-family:var(--mono);font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;padding:9px 14px;border-radius:2px;cursor:pointer;white-space:nowrap;transition:all .15s}
.ax-copy:hover{background:var(--gold);color:#090C11}
.ax-copy.done{background:var(--teal);border-color:var(--teal);color:#06231F}

.ax-ledger{margin:18px 0 16px;display:flex;flex-direction:column;gap:9px;font-family:var(--mono);font-size:13.5px}
.ax-led-row{display:flex;align-items:baseline;gap:10px;color:#CFC9BD}
.ax-led-row .dots{flex:1;border-bottom:1px dotted rgba(255,255,255,.16);transform:translateY(-3px)}
.ax-led-row strong{font-variant-numeric:tabular-nums;color:#FAF6EE;font-size:15px}
.ax-led-row.neg strong{color:#FB7185}
.ax-led-row.pos strong{color:var(--teal)}

.ax-bar-wrap{margin:4px 0 22px}
.ax-bar-meta{display:flex;justify-content:space-between;font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:#9CA3AF;margin-bottom:6px}
.ax-bar{height:4px;background:rgba(255,255,255,.1);display:flex;overflow:hidden}
.ax-bar-net{background:var(--teal);transition:width .2s ease}
.ax-bar-tax{background:var(--crimson);transition:width .2s ease}

.ax-margin-block{padding-top:16px;border-top:1px solid var(--line-soft)}
.ax-tbl{width:100%;border-collapse:collapse;font-size:13.5px}
.ax-tbl th,.ax-tbl td{padding:9px 10px;border-bottom:1px solid var(--line-soft);text-align:left;vertical-align:middle}
.ax-tbl th{font-family:var(--mono);font-size:10.5px;font-weight:600;text-transform:uppercase;letter-spacing:.12em;color:var(--gold);border-bottom:1px solid var(--line)}
.ax-tbl th:not(:first-child),.ax-tbl td:not(:first-child){text-align:right}
.ax-tbl td{font-family:var(--mono);font-variant-numeric:tabular-nums;color:#E6E1D6}
.ax-tbl tbody tr:hover{background:rgba(217,177,95,.09)}
.ax-tbl tr[data-load]{cursor:pointer}
.ax-tbl tr[data-load] td:first-child{color:var(--gold-hi)}
.ax-note{margin-top:16px;padding-top:12px;border-top:1px solid var(--line-soft);font-size:13px;color:#A8A298}
.ax-note a{color:var(--gold-hi);text-decoration:none;border-bottom:1px solid rgba(243,207,122,.4)}.ax-note a:hover{border-bottom-color:var(--gold-hi)}

.ax-editorial{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(260px,.75fr);gap:42px;margin-top:48px;align-items:start}
.ax-prose h2{font-family:var(--serif);font-size:1.55rem;line-height:1.25;color:#FAF6EE;margin:0 0 14px;padding-bottom:10px;border-bottom:1px solid var(--line)}
.ax-prose p{font-size:15px;line-height:1.72;color:#CFC9BD;margin:0 0 14px}
.ax-prose ul{margin:0 0 18px 18px;padding:0;line-height:1.75;color:#CFC9BD}
.ax-prose li strong{color:#FAF6EE}
.ax-prose code{font-family:var(--mono);font-size:13px;color:var(--gold-hi);background:rgba(217,177,95,.1);padding:2px 6px}
.ax-callout{border-left:2px solid var(--gold);padding:12px 18px;margin:20px 0;background:rgba(217,177,95,.05)}
.ax-prose a{color:var(--gold-hi);text-decoration:none;border-bottom:1px solid rgba(243,207,122,.35)}
.ax-prose a:hover{border-bottom-color:var(--gold-hi)}
.ax-tbl-scroll{overflow-x:auto;margin:20px 0 14px;border:1px solid var(--line-soft);background:#0C1017}

.ax-rail{position:sticky;top:84px;display:flex;flex-direction:column;gap:20px}
.ax-rail-box{border-top:2px solid var(--gold);background:#0E131B;padding:18px 20px;border-left:1px solid var(--line-soft);border-right:1px solid var(--line-soft);border-bottom:1px solid var(--line-soft)}
.ax-rail-box h3{font-family:var(--mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);margin:0 0 12px}
.ax-rail-list{list-style:none;margin:0;padding:0;font-size:13.5px;color:#CFC9BD}
.ax-rail-list li{display:flex;justify-content:space-between;gap:10px;padding:7px 0;border-bottom:1px solid var(--line-soft)}
.ax-rail-list li:last-child{border-bottom:0}
.ax-rail-list b{font-family:var(--mono);color:#FAF6EE;font-weight:600;text-align:right}
.ax-rail-fig{margin:0;border:1px solid var(--line-soft);background:#0C1017;overflow:hidden}
.ax-rail-fig img{width:100%;height:auto;display:block;opacity:.92}
.ax-rail-fig figcaption{padding:9px 12px;font-family:var(--mono);font-size:11px;color:#9CA3AF;border-top:1px solid var(--line-soft)}
.ax-rail-src{font-size:13px;line-height:1.65;color:#A8A298;margin:0}
.ax-rail-src a{color:var(--gold-hi);text-decoration:none;border-bottom:1px solid rgba(243,207,122,.35)}

.ax-faq{margin-top:52px;padding-top:28px;border-top:1px solid var(--line)}
.ax-faq .sec-label{font-family:var(--mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);margin:0 0 6px}
.ax-faq h2{font-family:var(--serif);font-size:1.55rem;color:#FAF6EE;margin:0 0 16px}
.ax-faq details{border-top:1px solid var(--line-soft);padding:14px 0}
.ax-faq details:last-of-type{border-bottom:1px solid var(--line-soft)}
.ax-faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:16px}
.ax-faq summary::-webkit-details-marker{display:none}
.ax-faq summary h3{margin:0;font-size:15.5px;font-weight:600;color:#FAF6EE;line-height:1.4}
.ax-faq summary::after{content:"+";font-family:var(--mono);font-size:20px;color:var(--gold);flex-shrink:0}
.ax-faq details[open] summary::after{content:"−";color:var(--crimson)}
.ax-faq details p{margin:10px 0 2px;font-size:14.5px;line-height:1.68;color:#C7C2B8;max-width:74ch}

@media(max-width:940px){
  .ax-desk{grid-template-columns:1fr}
  .ax-controls{border-right:0;border-bottom:1px solid var(--line)}
  .ax-editorial{grid-template-columns:1fr;gap:28px}
  .ax-rail{position:static}
}
@media(max-width:600px){
  .ax-hero-in,.ax-shell{padding-left:16px;padding-right:16px}
  .ax-controls,.ax-stage{padding:18px}
  .ax-hero-kpi{flex-direction:column;align-items:flex-start}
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
    prEl.className='ax-led-row '+(profit>=0?'pos':'neg');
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
  document.querySelectorAll('.ax-preset').forEach(function(b){{
    b.addEventListener('click',function(){{
      fTax.value=b.getAttribute('data-t');
      document.querySelectorAll('.ax-preset').forEach(function(x){{x.classList.toggle('active',x===b);}});
      calc();
    }});
  }});
  document.querySelectorAll('.ax-qbtn').forEach(function(b){{
    b.addEventListener('click',function(){{
      fPrice.value=b.getAttribute('data-v');
      calc();
    }});
  }});
  document.querySelectorAll('.ax-tbl tr[data-load]').forEach(function(tr){{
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
        f'{style_block}<main id="main" class="ax-page">'
        '<section class="ax-hero"><div class="ax-hero-in">'
        + crumbs_html("en", [("AION 2", hub_href), (c["h1"], None)])
        + '<div class="ax-eyebrow"><span class="dot"></span><span>AION 2 // Global Exchange Ledger</span></div>'
        + f'<h1>{c["h1"]}</h1><p>{c["lede"]}</p>'
        + '<div class="ax-meta-strip">'
        + '<span><b>TAX</b>20% flat sales tax</span>'
        + '<span><b>SLOTS</b>10 daily listings</span>'
        + '<span><b>PATCH</b>Nov 25, 2026</span>'
        + '<span><b>CHECKED</b>Dec 26, 2026</span>'
        + '</div></div></section>'
        + '<div class="ax-shell">'
        + '<section class="ax-desk" aria-label="World Market Tax Calculator">'
        + '<div class="ax-controls">'
        + '<p class="ax-sec-tag"><span>Order Ticket</span><span>01 / INPUT</span></p>'
        + f'<div class="ax-seg" id="am-mode"><button class="active" type="button" data-m="sell">{c["mode_sell"]}</button>'
        + f'<button type="button" data-m="rev">{c["mode_rev"]}</button></div>'
        + f'<div class="ax-field"><label id="am-price-lbl" for="am-price">{c["list_lbl"]}</label>'
        + '<input id="am-price" type="number" min="0" step="100" value="100000">'
        + '<div class="ax-quick"><button class="ax-qbtn" type="button" data-v="10000">10k</button><button class="ax-qbtn" type="button" data-v="50000">50k</button><button class="ax-qbtn" type="button" data-v="100000">100k</button><button class="ax-qbtn" type="button" data-v="500000">500k</button><button class="ax-qbtn" type="button" data-v="1000000">1M</button></div></div>'
        + f'<div class="ax-field"><label for="am-cost">{c["cost_lbl"]}</label>'
        + '<input id="am-cost" type="number" min="0" step="100" value="65000"></div>'
        + '<div class="ax-row2">'
        + f'<div class="ax-field"><label for="am-qty">{c["qty_lbl"]}</label><input id="am-qty" type="number" min="1" value="1"></div>'
        + f'<div class="ax-field"><label for="am-tax">{c["tax_lbl"]}</label><input id="am-tax" type="number" min="0" max="99" step="0.5" value="20"></div>'
        + '</div>'
        + f'<div class="ax-presets"><button class="ax-preset active" type="button" data-t="20">{c["preset_wm"]}</button>'
        + f'<button class="ax-preset" type="button" data-t="10">{c["preset_10"]}</button>'
        + f'<button class="ax-preset" type="button" data-t="5">{c["preset_5"]}</button></div>'
        + '</div>'
        + '<div class="ax-stage"><div>'
        + '<p class="ax-sec-tag"><span>Settlement Receipt</span><span>02 / LIVE OUTPUT</span></p>'
        + f'<div class="ax-hero-kpi"><div><span class="ax-kpi-kicker" id="am-main-lbl">{c["res_net"]}</span>'
        + '<div class="ax-kpi-num"><strong id="am-main-val">80,000</strong><em>Kinah</em></div></div>'
        + '<button class="ax-copy" id="am-copy" type="button">Copy summary</button></div>'
        + '<div class="ax-ledger">'
        + f'<div class="ax-led-row"><span>{c["res_gross"]}</span><span class="dots"></span><strong id="am-gross">100,000</strong></div>'
        + f'<div class="ax-led-row neg"><span>{c["res_tax"]}</span><span class="dots"></span><strong id="am-tax-out">-20,000</strong></div>'
        + f'<div class="ax-led-row pos" id="am-profit-box"><span>{c["res_profit"]}</span><span class="dots"></span><strong id="am-profit">+15,000</strong></div>'
        + f'<div class="ax-led-row"><span>{c["res_be"]}</span><span class="dots"></span><strong id="am-be">81,250</strong></div>'
        + '</div>'
        + '<div class="ax-bar-wrap"><div class="ax-bar-meta"><span>Net kept</span><span>Tax deducted</span></div>'
        + '<div class="ax-bar"><div class="ax-bar-net" id="am-bar-net" style="width:80%"></div><div class="ax-bar-tax" id="am-bar-tax" style="width:20%"></div></div></div>'
        + f'<div class="ax-margin-block"><p class="ax-sec-tag" style="margin-bottom:8px"><span>{c["tbl_h"]}</span><span>AUTO</span></p>'
        + '<table class="ax-tbl"><thead><tr>' + "".join(f"<th>{h}</th>" for h in c["tbl_th"]) + '</tr></thead>'
        + '<tbody id="am-tbl-body"></tbody></table></div>'
        + '</div>'
        + f'<div class="ax-note">{c["tracker_cta"]}</div>'
        + '</div></section>'
        + '<section class="ax-editorial">'
        + '<div class="ax-prose">'
        + '<h2>How the 20% World Market Tax Works &amp; Default Example</h2>'
        + '<p>The AION 2 <strong>World Market</strong> opened on <strong>November 25, 2026</strong> for membership players with <strong>10 daily listing slots</strong> and a flat <strong>20% sales tax</strong>. With the default input of <strong>100,000 Kinah</strong>, the market deducts <strong>20,000 Kinah</strong> in tax and pays out <strong>80,000 Kinah</strong> net.</p>'
        + '<p>Three formulas cover every flip or craft decision:</p>'
        + '<ul>'
        + '<li><strong>Net payout:</strong> <code>listing price × 0.8</code> (e.g., 100,000 → 80,000 net after 20,000 tax)</li>'
        + '<li><strong>Reverse listing price:</strong> <code>target net payout ÷ 0.8</code> (to net <strong>100,000</strong>, list at <strong>125,000</strong>)</li>'
        + '<li><strong>Break-even listing price:</strong> <code>buy price ÷ 0.8</code> (requires a <strong>+25% markup</strong> just to break even)</li>'
        + '</ul>'
        + '<div class="ax-callout"><p style="margin:0"><strong>Worked flip example:</strong> Buy an item for <strong>80,000 Kinah</strong> and resell it at <strong>105,000 Kinah</strong>. After the 20% sales tax, your net payout is <strong>84,000 Kinah</strong> (<code>105,000 × 0.8</code>), leaving <strong>4,000 Kinah</strong> profit. Always check your numbers before spending one of your 10 daily listing slots, especially after <strong>Season 2</strong> launched on <strong>December 16, 2026</strong> with the new <strong>Brawler</strong> class.</p></div>'
        + '<p style="font-size:13px;color:#9CA3AF;margin-bottom:8px">Click any tier row below to load that listing price into the calculator above:</p>'
        + '<div class="ax-tbl-scroll"><table class="ax-tbl"><thead><tr><th>Tier (Listing / Buy)</th><th>20% Tax (at Listing)</th><th>Net Payout (×0.8)</th><th>Break-Even List (÷0.8)</th></tr></thead><tbody>'
        + '<tr data-load="10000" title="Click to load 10,000"><td>10,000</td><td>2,000</td><td>8,000</td><td>12,500</td></tr>'
        + '<tr data-load="50000" title="Click to load 50,000"><td>50,000</td><td>10,000</td><td>40,000</td><td>62,500</td></tr>'
        + '<tr data-load="100000" title="Click to load 100,000 (default)"><td>100,000 (default)</td><td>20,000</td><td>80,000</td><td>125,000</td></tr>'
        + '<tr data-load="500000" title="Click to load 500,000"><td>500,000</td><td>100,000</td><td>400,000</td><td>625,000</td></tr>'
        + '<tr data-load="1000000" title="Click to load 1,000,000"><td>1,000,000</td><td>200,000</td><td>800,000</td><td>1,250,000</td></tr>'
        + '</tbody></table></div>'
        + '<p>Pair market flips with your daily reset schedule on the <a href="/aion-2/daily-tracker/">AION 2 Daily &amp; Weekly Tracker</a> (07:00 UTC daily / Wednesday 07:00 UTC weekly), or return to the <a href="/aion-2/">AION 2 tools hub</a> for all global server guides.</p>'
        + '</div>'
        + '<aside class="ax-rail">'
        + '<div class="ax-rail-box"><h3>Exchange Rules</h3><ul class="ax-rail-list">'
        + '<li><span>Market Opened</span><b>Nov 25, 2026</b></li>'
        + '<li><span>Access</span><b>Membership</b></li>'
        + '<li><span>Daily Slots</span><b>10 / day</b></li>'
        + '<li><span>Sales Tax</span><b>20% flat</b></li>'
        + '<li><span>Break-even</span><b>× 1.25</b></li>'
        + '</ul></div>'
        + '<figure class="ax-rail-fig"><img src="/assets/aion-2/duty-daily-reset-ui.webp" alt="AION 2 in-game Duty interface" loading="lazy" width="640" height="440"><figcaption>AION 2 in-game UI reference (Duty &amp; reset screen).</figcaption></figure>'
        + f'<div class="ax-rail-box"><h3>{c["src_h"]}</h3>'
        + '<p class="ax-rail-src" style="margin-bottom:10px">Official references: <a href="https://aion2.plaync.com/en-us/board/update/view?articleId=6b0fd000aeebab965ff06ba5" target="_blank" rel="noopener noreferrer">NC Update Notice</a> · <a href="https://www.ncsoft.com/en/games/aion2" target="_blank" rel="noopener noreferrer">NCSOFT AION 2</a> (checked Dec 26, 2026).</p>'
        + f'<p class="ax-rail-src">{c["src_p"]}</p></div>'
        + '</aside></section>'
        + '<section class="ax-faq hub-section faq hub-faq" id="faq">'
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
        return build_lang_en_v2(c, canon, alt, hub_href, home_lbl, home_href)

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
