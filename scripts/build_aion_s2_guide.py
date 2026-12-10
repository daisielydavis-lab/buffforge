#!/usr/bin/env python3
"""AION 2 Season 2 Complete Guide (Dec 16, 2026) + KR/TW Winter Roadmap (EN + RU).

Run: cd <repo root> && python3 scripts/build_aion_s2_guide.py
Season 2 start (Wed 16 Dec 2026, after maintenance) verified 29 Nov 2026 against:
- Official Steam Season 2 Roadmap Notice (23 Nov 2026)
- NC America Tico Direct YouTube stream (23 Nov 2026, aY4wguoKvX4)
- Timesaver.gg Global Season 2, Brawler & KR/TW Winter Roadmap guides
- BlazingBoost & Inven Global 1st Anniversary coverage

Dec 2, 2026 Global row re-checked 6 Dec 2026 against NC [Notice] Patch Notes | Dec. 2.
That cell is Atreia’s Winter Welcome (cube boost + Pledge of Dawn), not Ludra Hunt.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import (BASE, breadcrumb_jsonld, crumbs_html, page)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STEAM_S2 = "https://store.steampowered.com/news/app/3393110/view/675137971401262388?snr=1_49_4_1593_salesmartrecentevents&curator_clanid=41316928"
NC_DEC2 = "https://aion2.plaync.com/en-us/board/update/view?articleId=6b0fd000aeebab965ff06ba5"
TICO_YT = "https://www.youtube.com/watch?v=aY4wguoKvX4"
TS_S2 = "https://timesaver.gg/blog/aion-2-season-2-release-date"
TS_BRAWLER = "https://timesaver.gg/blog/aion-2-brawler"
TS_KR = "https://timesaver.gg/blog/aion-2-roadmap"
BB_S2 = "https://blazingboost.com/aion-2-boost/aion-2-season-2-roadmap"
INVEN_ANN = "https://www.invenglobal.com/articles/28317/aion-2-1st-anniversary-festival-unveils-major-winter-season-update"

STYLE = """<style>
.ag-wrap{max-width:980px;margin:0 auto;padding:24px 20px 68px}
.ag-hero{background:#fff;border:1px solid #E2E8F0;border-top:3px solid #E11D48;border-radius:16px;padding:26px 28px;margin-bottom:22px;box-shadow:0 8px 24px rgba(15,23,42,.05)}
.ag-meta{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:12px;font-family:var(--mono);font-size:12px;font-weight:700}
.ag-pill{background:#FFF1F2;color:#BE123C;padding:4px 10px;border-radius:999px;border:1px solid rgba(225,29,72,.22)}
.ag-pill.date{background:#F3F6FA;color:#334155;border-color:#E2E8F0}
.ag-hero h1{margin:0 0 12px;font-size:clamp(1.8rem,3.2vw,2.45rem);line-height:1.15;color:#0F172A;letter-spacing:-.025em}
.ag-hero p.lede{margin:0 0 18px;font-size:16px;line-height:1.65;color:#334155}
.ag-cd-box{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;background:#FFF1F2;border:1px solid rgba(225,29,72,.2);border-radius:12px;padding:14px 18px;margin-bottom:16px}
.ag-cd-box strong{font-family:var(--mono);font-size:20px;color:#BE123C;font-variant-numeric:tabular-nums}
.ag-signals{display:flex;flex-wrap:wrap;gap:8px}
.ag-sig{font-size:13.5px;font-weight:600;color:#0F172A;background:#F8FAFC;border:1px solid #CBD5E1;padding:6px 12px;border-radius:9px;text-decoration:none}
.ag-sig:hover{border-color:#E11D48;color:#BE123C}
.ag-toc{background:#fff;border:1px solid #E2E8F0;border-radius:14px;padding:18px 22px;margin-bottom:24px}
.ag-toc h2{margin:0 0 10px;font-size:15px;text-transform:uppercase;letter-spacing:.05em;color:#64748B}
.ag-toc-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 18px}
.ag-toc a{font-size:15px;font-weight:600;color:#0F172A;text-decoration:none}
.ag-toc a:hover{color:#E11D48}
.ag-sec{background:#fff;border:1px solid #E2E8F0;border-radius:16px;padding:24px 26px;margin-bottom:20px;box-shadow:0 3px 12px rgba(15,23,42,.03)}
.ag-sec h2{margin:0 0 12px;font-size:21px;line-height:1.25;color:#0F172A;letter-spacing:-.02em}
.ag-sec h3{margin:18px 0 8px;font-size:17.5px;color:#0F172A}
.ag-sec p,.ag-sec li{font-size:15.5px;line-height:1.68;color:#334155}
.ag-sec a{color:#BE123C;font-weight:600}
.ag-video{position:relative;aspect-ratio:16/9;border-radius:12px;overflow:hidden;background:#0F172A;margin:14px 0}
.ag-video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.ag-tbl-wrap{overflow-x:auto;margin:14px 0}
.ag-tbl{width:100%;border-collapse:collapse;font-size:14.5px}
.ag-tbl th,.ag-tbl td{padding:11px 13px;border-bottom:1px solid #E2E8F0;text-align:left;vertical-align:top}
.ag-tbl th{background:#F8FAFC;font-size:12.5px;text-transform:uppercase;letter-spacing:.04em;color:#475569;font-weight:700}
.ag-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:14px 0}
.ag-card{background:#F8FAFC;border:1px solid #E2E8F0;border-left:4px solid #E11D48;border-radius:12px;padding:15px 17px}
.ag-card h3{margin:0 0 6px;font-size:16.5px}
.ag-card p{margin:0;font-size:14.5px;line-height:1.58}
.ag-chk-list{display:grid;gap:9px;margin:14px 0}
.ag-chk{display:flex;align-items:flex-start;gap:11px;padding:12px 14px;background:#F8FAFC;border:1px solid #E2E8F0;border-radius:11px;cursor:pointer;font-size:15px;color:#1E293B}
.ag-chk input{width:18px;height:18px;accent-color:#0D9488;margin-top:2px;flex-shrink:0}
.ag-chk.done{background:#F0FDFA;border-color:rgba(13,148,136,.35);text-decoration:line-through;color:#64748B}
.ag-tools{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:14px}
.ag-tool-link{display:block;padding:16px 18px;background:#FFF1F2;border:1px solid rgba(225,29,72,.22);border-radius:12px;text-decoration:none;color:#0F172A}
.ag-tool-link:hover{border-color:#E11D48}
.ag-tool-link strong{display:block;font-size:16px;color:#BE123C;margin-bottom:4px}
.ag-tool-link span{font-size:14px;color:#334155}
.ag-faq details{border-top:1px solid #E2E8F0;padding:13px 0}
.ag-faq details:first-of-type{border-top:0}
.ag-faq summary{font-weight:700;font-size:16px;color:#0F172A;cursor:pointer}
.ag-faq p{margin:8px 0 0}
@media(max-width:740px){.ag-toc-grid,.ag-cards,.ag-tools{grid-template-columns:1fr}}
</style>"""

SCRIPT = """<script>
(function(){
  var TARGET=Date.UTC(2026,11,16,8,0,0);
  function pad(n){return n<10?'0'+n:''+n;}
  function tick(){
    var d=Math.max(0,TARGET-Date.now());
    var el=document.getElementById('ag-s2-cd');
    if(el) el.textContent=Math.floor(d/86400000)+'d '+pad(Math.floor((d%86400000)/3600000))+'h '+pad(Math.floor((d%3600000)/60000))+'m '+pad(Math.floor((d%60000)/1000))+'s';
  }
  tick(); setInterval(tick,1000);
  var K='bf_aion_s2_prep_v1', saved={};
  try{saved=JSON.parse(localStorage.getItem(K)||'{}');}catch(e){}
  document.querySelectorAll('[data-s2c]').forEach(function(cb){
    var id=cb.getAttribute('data-s2c');
    if(saved[id]){cb.checked=true;cb.parentElement.classList.add('done');}
    cb.addEventListener('change',function(){
      saved[id]=cb.checked; cb.parentElement.classList.toggle('done',cb.checked);
      try{localStorage.setItem(K,JSON.stringify(saved));}catch(e){}
    });
  });
})();
</script>"""


def build_en():
    canon = "/aion-2/season-2-guide/"
    alt = {"en": "/aion-2/season-2-guide/", "ru": "/ru/aion-2/season-2-guide/"}
    title = "AION 2 Season 2 Guide (Dec 16): Brawler & Roadmap — BuffForge"
    desc = "AION 2 Global Season 2 guide (Dec 16, 2026): Brawler class, Abyss Middle Layer & Outland, new Expeditions, Jan Housing, and KR/TW Lv.55 roadmap."

    checks = [
        ("c1", "Spend all Season 1 seasonal coins before the Dec 15/16 maintenance cutoff."),
        ("c2", "Burn expiring Season 1 Odyle Energy (confirmed to expire on Dec 16)."),
        ("c3", "Cap weekly Corroded Decontamination Facility raid event coins before Season 1 ends."),
        ("c4", "Keep 1 free character slot on your main server if you plan to level Brawler (no Class Change Ticket on Global)."),
        ("c5", "Hold back spare upgrade mats on undecided mains until Dec 16 Season 2 patch notes drop."),
        ("c6", "Price your World Market / Exchange listings with the 20% tax factored in."),
    ]
    chk_html = "".join(f'<label class="ag-chk"><input type="checkbox" data-s2c="{k}"><span>{txt}</span></label>' for k, txt in checks)

    body = (
        f'{STYLE}<main id="main" class="ag-wrap">'
        + crumbs_html("en", [("AION 2", "/aion-2/"), ("Season 2 Guide (Dec 16, 2026)", None)])
        + '<section class="ag-hero">'
        + '<div class="ag-meta"><span class="ag-pill">OFFICIAL ROADMAP · DEC 16, 2026</span><span class="ag-pill date">Verified Dec 6, 2026</span></div>'
        + '<h1>AION 2 Season 2 Complete Guide: Release Date, Brawler, How to Prepare &amp; KR/TW Winter Update</h1>'
        + '<p class="lede">NCSoft officially confirmed that <strong>AION 2 Global Season 2 starts Wednesday, December 16, 2026</strong> after scheduled maintenance. This guide breaks down every confirmed December &amp; January feature, how the new Gauntlet Brawler plays, what expires at the end of Season 1, and what is simultaneously happening on the Korean &amp; Taiwanese servers.</p>'
        + '<div class="ag-cd-box"><span>Estimated countdown to Dec 16, 2026 (Wed) launch window</span><strong id="ag-s2-cd">--d --h --m --s</strong></div>'
        + f'<div class="ag-signals"><a class="ag-sig" href="{STEAM_S2}" target="_blank" rel="noopener noreferrer">Official Steam Roadmap ↗</a>'
        + f'<a class="ag-sig" href="{TICO_YT}" target="_blank" rel="noopener noreferrer">Tico Direct Dev Stream ↗</a>'
        + f'<a class="ag-sig" href="{TS_S2}" target="_blank" rel="noopener noreferrer">Season 2 Cutoff Breakdown ↗</a>'
        + f'<a class="ag-sig" href="{TS_KR}" target="_blank" rel="noopener noreferrer">KR/TW Winter Roadmap ↗</a></div></section>'
        + '<nav class="ag-toc"><h2>In this guide</h2><div class="ag-toc-grid">'
        + '<a href="#when">1. Release Date &amp; Official Dev Preview</a>'
        + '<a href="#dec-jan">2. Global Season 2 Roadmap (Dec &amp; Jan)</a>'
        + '<a href="#brawler">3. New Class: Brawler &amp; Reroll Strategy</a>'
        + '<a href="#prep">4. How to Play &amp; Season 1 Prep Checklist</a>'
        + '<a href="#krtw">5. KR &amp; TW Winter Update Comparison</a>'
        + '<a href="#faq">6. Season 2 FAQ</a></div></nav>'

        + '<section class="ag-sec" id="when"><h2>1. When Does AION 2 Season 2 Launch?</h2>'
        + f'<p>Per NCSoft\'s <a href="{STEAM_S2}" target="_blank" rel="noopener noreferrer">November 23 Season 2 Roadmap notice on Steam</a> and the <a href="{TICO_YT}" target="_blank" rel="noopener noreferrer">Tico Direct developer briefing</a>, <strong>AION 2 Global Season 2 begins Wednesday, December 16, 2026</strong> following scheduled maintenance. Season 1 concludes at the December 15 (PST) / December 16 (CET) maintenance window. NCSoft has not published an exact server-up clock hour yet, and notes that roadmap dates remain subject to live service conditions.</p>'
        + '<div class="ag-video"><iframe src="https://www.youtube.com/embed/aY4wguoKvX4" title="AION 2 Tico Direct - What\'s Changing and What\'s Next" loading="lazy" allowfullscreen></iframe></div>'
        + '</section>'

        + '<section class="ag-sec" id="dec-jan"><h2>2. What Is Coming in Global Season 2 (December 2026 – January 2027)</h2>'
        + '<div class="ag-cards">'
        + '<div class="ag-card"><h3>9th Class: Brawler (December)</h3><p>Wields exclusive <strong>Gauntlets</strong> for fast, chained melee combos. Builds Rage on hits and unleashes a high-burst Rampage state. Listed in the December Season 2 column (Dec 16 earliest window).</p></div>'
        + '<div class="ag-card"><h3>Abyss Middle Layer &amp; Outland (December)</h3><p><strong>Abyss Middle Layer</strong> introduces no-flight, higher-AP faction combat. <strong>Abyss Outland</strong> is a 100-player equalized-gear battle royale mode inside the Abyss.</p></div>'
        + '<div class="ag-card"><h3>New December Dungeons</h3><p>Two new Expeditions — <strong>Dying Dramata\'s Nest</strong> and <strong>Cradle of Nihility</strong> (both Normal &amp; Hard) — plus <strong>Submerged Life Temple</strong> Transcendence Stages 1–4 with new Arcana cards.</p></div>'
        + '<div class="ag-card"><h3>Housing &amp; January 2027 Wave</h3><p>Personal private-island <strong>Housing</strong> arrives in January 2027 alongside <strong>Chalice of Muspel Sanctuary</strong>, <strong>Hall of Illusion</strong>, <strong>Azure Breath Island</strong>, and <strong>Mirror of Scarlet Desire</strong> Transcendence.</p></div>'
        + '</div></section>'

        + '<section class="ag-sec" id="brawler"><h2>3. New Class Spotlight: Brawler Mechanics &amp; Should You Reroll?</h2>'
        + f'<p>Brawler (Korean: 권성) originally launched in Korea and Taiwan on July 1, 2026 and now joins Global in Season 2 (<a href="{TS_BRAWLER}" target="_blank" rel="noopener noreferrer">Timesaver.gg Brawler Breakdown</a>). Unlike cooldown-paced melee classes such as Gladiator or Templar, Brawler generates <strong>Rage</strong> through basic attacks and active chains, then triggers <strong>Rampage</strong> for self-paced burst windows.</p>'
        + '<ul><li><strong>No Class Change Ticket on Global:</strong> Neither Global nor KR/TW currently offers a class change ticket (NCSoft paused the KR ticket in October 2026 after a 52.4% player poll vote against it). Playing Brawler requires creating a new character.</li>'
        + '<li><strong>Don\'t delete your geared main:</strong> Keep your existing main to farm weekly Kinah, Conquest dungeons, and raid lockouts. Level Brawler as an alt to 45 via yellow Episode story quests first, test Rage/Rampage feel, and only then commit upgrade materials.</li>'
        + '<li><strong>Don\'t confuse Brawler Wings:</strong> The 800,000 AP "Brawler Wings" in the Abyss Shop are cosmetic wings — they do not unlock the Brawler class.</li></ul></section>'

        + '<section class="ag-sec" id="prep"><h2>4. How to Prepare &amp; Play Day 1 (Interactive Checklist)</h2>'
        + f'<p>Before the December 15/16 maintenance wipes Season 1 currencies and event timers (<a href="{TS_S2}" target="_blank" rel="noopener noreferrer">Season 2 prep guide</a> / <a href="{BB_S2}" target="_blank" rel="noopener noreferrer">BlazingBoost</a>), tick off these six high-priority tasks (progress saves locally in your browser):</p>'
        + f'<div class="ag-chk-list">{chk_html}</div>'
        + '<div class="ag-tools">'
        + '<a class="ag-tool-link" href="/aion-2/daily-tracker/"><strong>AION 2 Daily &amp; Weekly Tracker →</strong><span>Live 07:00 UTC daily &amp; Wednesday weekly reset timers + Nov 25 Daily Dungeon checklist.</span></a>'
        + '<a class="ag-tool-link" href="/aion-2/market-tax-calculator/"><strong>World Market 20% Tax Calculator →</strong><span>Calculate exact 20% World Market / Exchange fees, net Kinah payout &amp; flip profit margins.</span></a>'
        + '</div></section>'

        + '<section class="ag-sec" id="krtw"><h2>5. Are KR &amp; TW Servers Updating Too? (Global vs. KR/TW Roadmap)</h2>'
        + f'<p>Yes — Korea and Taiwan launched on November 19, 2025 (about 10.5 months ahead of Global\'s October 5, 2026 PC launch) and just kicked off their massive <strong>1st Anniversary &amp; Winter Season</strong> (<a href="{TS_KR}" target="_blank" rel="noopener noreferrer">KR/TW Roadmap</a> / <a href="{INVEN_ANN}" target="_blank" rel="noopener noreferrer">Inven Global</a>). Here is how both regions compare right now:</p>'
        + '<div class="ag-tbl-wrap"><table class="ag-tbl"><thead><tr><th>Date</th><th>Global (NA/EU/Steam)</th><th>Korea &amp; Taiwan (KR/TW)</th></tr></thead><tbody>'
        + '<tr><td><strong>Nov 11, 2026</strong></td><td>Expedition Hard modes (Fire Temple / Ferocious Horn Den)</td><td><strong>1st Anniversary Update live:</strong> Chapter 1 Part 2 "Boundary of Light and Veil", Level Cap 50 → 55, Housing, Urugugu Canyon rework, Nightmare Floor V &amp; solo dungeon options.</td></tr>'
        + '<tr><td><strong>Nov 25, 2026</strong></td><td>World Market &amp; Exchange (20% tax), new Daily Dungeon (~300k bound Kinah), 5 Stigma slots, 14-Day Attendance event.</td><td>Ongoing Anniversary &amp; Winter progression events.</td></tr>'
        + f'<tr><td><strong>Dec 2, 2026</strong></td><td><strong>Atreia’s Winter Welcome</strong> (after maintenance Dec 2, before maintenance Dec 15 PST / Dec 16 CET): Snowman merchant in Verteron and Altgard, higher Hidden Cube spawns, Large Hidden Cubes (5 keys), Expedition/Transcendence cube opens raised (Membership inactive x1→x2, active x2→x3), and Daeva Pass: Pledge of Dawn. <a href="{NC_DEC2}" target="_blank" rel="noopener noreferrer">NC Dec 2 notes</a>.</td><td><strong>Ludra Challenge Event</strong> launches.</td></tr>'
        + '<tr><td><strong>Dec 16, 2026</strong></td><td><strong>Season 2 Launch:</strong> Brawler (Dec window), Abyss Middle Layer &amp; Outland, Dying Dramata\'s Nest, Cradle of Nihility, Submerged Life Temple 1–4.</td><td>Pre-Christmas build-up.</td></tr>'
        + '<tr><td><strong>Dec 23, 2026</strong></td><td>Season 2 live progression.</td><td><strong>Winter Wave 2:</strong> Void Arkanis Expedition, Frostwind Valley Transcendence, Nightmare Floor VI &amp; Christmas Event.</td></tr>'
        + '<tr><td><strong>Jan 2027</strong></td><td>Housing (private islands), Chalice of Muspel Sanctuary, Hall of Illusion, Azure Breath Island, Mirror of Scarlet Desire.</td><td><strong>Jan 20, 2027:</strong> Ascension Fortress Sanctuary Raid + 3 Q1 IP collaborations.</td></tr>'
        + '</tbody></table></div></section>'

        + '<section class="ag-sec" id="ingame-ui"><h2>Season Missions UI Reference (Official KR Layout)</h2><figure style="margin:12px 0 0;background:#fff;border:1px solid var(--line,#e2e8f0);border-radius:12px;overflow:hidden;max-width:860px"><img src="/assets/aion-2/season-missions-kr-ui.webp" alt="Official AION 2 KR Season Missions UI layout showing Abyss, Arena, Transcendence, Nightmare, and Challenge tabs plus Season and Weekly progress rings" width="977" height="545" loading="lazy" style="display:block;width:100%;height:auto"><figcaption style="padding:11px 14px;font-size:13px;line-height:1.55;color:#475569"><strong style="display:block;color:#0f172a;margin-bottom:3px">Official KR Season Missions Interface (Categories ①–⑤)</strong>Reference layout from the Korean client showing ① Activity tabs (Abyss, Arena, Transcendence, Nightmare, Challenge) with Season vs. Weekly sub-tabs, ② mission cards, ③ completion rings, ④ weekly point track, and ⑤ Claim All.</figcaption></figure></section>'
        + '<section class="ag-sec ag-faq" id="faq"><h2>6. Frequently Asked Questions</h2>'
        + '<details open><summary>Does Global Season 2 raise the level cap to 55 like Korea?</summary><p>No. Global launched at level 45 and NCSoft\'s November 23 Season 2 roadmap does not include Korea\'s November 11 Level 55 update yet. KR/TW runs roughly 10.5 months ahead on a separate content schedule.</p></details>'
        + '<details><summary>Is Brawler guaranteed to unlock on December 16?</summary><p>NCSoft placed Brawler in the December column of the Season 2 roadmap (which begins December 16) and describes it as "coming soon." Treat December 16 as the earliest likely date until final patch notes confirm the exact unlock day.</p></details>'
        + '<details><summary>What expires when Season 1 ends?</summary><p>Season 1 seasonal coins, Season 1 Odyle Energy, and the Corroded Decontamination Facility weekly event caps expire at the December 15/16 maintenance.</p></details>'
        + '</section></main>'
    )

    jl = [
        breadcrumb_jsonld("en", [("Home", "/"), ("AION 2", "/aion-2/"), ("Season 2 Guide", canon)]),
        {
            "@context": "https://schema.org", "@type": "Article",
            "headline": title, "description": desc,
            "datePublished": "2026-11-29", "dateModified": "2026-12-06",
            "author": {"@type": "Organization", "name": "BuffForge"},
            "mainEntityOfPage": BASE + canon,
        },
        {
            "@context": "https://schema.org", "@type": "VideoObject",
            "name": "[AION 2] Tico Direct - What's Changing and What's Next",
            "description": "NC America Director of Operations Tico outlines November improvements and the December 16 Season 2 roadmap.",
            "uploadDate": "2026-11-23",
            "embedUrl": "https://www.youtube.com/embed/aY4wguoKvX4",
            "contentUrl": TICO_YT,
        },
    ]
    html_out = page("en", title, desc, canon, alt, body, jsonld=jl, games=("aion-2",), tail=SCRIPT)
    out = os.path.join(ROOT, "aion-2/season-2-guide/index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("wrote", os.path.relpath(out, ROOT))


def build_ru():
    canon = "/ru/aion-2/season-2-guide/"
    alt = {"en": "/aion-2/season-2-guide/", "ru": "/ru/aion-2/season-2-guide/"}
    title = "Гайд по 2 сезону AION 2 (16 декабря 2026): класс Brawler, дорожная карта, подготовка и обновления KR/TW — BuffForge"
    desc = "Полный гайд по 2 сезону AION 2 Global (старт 16 декабря 2026): новый класс Brawler с перчатками, Бездны Middle Layer и Outland, новые подземелья, дома в январе 2027 и зимняя дорожная карта KR/TW (55 уровень)."

    checks = [
        ("c1", "Потратьте все сезонные монеты 1 сезона до техработ 15/16 декабря."),
        ("c2", "Израсходуйте энергию Season 1 Odyle Energy (сгорает 16 декабря)."),
        ("c3", "Закройте недельные лимиты ивента Corroded Decontamination Facility до конца 1 сезона."),
        ("c4", "Оставьте 1 свободный слот персонажа на основном сервере под Brawler (билета смены класса нет)."),
        ("c5", "Придержите лишние ресурсы заточки до выхода полных патчноутов 16 декабря."),
        ("c6", "Учитывайте комиссию 20% при выставлении лотов на World Market и World Exchange."),
    ]
    chk_html = "".join(f'<label class="ag-chk"><input type="checkbox" data-s2c="{k}"><span>{txt}</span></label>' for k, txt in checks)

    body = (
        f'{STYLE}<main id="main" class="ag-wrap">'
        + crumbs_html("ru", [("AION 2", "/ru/aion-2/"), ("Гайд по 2 сезону (16 дек 2026)", None)])
        + '<section class="ag-hero">'
        + '<div class="ag-meta"><span class="ag-pill">ОФИЦИАЛЬНАЯ ДОРОЖНАЯ КАРТА · 16 ДЕК 2026</span><span class="ag-pill date">Проверено 6 дек 2026</span></div>'
        + '<h1>Гайд по 2 сезону AION 2: дата выхода, класс Brawler, как подготовиться и обновления KR/TW</h1>'
        + '<p class="lede">NCSoft официально подтвердила: <strong>2 сезон AION 2 Global стартует в среду, 16 декабря 2026 года</strong> после плановых техработ. Разбираем все новинки декабря и января, механики нового класса Brawler, чек-лист завершения 1 сезона и параллельное зимнее обновление серверов Кореи и Тайваня.</p>'
        + '<div class="ag-cd-box"><span>Ориентировочный отсчёт до старта 16 декабря 2026 (ср)</span><strong id="ag-s2-cd">--d --h --m --s</strong></div>'
        + f'<div class="ag-signals"><a class="ag-sig" href="{STEAM_S2}" target="_blank" rel="noopener noreferrer">Анонс Season 2 в Steam ↗</a>'
        + f'<a class="ag-sig" href="{TICO_YT}" target="_blank" rel="noopener noreferrer">Видео Tico Direct ↗</a>'
        + f'<a class="ag-sig" href="{TS_S2}" target="_blank" rel="noopener noreferrer">Разбор сроков 2 сезона ↗</a>'
        + f'<a class="ag-sig" href="{TS_KR}" target="_blank" rel="noopener noreferrer">Зимняя карта KR/TW ↗</a></div></section>'
        + '<nav class="ag-toc"><h2>Содержание гайда</h2><div class="ag-toc-grid">'
        + '<a href="#when">1. Дата выхода и официальное видео</a>'
        + '<a href="#dec-jan">2. Что нового во 2 сезоне (декабрь и январь)</a>'
        + '<a href="#brawler">3. Новый класс Brawler и стратегия реролла</a>'
        + '<a href="#prep">4. Как играть и чек-лист перед 16 декабря</a>'
        + '<a href="#krtw">5. Что нового на серверах Кореи и Тайваня</a>'
        + '<a href="#faq">6. Частые вопросы</a></div></nav>'

        + '<section class="ag-sec" id="when"><h2>1. Когда выходит 2 сезон AION 2 Global?</h2>'
        + f'<p>Согласно <a href="{STEAM_S2}" target="_blank" rel="noopener noreferrer">официальному анонсу в Steam от 23 ноября</a> и обращению <a href="{TICO_YT}" target="_blank" rel="noopener noreferrer">Tico Direct</a>, <strong>2 сезон AION 2 Global начнётся в среду, 16 декабря 2026 года</strong> сразу после планового обслуживания. Первый сезон завершится с началом техработ 15 декабря (PST) / 16 декабря (CET). Точный час открытия серверов NCSoft объявит ближе к патчу.</p>'
        + '<div class="ag-video"><iframe src="https://www.youtube.com/embed/aY4wguoKvX4" title="AION 2 Tico Direct" loading="lazy" allowfullscreen></iframe></div></section>'

        + '<section class="ag-sec" id="dec-jan"><h2>2. Главные новинки 2 сезона Global (декабрь 2026 — январь 2027)</h2>'
        + '<div class="ag-cards">'
        + '<div class="ag-card"><h3>9-й класс Brawler (декабрь)</h3><p>Боец ближнего боя с эксклюзивным оружием <strong>перчатки (Gauntlets)</strong>. Накапливает ярость (Rage) сериями ударов и входит в разрушительное состояние Rampage.</p></div>'
        + '<div class="ag-card"><h3>Бездны Middle Layer и Outland (декабрь)</h3><p><strong>Abyss Middle Layer</strong> — зона без полётов с повышенным фармом AP. <strong>Abyss Outland</strong> — королевская битва на 100 игроков с уравненной экипировкой.</p></div>'
        + '<div class="ag-card"><h3>Декабрьские подземелья</h3><p>Две новые экспедиции — <strong>Dying Dramata\'s Nest</strong> и <strong>Cradle of Nihility</strong> (Normal и Hard), плюс <strong>Submerged Life Temple</strong> (Transcendence 1–4) с новыми картами Arcana.</p></div>'
        + '<div class="ag-card"><h3>Дома (Housing) и волна января 2027</h3><p>В январе появятся личные острова <strong>Housing</strong>, <strong>Chalice of Muspel Sanctuary</strong>, экспедиции <strong>Hall of Illusion</strong> и <strong>Azure Breath Island</strong>, а также <strong>Mirror of Scarlet Desire</strong>.</p></div>'
        + '</div></section>'

        + '<section class="ag-sec" id="brawler"><h2>3. Класс Brawler: механики и стоит ли менять мейна</h2>'
        + f'<p>Brawler вышел на серверах Кореи и Тайваня 1 июля 2026 года и теперь добирается до Global (<a href="{TS_BRAWLER}" target="_blank" rel="noopener noreferrer">подробный разбор Timesaver.gg</a>). В отличие от Гладиатора и Стража, зависящих от кулдаунов, Brawler сам формирует окна бурста через набор <strong>Rage</strong> и переход в <strong>Rampage</strong>.</p>'
        + '<ul><li><strong>Билета смены класса нет:</strong> на Global нет функции смены класса, а в Корее NCSoft заморозила её в октябре 2026 после опроса игроков (52,4% против). Придётся создавать нового персонажа.</li>'
        + '<li><strong>Не удаляйте основного персонажа:</strong> оставьте мейна для фарма Кинары и рейдов, а Brawler сначала прокачайте как твинка до 45 уровня по жёлтым сюжетным квестам.</li>'
        + '<li><strong>Крылья Brawler Wings в магазине Бездны:</strong> это просто косметика за 800 000 AP — класс они не открывают.</li></ul></section>'

        + '<section class="ag-sec" id="prep"><h2>4. Чек-лист подготовки к 2 сезону (сохраняется в браузере)</h2>'
        + f'<p>Успейте закрыть эти 6 пунктов до техработ 15/16 декабря (<a href="{TS_S2}" target="_blank" rel="noopener noreferrer">гайд по срокам</a> / <a href="{BB_S2}" target="_blank" rel="noopener noreferrer">BlazingBoost</a>):</p>'
        + f'<div class="ag-chk-list">{chk_html}</div>'
        + '<div class="ag-tools">'
        + '<a class="ag-tool-link" href="/ru/aion-2/daily-tracker/"><strong>Трекер сбросов AION 2 →</strong><span>Живые таймеры сброса в 10:00 МСК и в среду + новый Daily Dungeon от 25 ноября.</span></a>'
        + '<a class="ag-tool-link" href="/ru/aion-2/market-tax-calculator/"><strong>Калькулятор налога 20% рынка →</strong><span>Точный расчёт комиссии World Market / Exchange, чистой выручки и цены безубыточности.</span></a>'
        + '</div></section>'

        + '<section class="ag-sec" id="krtw"><h2>5. Обновления Кореи и Тайваня (сравнение с Global)</h2>'
        + f'<p>Серверы Кореи и Тайваня открылись 19 ноября 2025 (примерно на 10,5 месяцев раньше Global) и уже запустили масштабный <strong>1-й юбилей и зимний сезон</strong> (<a href="{TS_KR}" target="_blank" rel="noopener noreferrer">дорожная карта KR/TW</a> / <a href="{INVEN_ANN}" target="_blank" rel="noopener noreferrer">Inven Global</a>):</p>'
        + '<div class="ag-tbl-wrap"><table class="ag-tbl"><thead><tr><th>Дата</th><th>Global (NA/EU/Steam)</th><th>Корея и Тайвань (KR/TW)</th></tr></thead><tbody>'
        + '<tr><td><strong>11 ноя 2026</strong></td><td>Hard-режимы Fire Temple и Ferocious Horn Den.</td><td><strong>Юбилейный патч уже вышел:</strong> Глава 1 Часть 2 «Boundary of Light and Veil», кап уровня 50 → 55, Housing, обновлённый Urugugu Canyon, Nightmare Floor V и соло-режимы.</td></tr>'
        + '<tr><td><strong>25 ноя 2026</strong></td><td>World Market / Exchange (налог 20%), новый Daily Dungeon (~300k привязанной Кинары), 5 слотов стигм, ивент на 14 дней.</td><td>Юбилейные события и ускорение прокачки.</td></tr>'
        + f'<tr><td><strong>2 дек 2026</strong></td><td><strong>Зимнее приветствие Атреи</strong> (после техработ 2 декабря, до техработ 15 декабря PST / 16 декабря CET): торговец Снеговик в Вертероне и Альтгарде, чаще скрытые кубы, большие скрытые кубы (5 ключей), больше открытий кубов экспедиций и превосходства (без подписки x1→x2, с подпиской x2→x3) и пропуск дэва «Клятва рассвета». <a href="{NC_DEC2}" target="_blank" rel="noopener noreferrer">Патчноуты NC от 2 декабря</a>.</td><td>Старт события <strong>Ludra Challenge</strong>.</td></tr>'
        + '<tr><td><strong>16 дек 2026</strong></td><td><strong>Старт 2 сезона:</strong> Brawler (окно декабря), Abyss Middle Layer и Outland, Dying Dramata\'s Nest, Cradle of Nihility, Submerged Life Temple 1–4.</td><td>Подготовка к рождественской волне.</td></tr>'
        + '<tr><td><strong>23 дек 2026</strong></td><td>Прогресс 2 сезона.</td><td><strong>Зимняя волна 2:</strong> экспедиция Void Arkanis, Frostwind Valley Transcendence, Nightmare Floor VI и рождественский ивент.</td></tr>'
        + '<tr><td><strong>Янв 2027</strong></td><td>Housing (личные острова), Chalice of Muspel Sanctuary, Hall of Illusion, Azure Breath Island, Mirror of Scarlet Desire.</td><td><strong>20 января 2027:</strong> новый рейд Ascension Fortress + 3 коллаборации в Q1 2027.</td></tr>'
        + '</tbody></table></div></section>'

        + '<section class="ag-sec" id="ingame-ui"><h2>Интерфейс сезонных миссий (официальная схема KR)</h2><figure style="margin:12px 0 0;background:#fff;border:1px solid var(--line,#e2e8f0);border-radius:12px;overflow:hidden;max-width:860px"><img src="/assets/aion-2/season-missions-kr-ui.webp" alt="Официальная схема интерфейса сезонных миссий AION 2 KR: вкладки Бездны, Арены, Превосходства, Кошмара и Испытаний" width="977" height="545" loading="lazy" style="display:block;width:100%;height:auto"><figcaption style="padding:11px 14px;font-size:13px;line-height:1.55;color:#475569"><strong style="display:block;color:#0f172a;margin-bottom:3px">Официальный интерфейс сезонных миссий KR (блоки ①–⑤)</strong>Схема корейского клиента: ① вкладки активностей (Бездна, Арена, Превосходство, Кошмар, Испытания) с переключением Сезон/Неделя, ② карточки задач, ③ кольца прогресса, ④ шкала недельных наград и ⑤ «Забрать всё».</figcaption></figure></section>'
        + '<section class="ag-sec ag-faq" id="faq"><h2>6. Частые вопросы</h2>'
        + '<details open><summary>Поднимут ли кап уровня до 55 на Global во 2 сезоне?</summary><p>Нет. Global стартовал с 45-м уровнем, и в дорожной карте 2 сезона от 23 ноября корейский апдейт 55 уровня пока не заявлен.</p></details>'
        + '<details><summary>Точно ли Brawler выйдет именно 16 декабря?</summary><p>NCSoft поставила Brawler в декабрьский блок 2 сезона (старт 16 декабря) с пометкой «скоро». Считайте 16 декабря самой ранней датой до выхода финальных патчноутов.</p></details>'
        + '<details><summary>Что сгорит в конце 1 сезона?</summary><p>Монеты 1 сезона, энергия Season 1 Odyle Energy и недельные лимиты ивента Corroded Decontamination Facility сгорят на техработах 15/16 декабря.</p></details>'
        + '</section></main>'
    )

    jl = [
        breadcrumb_jsonld("ru", [("Главная", "/ru/"), ("AION 2", "/ru/aion-2/"), ("Гайд по 2 сезону", canon)]),
        {
            "@context": "https://schema.org", "@type": "Article",
            "headline": title, "description": desc,
            "datePublished": "2026-11-29", "dateModified": "2026-12-06",
            "author": {"@type": "Organization", "name": "BuffForge"},
            "mainEntityOfPage": BASE + canon,
        },
    ]
    html_out = page("ru", title, desc, canon, alt, body, jsonld=jl, games=("aion-2",), tail=SCRIPT)
    out = os.path.join(ROOT, "ru/aion-2/season-2-guide/index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("wrote", os.path.relpath(out, ROOT))


def main():
    build_en()
    build_ru()
    print("aion s2 guide done")


if __name__ == "__main__":
    main()
