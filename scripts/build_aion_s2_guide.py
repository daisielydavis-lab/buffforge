#!/usr/bin/env python3
"""AION 2 Season 2 Complete Guide (starts Dec 16, 2026) + KR/TW Winter Roadmap (EN + RU).

Run: cd <repo root> && python3 scripts/build_aion_s2_guide.py

Season 2 launched Dec 16, 2026. Schedule and carry-over re-checked 20 Dec 2026
against NC's Season 2 Preview (11 Dec 2026) and the Dec 23 update preview, which
still opens Dying Dramata's Nest on Dec 23. The December 16 date was first
published in the 23 Nov Steam roadmap and the Tico Direct briefing.

Dec 2, 2026 Global row was checked 6 Dec 2026 against NC [Notice] Patch Notes | Dec. 2.
That cell is Atreia’s Winter Welcome (cube boost + Pledge of Dawn), not Ludra Hunt.
KR/TW rows still follow the Timesaver and Inven anniversary coverage; the Dec 11
preview does not replace them.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import (BASE, breadcrumb_jsonld, crumbs_html, page)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STEAM_S2 = "https://store.steampowered.com/news/app/3393110/view/675137971401262388?snr=1_49_4_1593_salesmartrecentevents&curator_clanid=41316928"
NC_S2 = "https://aion2.plaync.com/en-us/board/notice/view?articleId=6b1c01e04e6662e14249edd3"
NC_DEC2 = "https://aion2.plaync.com/en-us/board/update/view?articleId=6b0fd000aeebab965ff06ba5"
TICO_YT = "https://www.youtube.com/watch?v=aY4wguoKvX4"
TS_BRAWLER = "https://timesaver.gg/blog/aion-2-brawler"
TS_KR = "https://timesaver.gg/blog/aion-2-roadmap"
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
  var TARGET=Date.UTC(2026,11,16,7,0,0);
  function pad(n){return n<10?'0'+n:''+n;}
  function tick(){
    var d=Math.max(0,TARGET-Date.now());
    var el=document.getElementById('ag-s2-cd');
    if(el){
      if(d<=0){
        el.textContent=document.documentElement.lang==='ru'?'2 сезон уже запущен (16 дек 2026)':'Season 2 is LIVE (Launched Dec 16, 2026)';
      }else{
        el.textContent=Math.floor(d/86400000)+'d '+pad(Math.floor((d%86400000)/3600000))+'h '+pad(Math.floor((d%3600000)/60000))+'m '+pad(Math.floor((d%60000)/1000))+'s';
      }
    }
  }
  tick(); setInterval(tick,1000);
  var K='bf_aion_s2_prep_v2', saved={};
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
    desc = "AION 2 Season 2 is live (Dec 16, 34.9 GB patch): Brawler, 5th free slot, new dungeons, Dec 17 known issues, and Dec 23–30 roadmap."

    checks = [
        ("c1", "Season 1 Oath Coins and Daeva Pass Shop Coins reset at the December 16 launch. Season 2 coins stay usable until March 10, 2027."),
        ("c2", "Keep charged Odyle Energy and dungeon tickets. They carry over. Items that already have an expiry date still expire on schedule."),
        ("c3", "Enter gift code SEASON2CELEBRATION in-game. It works from December 11 until the March 10, 2027 maintenance. Every reward is bound."),
        ("c4", "Every account will get a fifth free slot, so you can start a Brawler without giving up a character. Purchased slots can raise the total to nine."),
        ("c5", "Season 2 is live. Spend spare upgrade materials on the character you are actually playing, including a new Brawler if that is your plan."),
        ("c6", "Price your World Market / Exchange listings with the 20% tax factored in."),
    ]
    chk_html = "".join(f'<label class="ag-chk"><input type="checkbox" data-s2c="{k}"><span>{txt}</span></label>' for k, txt in checks)

    body = (
        f'{STYLE}<main id="main" class="ag-wrap">'
        + crumbs_html("en", [("AION 2", "/aion-2/"), ("Season 2 Guide (Dec 16, 2026)", None)])
        + '<section class="ag-hero">'
        + '<div class="ag-meta"><span class="ag-pill">SEASON 2 LIVE · LAUNCHED DEC 16</span><span class="ag-pill date">Updated Dec 20, 2026 · Patch 34.9 GB + Known Issues</span></div>'
        + '<h1>AION 2 Season 2 Complete Guide: Release Date, Brawler, How to Prepare &amp; KR/TW Winter Update</h1>'
        + f'<p class="lede"><strong>AION 2 Global Season 2 is live</strong> (launched Dec 16 with a 34.9 GB patch; brief Dec 17 emergency maintenance completed with mail compensation) (<a href="{NC_S2}" target="_blank" rel="noopener noreferrer">NCSoft Season 2 Preview</a>). NCSoft has not published an exact start hour. This page follows that preview: what carries over, the December-to-February dates, Brawler, and the KR/TW winter track. NCSoft says the preview can still change.</p>'
        + '<div class="ag-cd-box"><span>Season 2 is live. Next dated Global milestone: Dying Dramata&rsquo;s Nest on Dec 23, confirmed again in the Dec 23 update preview.</span><strong id="ag-s2-cd">LIVE</strong></div>'
        + f'<div class="ag-signals"><a class="ag-sig" href="{NC_S2}" target="_blank" rel="noopener noreferrer">Dec 11 Season 2 Preview ↗</a>'
        + f'<a class="ag-sig" href="{STEAM_S2}" target="_blank" rel="noopener noreferrer">Official Steam Roadmap ↗</a>'
        + f'<a class="ag-sig" href="{TICO_YT}" target="_blank" rel="noopener noreferrer">Tico Direct Dev Stream ↗</a>'
        + f'<a class="ag-sig" href="{TS_KR}" target="_blank" rel="noopener noreferrer">KR/TW Winter Roadmap ↗</a></div></section>'
        + '<nav class="ag-toc"><h2>In this guide</h2><div class="ag-toc-grid">'
        + '<a href="#when">1. Release Date &amp; Official Preview</a>'
        + '<a href="#dec-jan">2. Global Season 2 Roadmap (Dec–Feb)</a>'
        + '<a href="#brawler">3. New Class: Brawler &amp; Character Slot</a>'
        + '<a href="#prep">4. What Carries Over &amp; Prep Checklist</a>'
        + '<a href="#krtw">5. KR &amp; TW Winter Update Comparison</a>'
        + '<a href="#faq">6. Season 2 FAQ</a></div></nav>'

        + '<section class="ag-sec" id="when"><h2>1. When Does AION 2 Season 2 Launch?</h2>'
        + f'<p>The December 16 date was set in the <a href="{STEAM_S2}" target="_blank" rel="noopener noreferrer">November 23 Steam roadmap</a> and the <a href="{TICO_YT}" target="_blank" rel="noopener noreferrer">Tico Direct briefing</a>, then spelled out in the <a href="{NC_S2}" target="_blank" rel="noopener noreferrer">December 11 preview</a>. <strong>AION 2 Global Season 2 launched Wednesday, December 16, 2026</strong>. NCSoft did not publish an exact start hour. The December 23 update preview still lists Dying Dramata&rsquo;s Nest for December 23.</p>'
        + '<div style="background:#FFF1F2;border:1px solid rgba(225,29,72,.22);border-left:4px solid #E11D48;border-radius:12px;padding:14px 16px;margin:14px 0;font-size:14.5px;line-height:1.6;color:#1E293B"><strong>Dec 23 Update (Live):</strong> <strong>Nest of the Dead Dramatha</strong> is now open (Normal 5-min / Hard 4-min enrage, 3 Hard respawns), <strong>6 Stigma slots</strong> are unlocked (up from 5), a new <strong>Combat Info Tracker HUD</strong> tracks skill cooldowns &amp; debuffs, new Epic gear sets (<em>Ancient Nature Spirit</em>, <em>Noble/Horn Dragon King</em>) + inheritance crafting arrived, PvP burst damage was reduced, and opposing-faction friends are enabled.<br><strong>Earlier Dec 16–17 Launch Notes (34.9 GB Patch):</strong> Season 2 went live Dec 16 with <strong>5 equipment/skill presets</strong> (up from 3), the <strong>Snowfield of the Sleeping Storm</strong> CTF battlefield, dynamic exchange price limits, negative-Kinah leaderboard exclusion, Holiday Advent Calendar, and Twitch Drops. Following brief Dec 17 emergency maintenance (check in-game mail for compensation), NCSoft tracks three main issues: (1) <em>Outer Reshanta Commands</em> do not count toward the weekly Abyss command mission; (2) <em>Fire Temple (Conquest) Normal</em> temporarily requires both <strong>80,000 CP and 2,100 Item Level</strong>; (3) players holding <strong>500+ Arcana</strong> cannot transmute until spending some first.</div><div class="ag-video"><iframe src="https://www.youtube.com/embed/aY4wguoKvX4" title="AION 2 Tico Direct - What\'s Changing and What\'s Next" loading="lazy" allowfullscreen></iframe></div>'
        + '</section>'

        + '<section class="ag-sec" id="dec-jan"><h2>2. What Is Coming in Global Season 2 (December 2026 – February 2027)</h2>'
        + '<div class="ag-cards">'
        + '<div class="ag-card"><h3>Brawler (December 16)</h3><p>A pure melee damage dealer with <strong>Gauntlets</strong>. The preview shows Sever Bloodstream, Surging Cleave, Time Bomb, and Unstoppable. Every account will get a fifth free character slot, so you can start a Brawler without giving up a character. Purchased slots can raise the total to nine.</p></div>'
        + '<div class="ag-card"><h3>December 16 dungeons and the Corridor</h3><p><strong>Cradle of Nihility</strong> opens Normal (180K) and Hard (220K) on day one. Hard adds a revive limit and a 240-second enrage. <strong>Submerged Life Temple</strong> opens Stages 1 and 2 (180K / 210K). Stage 3 (240K) follows later. The preview stops at Stage 3. <strong>Abyss Corridor</strong> changes the same day: artifact portals are removed, each faction enters from its own base, and rewards come from chests inside the Corridor.</p></div>'
        + '<div class="ag-card"><h3>December 23 and December 30</h3><p><strong>Dying Dramata&rsquo;s Nest</strong> opens December 23 (Normal 180K / Hard 220K). <strong>Middle Abyss</strong> and <strong>Abyss Outland</strong> open December 30. Middle Abyss is ground combat with no flying (around 200K*). Outland is a 100-player battle royale for characters level 45 and up.</p></div>'
        + '<div class="ag-card"><h3>January 13 through February 3</h3><p><strong>January 13:</strong> Hall of Illusion (200K* / 220K*), the Brooch slot, and Housing (1 million Bound Kina, no stats, no Combat Power). <strong>January 20:</strong> Azure Breath Island (200K* / 220K*), which also drops Brooches. <strong>January 27:</strong> Chalice of Muspel, a 10-player Sanctuary raid. Easy 280K* is the dated path entry; Normal 320K* and Hard 360K* are listed, and NCSoft will say when each mode opens. <strong>February 3:</strong> Mirror of Scarlet Desire Stages 1–2 (240K* / 270K*); Stage 3 (300K*) later.</p></div>'
        + '</div>'
        + '<p>* Planned entry Combat Power in the December 11 preview. Subject to change.</p>'
        + f'<p>Also on December 16: <strong>Scales</strong>, a sixth Arcana slot. A four-piece set and a two-piece set can run together. New set effects are Frenzy, Purity, Punishment, Protection, and Indomitable. <strong>Growth Support</strong> starts the same day: three supports per account, once each, for a new character, your main, or split across both. Expeditions, Transcendence, the Sanctuary, and the Ascension Trial will check <strong>Combat Power</strong> instead of item level. The first dungeons open at 180K. Unclaimed Daeva Pass rewards arrive by mail in Season 2. Source: <a href="{NC_S2}" target="_blank" rel="noopener noreferrer">Season 2 Preview</a>.</p>'
        + '</section>'

        + '<section class="ag-sec" id="brawler"><h2>3. New Class Spotlight: Brawler and the Fifth Slot</h2>'
        + f'<p>The December 11 preview calls Brawler a pure melee fighter with Gauntlets: stay in range and on your feet, and it hits hard. On the Korean and Taiwanese servers, where the class launched July 1, 2026, it builds <strong>Rage</strong> from attacks and spends it in <strong>Rampage</strong> (<a href="{TS_BRAWLER}" target="_blank" rel="noopener noreferrer">Timesaver.gg Brawler breakdown</a>). Full combat changes arrive with the Season 2 patch notes.</p>'
        + '<ul><li><strong>Fifth free character slot:</strong> Every account will get one, so you can start a Brawler without giving up a character. With purchased slots, the limit is nine.</li>'
        + '<li><strong>No class change ticket on Global:</strong> Global still has no class change ticket, and NCSoft paused the Korean ticket in October 2026 after a 52.4% player poll voted against it. Brawler means a new character, on the new slot.</li>'
        + '<li><strong>Keep your geared main:</strong> Use it for weekly Kinah, Conquest, and raid lockouts. Level Brawler to 45 on the yellow Episode quests before you spend upgrade materials.</li>'
        + '<li><strong>Brawler Wings are cosmetic:</strong> The 800,000 AP wings in the Abyss Shop do not unlock the class.</li></ul></section>'

        + '<section class="ag-sec" id="prep"><h2>4. What Carries Over, and How to Prepare</h2>'
        + f'<p>Characters, gear, Arcana, wings, skins, dungeon tickets, and charged Odyle Energy carried over. Keep charged Odyle Energy. Season 1 Oath Coins and Daeva Pass Shop Coins reset at the December 16 launch. Season 2 coins stay usable until March 10, 2027. Items that already have an expiry date still expire on schedule. Unclaimed Daeva Pass rewards arrive by mail in Season 2. You can transfer Unique gear into Heroic gear, which enhances up to +20, and turn wings, artwork, and Daevanion from Season 2 dungeons into Season 1 pieces you missed. Checklist progress saves in this browser. Source: <a href="{NC_S2}" target="_blank" rel="noopener noreferrer">December 11 preview</a>.</p>'
        + f'<div class="ag-chk-list">{chk_html}</div>'
        + "<h3>Gift code SEASON2CELEBRATION <button type=\"button\" onclick=\"navigator.clipboard&amp;&amp;navigator.clipboard.writeText('SEASON2CELEBRATION');this.textContent='Copied!'\" style=\"margin-left:8px;padding:3px 10px;border-radius:999px;border:1px solid #FDA4AF;background:#FFF1F2;color:#BE123C;font-size:12px;font-weight:700;cursor:pointer;vertical-align:middle\">Copy code</button></h3>"
        + '<p>Enter it in-game from December 11 until the March 10, 2027 maintenance. All of these rewards are bound:</p>'
        + '<ul><li>Abyssal Forge Reward Voucher ×1</li><li>Resurrection Spiritstone ×25</li><li>Sync Stone (Unique) ×5</li><li>Wrath Materials Selection Chest ×1</li><li>Rare Theostone Selection Chest ×1</li><li>Key: Hidden Cube ×5</li><li>Growth Pet Chest ×20</li><li>Ascension Binding Chest ×20</li><li>Skin Chest (10 times) ×10</li></ul>'
        + '<div class="ag-tools">'
        + '<a class="ag-tool-link" href="/aion-2/daily-tracker/"><strong>AION 2 Daily &amp; Weekly Tracker →</strong><span>Updated for Season 2 (Dec 16): live 07:00 UTC daily &amp; Wednesday weekly reset timers + S2 milestones.</span></a>'
        + '<a class="ag-tool-link" href="/aion-2/market-tax-calculator/"><strong>World Market 20% Tax Calculator →</strong><span>Calculate exact 20% World Market / Exchange fees, net Kinah payout &amp; flip profit margins.</span></a>'
        + '</div></section>'

        + '<section class="ag-sec" id="krtw"><h2>5. Are KR &amp; TW Servers Updating Too? (Global vs. KR/TW Roadmap)</h2>'
        + f'<p>Yes — Korea and Taiwan launched on November 19, 2025 (about 10.5 months ahead of Global\'s October 5, 2026 PC launch) and just kicked off their massive <strong>1st Anniversary &amp; Winter Season</strong> (<a href="{TS_KR}" target="_blank" rel="noopener noreferrer">KR/TW Roadmap</a> / <a href="{INVEN_ANN}" target="_blank" rel="noopener noreferrer">Inven Global</a>). Here is how both regions compare right now:</p>'
        + '<div class="ag-tbl-wrap"><table class="ag-tbl"><thead><tr><th>Date</th><th>Global (NA/EU/Steam)</th><th>Korea &amp; Taiwan (KR/TW)</th></tr></thead><tbody>'
        + '<tr><td><strong>Nov 11, 2026</strong></td><td>Expedition Hard modes (Fire Temple / Ferocious Horn Den)</td><td><strong>1st Anniversary Update live:</strong> Chapter 1 Part 2 "Boundary of Light and Veil", Level Cap 50 → 55, Housing, Urugugu Canyon rework, Nightmare Floor V &amp; solo dungeon options.</td></tr>'
        + '<tr><td><strong>Nov 25, 2026</strong></td><td>World Market &amp; Exchange (20% tax), new Daily Dungeon (~300k bound Kinah), 5 Stigma slots, 14-Day Attendance event.</td><td>Ongoing Anniversary &amp; Winter progression events.</td></tr>'
        + f'<tr><td><strong>Dec 2, 2026</strong></td><td><strong>Atreia’s Winter Welcome</strong> (after maintenance Dec 2, before maintenance Dec 15 PST / Dec 16 CET): Snowman merchant in Verteron and Altgard, higher Hidden Cube spawns, Large Hidden Cubes (5 keys), Expedition/Transcendence cube opens raised (Membership inactive x1→x2, active x2→x3), and Daeva Pass: Pledge of Dawn. <a href="{NC_DEC2}" target="_blank" rel="noopener noreferrer">NC Dec 2 notes</a>.</td><td><strong>Ludra Challenge Event</strong> launches.</td></tr>'
        + '<tr><td><strong>Dec 16, 2026</strong></td><td><strong>Season 2 starts:</strong> Brawler, Cradle of Nihility (Normal 180K / Hard 220K), Submerged Life Temple Stages 1–2 (Stage 3 later; the preview stops at Stage 3), Scales, Growth Support, Abyss Corridor changes. Entry checks Combat Power.</td><td>Pre-Christmas build-up.</td></tr>'
        + '<tr><td><strong>Dec 23, 2026</strong></td><td><strong>Dying Dramata&rsquo;s Nest</strong> (Normal 180K / Hard 220K).</td><td><strong>Winter Wave 2:</strong> Void Arkanis Expedition, Frostwind Valley Transcendence, Nightmare Floor VI &amp; Christmas Event.</td></tr>'
        + '<tr><td><strong>Dec 30, 2026</strong></td><td><strong>Middle Abyss</strong> (around 200K*) and <strong>Abyss Outland</strong> (100-player battle royale, level 45+). Open times for Outland come closer to December 30.</td><td>Outside this Global preview.</td></tr>'
        + '<tr><td><strong>Jan 13, 2027</strong></td><td><strong>Hall of Illusion</strong> (200K* / 220K*), Brooch, Housing.</td><td>Outside this Global preview.</td></tr>'
        + '<tr><td><strong>Jan 20, 2027</strong></td><td><strong>Azure Breath Island</strong> (200K* / 220K*). Brooches also drop here.</td><td><strong>Ascension Fortress</strong> Sanctuary Raid + 3 Q1 IP collaborations.</td></tr>'
        + '<tr><td><strong>Jan 27, 2027</strong></td><td><strong>Chalice of Muspel</strong>, a 10-player Sanctuary raid. Easy 280K* is the dated path entry. Normal 320K* and Hard 360K* are listed; mode open times come closer to release.</td><td>Outside this Global preview.</td></tr>'
        + '<tr><td><strong>Feb 3, 2027</strong></td><td><strong>Mirror of Scarlet Desire</strong> Stages 1–2 (240K* / 270K*). Stage 3 (300K*) later.</td><td>Outside this Global preview.</td></tr>'
        + '</tbody></table></div>'
        + f'<p>* Planned entry Combat Power in the <a href="{NC_S2}" target="_blank" rel="noopener noreferrer">December 11 preview</a>. Subject to change. KR/TW notes on the new Global dates are outside that preview; the earlier KR/TW rows still follow the anniversary coverage linked above.</p></section>'

        + '<section class="ag-sec" id="ingame-ui"><h2>Season Missions UI Reference (Official KR Layout)</h2><figure style="margin:12px 0 0;background:#fff;border:1px solid var(--line,#e2e8f0);border-radius:12px;overflow:hidden;max-width:860px"><img src="/assets/aion-2/season-missions-kr-ui.webp" alt="Official AION 2 KR Season Missions UI layout showing Abyss, Arena, Transcendence, Nightmare, and Challenge tabs plus Season and Weekly progress rings" width="977" height="545" loading="lazy" style="display:block;width:100%;height:auto"><figcaption style="padding:11px 14px;font-size:13px;line-height:1.55;color:#475569"><strong style="display:block;color:#0f172a;margin-bottom:3px">Official KR Season Missions Interface (Categories ①–⑤)</strong>Reference layout from the Korean client showing ① Activity tabs (Abyss, Arena, Transcendence, Nightmare, Challenge) with Season vs. Weekly sub-tabs, ② mission cards, ③ completion rings, ④ weekly point track, and ⑤ Claim All.</figcaption></figure></section>'
        + '<section class="ag-sec ag-faq" id="faq"><h2>6. Frequently Asked Questions</h2>'
        + '<details open><summary>Does Global Season 2 raise the level cap to 55 like Korea?</summary><p>Global stays at level 45 in the December 11 preview. Korea&rsquo;s November 11 level 55 update remains on the KR/TW schedule, about 10.5 months ahead.</p></details>'
        + '<details><summary>Does Brawler arrive on December 16?</summary><p>The December 11 preview presents Brawler with the December 16 season start, and a fifth free character slot so you can make one without giving up a character. NCSoft has not published an exact unlock hour, and the preview can still change. Season 2 launched December 16, 2026 (34.9 GB client patch) and Brawler is live.</p></details>'
        + '<details><summary>What carried over when Season 1 ended?</summary><p>Charged Odyle Energy and dungeon tickets carried over, along with characters, gear, Arcana, wings, and skins. Season 1 Oath Coins and Daeva Pass Shop Coins reset at the December 16 launch. Season 2 coins stay usable until March 10, 2027. Items that already have an expiry date still expire on schedule. Unclaimed Daeva Pass rewards arrive by mail in Season 2.</p></details>'
        + '<details><summary>When do Middle Abyss and Abyss Outland open?</summary><p>December 30. On December 16, Abyss Corridor changes: the artifact portals are removed, each faction enters from its own base, and rewards come from chests inside the Corridor. Middle Abyss is a ground layer with no flying (planned entry around 200K). Abyss Outland is a 100-player battle royale. Everyone starts equalized at level 1 with the same stats, it opens to characters level 45 and up, and the schedule comes closer to December 30. Abyss Points for Stigma stay the same, and you can still earn them in PvE. The new Middle Abyss boss is Enraged Guardian Lord Nahma.</p></details>'
        + '</section></main>'
    )

    jl = [
        breadcrumb_jsonld("en", [("Home", "/"), ("AION 2", "/aion-2/"), ("Season 2 Guide", canon)]),
        {
            "@context": "https://schema.org", "@type": "Article",
            "headline": title, "description": desc,
            "datePublished": "2026-11-29", "dateModified": "2026-12-20",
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
    title = "Гайд по 2 сезону AION 2: Brawler и дорожная карта | BuffForge"
    desc = "2 сезон AION 2 запущен 16 декабря (патч 34,9 ГБ): Brawler, 5-й слот, подземелья, известные баги на 17 декабря и план на 23–30 дек."

    checks = [
        ("c1", "Oath Coins и Daeva Pass Shop Coins 1 сезона сбросились на старте 16 декабря. Монеты 2 сезона действуют до 10 марта 2027."),
        ("c2", "Заряженная Odyle Energy и билеты в подземелья переносятся. Предметы с датой окончания сгорают по расписанию."),
        ("c3", "Введите код SEASON2CELEBRATION в игре. Он действует с 11 декабря до техработ 10 марта 2027. Все награды привязаны."),
        ("c4", "Каждый аккаунт получит пятый бесплатный слот: Brawler можно начать, не расставаясь с персонажем. С купленными слотами лимит — девять."),
        ("c5", "2 сезон уже запущен. Тратьте лишние материалы заточки на персонажа, которым реально играете, включая нового Brawler, если это ваш план."),
        ("c6", "Учитывайте комиссию 20% при выставлении лотов на World Market и World Exchange."),
    ]
    chk_html = "".join(f'<label class="ag-chk"><input type="checkbox" data-s2c="{k}"><span>{txt}</span></label>' for k, txt in checks)

    body = (
        f'{STYLE}<main id="main" class="ag-wrap">'
        + crumbs_html("ru", [("AION 2", "/ru/aion-2/"), ("Гайд по 2 сезону (16 дек 2026)", None)])
        + '<section class="ag-hero">'
        + '<div class="ag-meta"><span class="ag-pill">2 СЕЗОН ЗАПУЩЕН · 16 ДЕК 2026</span><span class="ag-pill date">Обновлено 20 дек 2026 · Патч 34,9 ГБ + известные баги</span></div>'
        + '<h1>Гайд по 2 сезону AION 2: дата выхода, класс Brawler, как подготовиться и обновления KR/TW</h1>'
        + f'<p class="lede"><strong>2 сезон AION 2 Global уже запущен</strong> (релиз 16 декабря, патч 34,9 ГБ; экстренные техработы 17 декабря завершены, компенсация на почте) (<a href="{NC_S2}" target="_blank" rel="noopener noreferrer">официальное превью NCSoft</a>). Точный час старта не опубликован. Ниже — что переносится, даты с декабря по февраль, класс Brawler и зимний трек KR/TW. NCSoft может изменить это превью.</p>'
        + '<div class="ag-cd-box"><span>2 сезон уже запущен. Следующая датированная веха Global: Dying Dramata&rsquo;s Nest 23 декабря — это снова подтверждено в превью обновления 23 декабря.</span><strong id="ag-s2-cd">УЖЕ В ИГРЕ</strong></div>'
        + f'<div class="ag-signals"><a class="ag-sig" href="{NC_S2}" target="_blank" rel="noopener noreferrer">Превью 2 сезона от 11 дек ↗</a>'
        + f'<a class="ag-sig" href="{STEAM_S2}" target="_blank" rel="noopener noreferrer">Анонс Season 2 в Steam ↗</a>'
        + f'<a class="ag-sig" href="{TICO_YT}" target="_blank" rel="noopener noreferrer">Видео Tico Direct ↗</a>'
        + f'<a class="ag-sig" href="{TS_KR}" target="_blank" rel="noopener noreferrer">Зимняя карта KR/TW ↗</a></div></section>'
        + '<nav class="ag-toc"><h2>Содержание гайда</h2><div class="ag-toc-grid">'
        + '<a href="#when">1. Дата выхода и официальное превью</a>'
        + '<a href="#dec-jan">2. Что нового во 2 сезоне (декабрь — февраль)</a>'
        + '<a href="#brawler">3. Класс Brawler и слот персонажа</a>'
        + '<a href="#prep">4. Что переносится и чек-лист</a>'
        + '<a href="#krtw">5. Что нового на серверах Кореи и Тайваня</a>'
        + '<a href="#faq">6. Частые вопросы</a></div></nav>'

        + '<section class="ag-sec" id="when"><h2>1. Когда выходит 2 сезон AION 2 Global?</h2>'
        + f'<p>Дата 16 декабря была названа в <a href="{STEAM_S2}" target="_blank" rel="noopener noreferrer">анонсе Steam от 23 ноября</a> и на <a href="{TICO_YT}" target="_blank" rel="noopener noreferrer">Tico Direct</a>, а состав обновления расписан в <a href="{NC_S2}" target="_blank" rel="noopener noreferrer">превью от 11 декабря</a>. <strong>2 сезон AION 2 Global запущен 16 декабря 2026</strong>. Точный час старта NCSoft не публиковала. Превью обновления 23 декабря по-прежнему ставит Dying Dramata&rsquo;s Nest на 23 декабря.</p>'
        + '<div style="background:#FFF1F2;border:1px solid rgba(225,29,72,.22);border-left:4px solid #E11D48;border-radius:12px;padding:14px 16px;margin:14px 0;font-size:14.5px;line-height:1.6;color:#1E293B"><strong>Обновление от 23 декабря (уже в игре):</strong> открыта экспедиция <strong>Nest of the Dead Dramatha</strong> (Normal 5 мин / Hard 4 мин до энрейджа, 3 возрождения), открыт <strong>6-й слот стигмы</strong> (вместо 5), добавлен <strong>HUD-трекер перезарядок и дебаффов</strong>, новые эпические сеты (<em>Ancient Nature Spirit</em>, <em>Noble/Horn Dragon King</em>), снижен взрывной урон в PvP и разрешено добавлять вражескую фракцию в друзья.<br><strong>Итоги старта 16–17 декабря (патч 34,9 ГБ):</strong> 2 сезон открылся 16 декабря: добавили <strong>5 пресетов экипировки/умений</strong> (вместо 3), поле боя <strong>Snowfield of the Sleeping Storm</strong>, динамические лимиты цен на бирже, исключение аккаунтов с отрицательной киной из рейтингов, адвент-календарь и Twitch Drops. После утренних экстренных техработ 17 декабря на почту выслана компенсация. Актуальные баги NCSoft: (1) <em>Outer Reshanta Commands</em> не засчитываются в недельный квест Abyss; (2) <em>Fire Temple (Conquest) Normal</em> временно требует сразу <strong>80 000 CP и 2 100 уровня предметов</strong>; (3) при наличии <strong>более 500 Arcana</strong> трансмутация не срабатывает, пока часть не потратить.</div><div class="ag-video"><iframe src="https://www.youtube.com/embed/aY4wguoKvX4" title="AION 2 Tico Direct" loading="lazy" allowfullscreen></iframe></div></section>'

        + '<section class="ag-sec" id="dec-jan"><h2>2. Главные новинки 2 сезона Global (декабрь 2026 — февраль 2027)</h2>'
        + '<div class="ag-cards">'
        + '<div class="ag-card"><h3>Brawler (16 декабря)</h3><p>Чистый боец ближнего боя с <strong>перчатками (Gauntlets)</strong>. В превью показаны Sever Bloodstream, Surging Cleave, Time Bomb и Unstoppable. Каждый аккаунт получит пятый бесплатный слот, так что Brawler можно начать, не расставаясь с персонажем. С купленными слотами лимит — девять.</p></div>'
        + '<div class="ag-card"><h3>Подземелья 16 декабря и Corridor</h3><p><strong>Cradle of Nihility</strong> открывается в Normal (180K) и Hard (220K) в первый день. На Hard — лимит воскрешений и энрейдж 240 секунд. <strong>Submerged Life Temple</strong> открывает стадии 1 и 2 (180K / 210K). Стадия 3 (240K) — позже. В превью указаны три стадии. В тот же день меняется <strong>Abyss Corridor</strong>: порталы у артефактов убирают, каждая фракция входит со своей базы, награды — из сундуков внутри Corridor.</p></div>'
        + '<div class="ag-card"><h3>23 и 30 декабря</h3><p><strong>Dying Dramata&rsquo;s Nest</strong> открывается 23 декабря (Normal 180K / Hard 220K). <strong>Middle Abyss</strong> и <strong>Abyss Outland</strong> открываются 30 декабря. Middle Abyss — бой на земле без полёта (около 200K*). Outland — королевская битва на 100 игроков для персонажей от 45 уровня.</p></div>'
        + '<div class="ag-card"><h3>С 13 января по 3 февраля</h3><p><strong>13 января:</strong> Hall of Illusion (200K* / 220K*), слот Brooch и Housing (имение за 1 миллион привязанной Кинары, без характеристик и без Combat Power). <strong>20 января:</strong> Azure Breath Island (200K* / 220K*), оттуда тоже падает Brooch. <strong>27 января:</strong> Chalice of Muspel, рейд Sanctuary на 10 игроков. На датированном пути — Easy 280K*; Normal 320K* и Hard 360K* указаны, а когда откроется каждый режим, NCSoft сообщит ближе к релизу. <strong>3 февраля:</strong> Mirror of Scarlet Desire, стадии 1–2 (240K* / 270K*); стадия 3 (300K*) позже.</p></div>'
        + '</div>'
        + '<p>* Запланированная боевая мощь (Combat Power) из превью 11 декабря. Может измениться.</p>'
        + f'<p>Тоже 16 декабря: шестой слот аркан <strong>Scales</strong>. Можно одновременно носить сет из четырёх и сет из двух. Новые эффекты сетов: Frenzy, Purity, Punishment, Protection и Indomitable. В тот же день стартует <strong>Growth Support</strong>: три поддержки на аккаунт, каждая один раз, на нового персонажа, на мейна или с разделением. Экспедиции, Transcendence, Sanctuary и Ascension Trial будут проверять <strong>Combat Power</strong>, а не уровень предметов. Первые подземелья открываются на 180K. Незабранные награды пропуска дэва придут почтой во 2 сезоне. Источник: <a href="{NC_S2}" target="_blank" rel="noopener noreferrer">превью 2 сезона</a>.</p>'
        + '</section>'

        + '<section class="ag-sec" id="brawler"><h2>3. Класс Brawler и пятый слот</h2>'
        + f'<p>В превью от 11 декабря Brawler — чистый боец ближнего боя на перчатках: пока вы в радиусе и на ногах, удары сильные. На серверах Кореи и Тайваня, где класс вышел 1 июля 2026, он копит <strong>Rage</strong> ударами и тратит её в <strong>Rampage</strong> (<a href="{TS_BRAWLER}" target="_blank" rel="noopener noreferrer">разбор Timesaver.gg</a>). Полные боевые изменения выйдут в патчноутах 2 сезона.</p>'
        + '<ul><li><strong>Пятый бесплатный слот:</strong> его получит каждый аккаунт, так что Brawler можно начать, не расставаясь с персонажем. С купленными слотами лимит — девять.</li>'
        + '<li><strong>Билета смены класса на Global нет:</strong> смены класса по-прежнему нет, а корейский билет NCSoft заморозила в октябре 2026 после опроса (52,4% против). Brawler — это новый персонаж на новом слоте.</li>'
        + '<li><strong>Оставьте одетого мейна:</strong> он нужен для еженедельной Кинары, Conquest и рейдов. Brawler сначала доведите до 45 уровня жёлтыми сюжетными квестами, и только потом тратьте материалы заточки.</li>'
        + '<li><strong>Крылья Brawler Wings — косметика:</strong> крылья за 800 000 AP в магазине Бездны класс не открывают.</li></ul></section>'

        + '<section class="ag-sec" id="prep"><h2>4. Что переносится и как подготовиться</h2>'
        + f'<p>Персонажи, экипировка, Arcana, крылья, облики, билеты в подземелья и заряженная Odyle Energy перенеслись. Заряженную Odyle Energy сохраняйте. Oath Coins и Daeva Pass Shop Coins 1 сезона сбросились на старте 16 декабря. Монеты 2 сезона действуют до 10 марта 2027. Предметы, у которых уже есть дата окончания, сгорают по расписанию. Незабранные награды пропуска дэва приходят почтой во 2 сезоне. Уникальную экипировку можно перенести в героическую, которая точится до +20, а крылья, иллюстрации и Daevanion из подземелий 2 сезона — обменять на пропущенные предметы 1 сезона. Отметки чек-листа хранятся в этом браузере. Источник: <a href="{NC_S2}" target="_blank" rel="noopener noreferrer">превью от 11 декабря</a>.</p>'
        + f'<div class="ag-chk-list">{chk_html}</div>'
        + "<h3>Подарочный код SEASON2CELEBRATION <button type=\"button\" onclick=\"navigator.clipboard&amp;&amp;navigator.clipboard.writeText('SEASON2CELEBRATION');this.textContent='Скопировано!'\" style=\"margin-left:8px;padding:3px 10px;border-radius:999px;border:1px solid #FDA4AF;background:#FFF1F2;color:#BE123C;font-size:12px;font-weight:700;cursor:pointer;vertical-align:middle\">Копировать</button></h3>"
        + '<p>Вводится в игре с 11 декабря до техработ 10 марта 2027. Все награды привязаны:</p>'
        + '<ul><li>Abyssal Forge Reward Voucher ×1</li><li>Resurrection Spiritstone ×25</li><li>Sync Stone (Unique) ×5</li><li>Wrath Materials Selection Chest ×1</li><li>Rare Theostone Selection Chest ×1</li><li>Key: Hidden Cube ×5</li><li>Growth Pet Chest ×20</li><li>Ascension Binding Chest ×20</li><li>Skin Chest (10 times) ×10</li></ul>'
        + '<div class="ag-tools">'
        + '<a class="ag-tool-link" href="/ru/aion-2/daily-tracker/"><strong>Трекер сбросов AION 2 →</strong><span>Обновлено под 2 сезон (16 дек): живые таймеры сброса в 10:00 МСК и в среду + вехи Season 2.</span></a>'
        + '<a class="ag-tool-link" href="/ru/aion-2/market-tax-calculator/"><strong>Калькулятор налога 20% рынка →</strong><span>Точный расчёт комиссии World Market / Exchange, чистой выручки и цены безубыточности.</span></a>'
        + '</div></section>'

        + '<section class="ag-sec" id="krtw"><h2>5. Обновления Кореи и Тайваня (сравнение с Global)</h2>'
        + f'<p>Серверы Кореи и Тайваня открылись 19 ноября 2025 (примерно на 10,5 месяцев раньше Global) и уже запустили масштабный <strong>1-й юбилей и зимний сезон</strong> (<a href="{TS_KR}" target="_blank" rel="noopener noreferrer">дорожная карта KR/TW</a> / <a href="{INVEN_ANN}" target="_blank" rel="noopener noreferrer">Inven Global</a>):</p>'
        + '<div class="ag-tbl-wrap"><table class="ag-tbl"><thead><tr><th>Дата</th><th>Global (NA/EU/Steam)</th><th>Корея и Тайвань (KR/TW)</th></tr></thead><tbody>'
        + '<tr><td><strong>11 ноя 2026</strong></td><td>Hard-режимы Fire Temple и Ferocious Horn Den.</td><td><strong>Юбилейный патч уже вышел:</strong> Глава 1 Часть 2 «Boundary of Light and Veil», кап уровня 50 → 55, Housing, обновлённый Urugugu Canyon, Nightmare Floor V и соло-режимы.</td></tr>'
        + '<tr><td><strong>25 ноя 2026</strong></td><td>World Market / Exchange (налог 20%), новый Daily Dungeon (~300k привязанной Кинары), 5 слотов стигм, ивент на 14 дней.</td><td>Юбилейные события и ускорение прокачки.</td></tr>'
        + f'<tr><td><strong>2 дек 2026</strong></td><td><strong>Зимнее приветствие Атреи</strong> (после техработ 2 декабря, до техработ 15 декабря PST / 16 декабря CET): торговец Снеговик в Вертероне и Альтгарде, чаще скрытые кубы, большие скрытые кубы (5 ключей), больше открытий кубов экспедиций и превосходства (без подписки x1→x2, с подпиской x2→x3) и пропуск дэва «Клятва рассвета». <a href="{NC_DEC2}" target="_blank" rel="noopener noreferrer">Патчноуты NC от 2 декабря</a>.</td><td>Старт события <strong>Ludra Challenge</strong>.</td></tr>'
        + '<tr><td><strong>16 дек 2026</strong></td><td><strong>Старт 2 сезона:</strong> Brawler, Cradle of Nihility (Normal 180K / Hard 220K), Submerged Life Temple стадии 1–2 (стадия 3 позже; в превью указаны три стадии), Scales, Growth Support, изменения Abyss Corridor. Вход проверяет Combat Power.</td><td>Подготовка к рождественской волне.</td></tr>'
        + '<tr><td><strong>23 дек 2026</strong></td><td><strong>Dying Dramata&rsquo;s Nest</strong> (Normal 180K / Hard 220K).</td><td><strong>Зимняя волна 2:</strong> экспедиция Void Arkanis, Frostwind Valley Transcendence, Nightmare Floor VI и рождественский ивент.</td></tr>'
        + '<tr><td><strong>30 дек 2026</strong></td><td><strong>Middle Abyss</strong> (около 200K*) и <strong>Abyss Outland</strong> (королевская битва на 100 игроков, от 45 уровня). Расписание Outland объявят ближе к 30 декабря.</td><td>Этого превью Global не касается.</td></tr>'
        + '<tr><td><strong>13 янв 2027</strong></td><td><strong>Hall of Illusion</strong> (200K* / 220K*), Brooch, Housing.</td><td>Этого превью Global не касается.</td></tr>'
        + '<tr><td><strong>20 янв 2027</strong></td><td><strong>Azure Breath Island</strong> (200K* / 220K*). Brooch падает и здесь.</td><td>Рейд Sanctuary <strong>Ascension Fortress</strong> и 3 коллаборации в Q1 2027.</td></tr>'
        + '<tr><td><strong>27 янв 2027</strong></td><td><strong>Chalice of Muspel</strong>, рейд Sanctuary на 10 игроков. На датированном пути — Easy 280K*. Normal 320K* и Hard 360K* указаны; время открытия режимов объявят ближе к релизу.</td><td>Этого превью Global не касается.</td></tr>'
        + '<tr><td><strong>3 фев 2027</strong></td><td><strong>Mirror of Scarlet Desire</strong>, стадии 1–2 (240K* / 270K*). Стадия 3 (300K*) позже.</td><td>Этого превью Global не касается.</td></tr>'
        + '</tbody></table></div>'
        + f'<p>* Запланированная боевая мощь (Combat Power) из <a href="{NC_S2}" target="_blank" rel="noopener noreferrer">превью 11 декабря</a>. Может измениться. Пометки KR/TW на новых датах Global в это превью не входят; более ранние строки KR/TW по-прежнему опираются на юбилейные материалы по ссылкам выше.</p></section>'

        + '<section class="ag-sec" id="ingame-ui"><h2>Интерфейс сезонных миссий (официальная схема KR)</h2><figure style="margin:12px 0 0;background:#fff;border:1px solid var(--line,#e2e8f0);border-radius:12px;overflow:hidden;max-width:860px"><img src="/assets/aion-2/season-missions-kr-ui.webp" alt="Официальная схема интерфейса сезонных миссий AION 2 KR: вкладки Бездны, Арены, Превосходства, Кошмара и Испытаний" width="977" height="545" loading="lazy" style="display:block;width:100%;height:auto"><figcaption style="padding:11px 14px;font-size:13px;line-height:1.55;color:#475569"><strong style="display:block;color:#0f172a;margin-bottom:3px">Официальный интерфейс сезонных миссий KR (блоки ①–⑤)</strong>Схема корейского клиента: ① вкладки активностей (Бездна, Арена, Превосходство, Кошмар, Испытания) с переключением Сезон/Неделя, ② карточки задач, ③ кольца прогресса, ④ шкала недельных наград и ⑤ «Забрать всё».</figcaption></figure></section>'
        + '<section class="ag-sec ag-faq" id="faq"><h2>6. Частые вопросы</h2>'
        + '<details open><summary>Поднимут ли кап уровня до 55 на Global во 2 сезоне?</summary><p>В превью от 11 декабря Global остаётся на 45 уровне. Корейское обновление 55 уровня от 11 ноября остаётся в расписании KR/TW, примерно на 10,5 месяцев впереди.</p></details>'
        + '<details><summary>Brawler выходит 16 декабря?</summary><p>Превью от 11 декабря ставит Brawler на старт сезона 16 декабря и даёт пятый бесплатный слот, чтобы завести его, не расставаясь с персонажем. Точный час открытия NCSoft не публиковала, и превью ещё может измениться. 2 сезон стартовал 16 декабря 2026 (патч 34,9 ГБ), класс Brawler уже доступен.</p></details>'
        + '<details><summary>Что перенеслось в конце 1 сезона?</summary><p>Заряженная Odyle Energy и билеты в подземелья перенеслись, как и персонажи, экипировка, Arcana, крылья и облики. Oath Coins и Daeva Pass Shop Coins 1 сезона сбросились на старте 16 декабря. Монеты 2 сезона действуют до 10 марта 2027. Предметы с уже назначенной датой окончания сгорают по расписанию. Незабранные награды пропуска дэва приходят почтой во 2 сезоне.</p></details>'
        + '<details><summary>Когда откроются Middle Abyss и Abyss Outland?</summary><p>30 декабря. 16 декабря меняется Abyss Corridor: порталы у артефактов убирают, каждая фракция входит со своей базы, а награды идут из сундуков внутри Corridor. Middle Abyss — наземный слой без полёта (запланированный вход около 200K). Abyss Outland — королевская битва на 100 игроков. Все начинают уравненными на 1 уровне с одинаковыми характеристиками, режим открыт персонажам от 45 уровня, а расписание объявят ближе к 30 декабря. Очки Бездны на стигмы остаются прежними, и их по-прежнему можно получать в PvE. Новый босс Middle Abyss — Enraged Guardian Lord Nahma.</p></details>'
        + '</section></main>'
    )

    jl = [
        breadcrumb_jsonld("ru", [("Главная", "/ru/"), ("AION 2", "/ru/aion-2/"), ("Гайд по 2 сезону", canon)]),
        {
            "@context": "https://schema.org", "@type": "Article",
            "headline": title, "description": desc,
            "datePublished": "2026-11-29", "dateModified": "2026-12-20",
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
