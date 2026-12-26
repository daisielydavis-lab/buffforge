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
            '<tr><td>10,000</td><td>2,000</td><td>8,000</td><td>12,500</td></tr>'
            '<tr><td>50,000</td><td>10,000</td><td>40,000</td><td>62,500</td></tr>'
            '<tr><td>100,000 (default)</td><td>20,000</td><td>80,000</td><td>125,000</td></tr>'
            '<tr><td>500,000</td><td>100,000</td><td>400,000</td><td>625,000</td></tr>'
            '<tr><td>1,000,000</td><td>200,000</td><td>800,000</td><td>1,250,000</td></tr>'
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


def build_lang(lang):
    c = COPY[lang]
    is_ru = (lang == "ru")
    canon = "/aion-2/market-tax-calculator/" if not is_ru else "/ru/aion-2/market-tax-calculator/"
    alt = {"en": "/aion-2/market-tax-calculator/", "ru": "/ru/aion-2/market-tax-calculator/"}
    hub_href = "/aion-2/" if not is_ru else "/ru/aion-2/"
    home_lbl = "Home" if not is_ru else "Главная"
    home_href = "/" if not is_ru else "/ru/"

    style_block = """<style>
.am-wrap{max-width:1040px;margin:0 auto;padding:24px 20px 64px}
.am-hero{background:#fff;border:1px solid #E2E8F0;border-top:3px solid #E11D48;border-radius:16px;padding:26px 28px;margin-bottom:20px;box-shadow:0 6px 20px rgba(15,23,42,.05)}
.am-hero h1{margin:0 0 10px;font-size:clamp(1.75rem,3vw,2.3rem);line-height:1.15;color:#0F172A}
.am-hero p{margin:0;font-size:15.5px;line-height:1.62;color:#334155}
.am-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px;align-items:start}
.am-card{background:#fff;border:1px solid #E2E8F0;border-radius:16px;padding:22px;box-shadow:0 4px 14px rgba(15,23,42,.04)}
.am-seg{display:grid;grid-template-columns:1fr 1fr;background:#F3F6FA;border:1px solid #E2E8F0;border-radius:10px;padding:3px;gap:3px;margin-bottom:18px}
.am-seg button{appearance:none;border:0;background:transparent;color:#475569;font-family:inherit;font-size:14px;font-weight:700;padding:9px 10px;border-radius:8px;cursor:pointer}
.am-seg button.active{background:#E11D48;color:#fff}
.am-field{margin-bottom:14px}
.am-field label{display:block;font-size:14px;font-weight:600;color:#1E293B;margin-bottom:6px}
.am-field input{width:100%;border:1.5px solid #CBD5E1;border-radius:10px;padding:10px 13px;font-size:16px;font-family:var(--mono);color:#0F172A;outline:none}
.am-field input:focus{border-color:#E11D48;box-shadow:0 0 0 3px rgba(225,29,72,.12)}
.am-row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.am-presets{display:flex;gap:7px;flex-wrap:wrap;margin-top:8px}
.am-preset{appearance:none;border:1px solid #CBD5E1;background:#F8FAFC;color:#334155;font-family:inherit;font-size:12.5px;font-weight:600;padding:5px 10px;border-radius:8px;cursor:pointer}
.am-preset.active{background:#FFF1F2;border-color:#E11D48;color:#BE123C}
.am-kpi-main{background:#FFF1F2;border:1px solid rgba(225,29,72,.2);border-radius:12px;padding:16px 18px;margin-bottom:14px}
.am-kpi-main span{display:block;font-size:13px;font-weight:700;color:#BE123C;text-transform:uppercase;letter-spacing:.04em;margin-bottom:4px}
.am-kpi-main strong{font-family:var(--mono);font-size:28px;color:#0F172A;font-variant-numeric:tabular-nums}
.am-kpis{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:14px}
.am-kpi{background:#F8FAFC;border:1px solid #E2E8F0;border-radius:10px;padding:12px 14px}
.am-kpi small{display:block;font-size:12.5px;color:#64748B;margin-bottom:3px}
.am-kpi strong{font-family:var(--mono);font-size:18px;color:#0F172A;font-variant-numeric:tabular-nums}
.am-kpi.pos strong{color:#0F766E}.am-kpi.neg strong{color:#BE123C}
.am-bar{height:12px;background:#E2E8F0;border-radius:999px;overflow:hidden;display:flex;margin:10px 0 6px}
.am-bar-net{background:#0D9488;transition:width .25s ease}.am-bar-tax{background:#E11D48;transition:width .25s ease}
.am-tbl-wrap{margin-top:22px;background:#fff;border:1px solid #E2E8F0;border-radius:16px;padding:20px 22px;overflow-x:auto}
.am-tbl{width:100%;border-collapse:collapse;font-size:14.5px}
.am-tbl th,.am-tbl td{padding:10px 12px;border-bottom:1px solid #EEF2F6;text-align:left}
.am-tbl th{font-size:12.5px;text-transform:uppercase;letter-spacing:.04em;color:#64748B}
.am-tbl td{font-family:var(--mono);font-variant-numeric:tabular-nums;color:#0F172A}
.am-note{margin-top:16px;background:#F0FDFA;border:1px solid rgba(13,148,136,.25);border-radius:12px;padding:13px 16px;font-size:14.5px;color:#115E59}
.am-note a{color:#0F766E;font-weight:700}
.am-src{margin-top:18px;background:#fff;border:1px solid #E2E8F0;border-radius:14px;padding:18px 20px;font-size:14.5px;line-height:1.6;color:#334155}
@media(max-width:780px){.am-grid{grid-template-columns:1fr}}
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
  [fPrice,fCost,fQty,fTax].forEach(function(el){{el.addEventListener('input',calc);}});
  calc();
}})();
</script>"""

    body = (
        f'{style_block}<main id="main" class="am-wrap">'
        + crumbs_html(lang, [("AION 2", hub_href), (c["h1"], None)])
        + f'<section class="am-hero"><h1>{c["h1"]}</h1><p>{c["lede"]}</p></section>'
        + '<section class="am-grid">'
        + '<div class="am-card">'
        + f'<div class="am-seg" id="am-mode"><button class="active" type="button" data-m="sell">{c["mode_sell"]}</button>'
        + f'<button type="button" data-m="rev">{c["mode_rev"]}</button></div>'
        + f'<div class="am-field"><label id="am-price-lbl" for="am-price">{c["list_lbl"]}</label>'
        + '<input id="am-price" type="number" min="0" step="100" value="100000"></div>'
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
        + f'<div class="am-kpi-main"><span id="am-main-lbl">{c["res_net"]}</span><strong id="am-main-val">80,000</strong></div>'
        + '<div class="am-kpis">'
        + f'<div class="am-kpi"><small>{c["res_gross"]}</small><strong id="am-gross">100,000</strong></div>'
        + f'<div class="am-kpi neg"><small>{c["res_tax"]}</small><strong id="am-tax-out">-20,000</strong></div>'
        + f'<div class="am-kpi pos" id="am-profit-box"><small>{c["res_profit"]}</small><strong id="am-profit">+15,000</strong></div>'
        + f'<div class="am-kpi"><small>{c["res_be"]}</small><strong id="am-be">81,250</strong></div>'
        + '</div>'
        + '<div class="am-bar"><div class="am-bar-net" id="am-bar-net" style="width:80%"></div><div class="am-bar-tax" id="am-bar-tax" style="width:20%"></div></div>'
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
