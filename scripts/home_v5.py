"""Interactive V5 homepage sections for BuffForge (EN + RU).

Design principles:
- Strict image-text correspondence: every visual is real game art or a verified
  in-game screenshot matching the exact tool and mechanic described.
- Purposeful motion: 3D depth carousel, animated SVG workflow paths, and live
  morphing probability/resistance funnels — zero decorative noise.
"""
import html as _html
import json as _json


CSS = """<style id="bf-v5-css">
.v5-sec{margin:40px 0 0}
.v5-head{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:14px;margin-bottom:18px}
.v5-head h2{margin:4px 0 4px;font-size:clamp(22px,2.4vw,28px);line-height:1.18;letter-spacing:-.02em;color:var(--ink,#0F172A)}
.v5-head p{margin:0;font-size:14.5px;color:var(--muted,#475569);max-width:660px}
.v5-toggle{display:inline-flex;align-items:center;gap:7px;padding:8px 14px;border-radius:999px;background:#fff;border:1px solid var(--line,#cbd5e1);font-size:12.5px;font-weight:700;color:var(--ink,#0F172A);cursor:pointer;transition:border-color .2s,background .2s,color .2s}
.v5-toggle:hover{border-color:#E11D48;color:#E11D48}
.v5-toggle.active{background:#0F172A;color:#fff;border-color:#0F172A}

/* 1. 3D Real-Game Perspective Carousel */
.v5-stage{position:relative;padding:24px 16px 20px;border-radius:22px;background:linear-gradient(180deg,#FFFFFF 0%,#F8FAFC 100%);border:1px solid var(--line,#e2e8f0);box-shadow:0 12px 30px -16px rgba(15,23,42,.12);overflow:hidden}
.v5-viewport{position:relative;height:376px;perspective:1350px;display:flex;align-items:center;justify-content:center;user-select:none}
.v5-slide{position:absolute;width:min(650px,88%);height:352px;border-radius:20px;background:#0F172A;border:1px solid rgba(255,255,255,.85);box-shadow:0 24px 50px -18px rgba(15,23,42,.26);overflow:hidden;cursor:pointer;transition:transform 520ms cubic-bezier(.22,1,.36,1),opacity 420ms ease,filter 420ms ease}
.v5-slide[data-pos="center"]{transform:translate3d(0,0,0) scale(1) rotateY(0deg);opacity:1;z-index:10;filter:none}
.v5-slide[data-pos="left"]{transform:translate3d(-44%,8px,-150px) scale(.84) rotateY(14deg);opacity:.72;z-index:5;filter:saturate(.85) brightness(.94)}
.v5-slide[data-pos="right"]{transform:translate3d(44%,8px,-150px) scale(.84) rotateY(-14deg);opacity:.72;z-index:5;filter:saturate(.85) brightness(.94)}
.v5-slide[data-pos="back"]{transform:translate3d(0,12px,-260px) scale(.72);opacity:0;z-index:1;pointer-events:none}
.v5-media{position:relative;width:100%;height:100%;overflow:hidden;background:#0F172A}
.v5-media::after{content:"";position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(180deg,rgba(15,23,42,.16) 0%,rgba(15,23,42,.05) 38%,rgba(15,23,42,.74) 100%)}
.v5-media img.v5-art,.v5-media img.v5-proof{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:opacity 360ms ease,transform 520ms cubic-bezier(.22,1,.36,1)}
.v5-media img.v5-proof{opacity:0;object-fit:contain;background:#0B1120}
.v5-slide.show-proof .v5-media img.v5-art{opacity:0;transform:scale(1.03)}
.v5-slide.show-proof .v5-media img.v5-proof{opacity:1}
.v5-slide.show-proof .v5-media::after{background:linear-gradient(180deg,rgba(15,23,42,.12) 0%,transparent 55%,rgba(15,23,42,.58) 100%)}
.v5-top{position:absolute;top:14px;left:14px;right:14px;z-index:4;display:flex;align-items:center;justify-content:space-between;gap:8px}
.v5-pill{display:inline-flex;align-items:center;padding:5px 11px;border-radius:999px;background:rgba(255,255,255,.92);backdrop-filter:blur(10px);font-size:11px;font-weight:800;color:#0F172A;box-shadow:0 4px 12px rgba(15,23,42,.12)}
.v5-pill.coral{color:#E11D48}
.v5-pill.teal{color:#0D9488}
.v5-pip{position:absolute;right:14px;top:52px;z-index:4;width:176px;border-radius:11px;overflow:hidden;border:2px solid rgba(255,255,255,.92);box-shadow:0 12px 26px -8px rgba(0,0,0,.55);background:#0F172A;transition:transform .28s ease,opacity .28s ease}
.v5-pip img{display:block;width:100%;height:96px;object-fit:cover}
.v5-pip-cap{padding:4px 8px;background:rgba(15,23,42,.92);color:#fff;font-size:10px;font-weight:800;display:flex;justify-content:space-between;letter-spacing:.03em}
.v5-pip-cap em{font-style:normal;color:#2DD4BF}
.v5-slide.show-proof .v5-pip{opacity:0;transform:scale(.9);pointer-events:none}
.v5-dock{position:absolute;left:14px;right:14px;bottom:14px;z-index:4;padding:13px 16px;border-radius:15px;background:rgba(255,255,255,.92);backdrop-filter:blur(14px);display:flex;align-items:center;justify-content:space-between;gap:14px;box-shadow:0 10px 24px -10px rgba(15,23,42,.2)}
.v5-dock h3{margin:0;font-size:15.5px;font-weight:800;color:#0F172A;line-height:1.25}
.v5-dock p{margin:3px 0 0;font-size:12.5px;color:#475569;line-height:1.35}
.v5-dock-r{display:flex;align-items:center;gap:12px;flex-shrink:0}
.v5-stat{text-align:right}
.v5-stat strong{display:block;font-size:16px;font-weight:800;color:#E11D48;font-variant-numeric:tabular-nums;white-space:nowrap}
.v5-stat small{display:block;font-size:10.5px;font-weight:700;color:#64748B;text-transform:uppercase}
.v5-cta{display:inline-flex;align-items:center;padding:8px 13px;border-radius:10px;background:#E11D48;color:#fff !important;font-size:12.5px;font-weight:700;text-decoration:none;white-space:nowrap;transition:background .2s,transform .15s}
.v5-cta:hover{background:#BE123C;transform:translateY(-1px)}
.v5-nav{margin-top:14px;display:flex;align-items:center;justify-content:center;gap:12px}
.v5-arr{width:34px;height:34px;border-radius:50%;border:1px solid var(--line,#cbd5e1);background:#fff;color:#0F172A;font-size:15px;font-weight:700;cursor:pointer;display:grid;place-items:center;transition:border-color .2s,color .2s}
.v5-arr:hover{border-color:#E11D48;color:#E11D48}
.v5-dots{display:flex;align-items:center;gap:7px}
.v5-dot{height:7px;width:18px;border-radius:999px;border:none;padding:0;background:rgba(15,23,42,.15);cursor:pointer;transition:width .25s,background .25s}
.v5-dot.active{width:40px;background:#E11D48}

/* Segmented Tabs */
.v5-tabs{display:inline-flex;gap:4px;background:#fff;padding:4px;border-radius:999px;border:1px solid var(--line,#cbd5e1)}
.v5-tab{border:none;background:transparent;padding:6px 14px;border-radius:999px;font-size:12.5px;font-weight:700;color:#475569;cursor:pointer;transition:background .2s,color .2s}
.v5-tab.active{background:#0F172A;color:#fff}

/* 2. Connected Workflow Flowchart */
.v5-flow{background:#fff;border-radius:20px;border:1px solid var(--line,#e2e8f0);box-shadow:0 8px 24px -14px rgba(15,23,42,.08);padding:22px;position:relative;overflow:hidden}
.v5-flow-wrap{position:relative;padding:6px 0 4px}
.v5-flow-svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
.v5-path-base{fill:none;stroke:rgba(15,23,42,.13);stroke-width:2.2}
.v5-path-live{fill:none;stroke:url(#v5FlowGrad);stroke-width:3.2;stroke-dasharray:8 7;animation:v5dash 1.2s linear infinite}
@keyframes v5dash{to{stroke-dashoffset:-30}}
.v5-nodes{position:relative;z-index:2;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.v5-node{text-align:left;background:#fff;border:1.5px solid var(--line,#e2e8f0);border-radius:15px;padding:14px 15px;cursor:pointer;transition:transform .2s,border-color .2s,box-shadow .2s}
.v5-node:hover{transform:translateY(-2px);border-color:#94A3B8}
.v5-node.passed{border-color:#0D9488}
.v5-node.active{border-color:#E11D48;box-shadow:0 0 0 3px rgba(225,29,72,.10),0 10px 22px -12px rgba(225,29,72,.28);transform:translateY(-2px)}
.v5-node-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px}
.v5-num{width:24px;height:24px;border-radius:7px;background:#F1F5F9;color:#475569;font-size:11px;font-weight:800;display:grid;place-items:center}
.v5-node.passed .v5-num{background:#0D9488;color:#fff}
.v5-node.active .v5-num{background:#E11D48;color:#fff}
.v5-ntag{font-size:10px;font-weight:800;text-transform:uppercase;letter-spacing:.05em;color:#64748B;background:#F8FAFC;padding:2px 7px;border-radius:999px}
.v5-node h4{margin:0 0 4px;font-size:14px;font-weight:800;color:#0F172A}
.v5-node p{margin:0;font-size:12px;color:#475569;line-height:1.4}
.v5-nmet{margin-top:10px;padding-top:8px;border-top:1px dashed var(--line,#e2e8f0);font-size:12px;font-weight:800;color:#E11D48;font-variant-numeric:tabular-nums}
.v5-insp{margin-top:18px;display:grid;grid-template-columns:1.15fr .85fr;gap:20px;align-items:center;background:#F8FAFC;border:1px solid var(--line,#e2e8f0);border-radius:16px;padding:16px 18px}
.v5-insp-k{font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:.07em;color:#0D9488;margin-bottom:4px}
.v5-insp h3{margin:0 0 6px;font-size:17px;font-weight:800;color:#0F172A}
.v5-insp p{margin:0 0 12px;font-size:13.5px;color:#475569;line-height:1.5}
.v5-insp-foot{display:flex;flex-wrap:wrap;align-items:center;gap:8px}
.v5-chip{padding:5px 10px;border-radius:8px;background:#fff;border:1px solid var(--line,#e2e8f0);font-size:11.5px;font-weight:700;color:#0F172A}
.v5-shot{position:relative;border-radius:12px;overflow:hidden;border:1px solid var(--line,#cbd5e1);background:#0F172A;aspect-ratio:16/9;cursor:zoom-in}
.v5-shot img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .3s ease}
.v5-shot:hover img{transform:scale(1.03)}
.v5-shot-cap{position:absolute;left:8px;bottom:8px;padding:4px 9px;border-radius:7px;background:rgba(15,23,42,.85);color:#fff;font-size:11px;font-weight:700}

/* 3. Interactive Funnel + Telemetry Gauge */
.v5-fgrid{display:grid;grid-template-columns:1.25fr .75fr;gap:18px}
.v5-panel{background:#fff;border-radius:20px;border:1px solid var(--line,#e2e8f0);box-shadow:0 8px 24px -14px rgba(15,23,42,.08);padding:22px}
.v5-fctrl{padding:12px 14px;border-radius:12px;background:#F8FAFC;border:1px solid var(--line,#e2e8f0);margin-bottom:14px}
.v5-srow{display:flex;justify-content:space-between;align-items:baseline;font-size:13px;font-weight:700;margin-bottom:6px}
.v5-srow strong{color:#E11D48;font-variant-numeric:tabular-nums}
.v5-fctrl input[type=range]{width:100%;accent-color:#E11D48;cursor:pointer}
.v5-bchecks{display:flex;flex-wrap:wrap;gap:8px}
.v5-bchip{border:1.5px solid var(--line,#cbd5e1);background:#fff;color:#0F172A;padding:6px 11px;border-radius:9px;font-size:12px;font-weight:700;cursor:pointer;transition:all .18s}
.v5-bchip.on{background:rgba(13,148,136,.10);border-color:#0D9488;color:#0F766E}
.v5-fsvg{width:100%;height:auto;display:block}
.v5-gpanel{display:flex;flex-direction:column;justify-content:space-between;background:linear-gradient(180deg,#FFFFFF 0%,#FFF5F7 100%)}
.v5-gwrap{display:flex;justify-content:center;padding:8px 0}
.v5-gsvg{width:186px;height:186px}
.v5-gtrack{fill:none;stroke:rgba(15,23,42,.08);stroke-width:13}
.v5-garc{fill:none;stroke:url(#v5GaugeGrad);stroke-width:13;stroke-linecap:round;transform:rotate(-90deg);transform-origin:50% 50%;transition:stroke-dashoffset .45s cubic-bezier(.22,1,.36,1)}
.v5-dgrid{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:12px}
.v5-dcard{padding:10px 12px;border-radius:11px;background:#fff;border:1px solid var(--line,#e2e8f0)}
.v5-dcard span{display:block;font-size:11px;font-weight:700;color:#64748B}
.v5-dcard strong{font-size:16px;font-weight:800;color:#0F172A;font-variant-numeric:tabular-nums}
.v5-dcard strong.up{color:#0D9488}

/* Lightbox */
.v5-lb{position:fixed;inset:0;z-index:120;background:rgba(15,23,42,.80);backdrop-filter:blur(8px);display:none;align-items:center;justify-content:center;padding:20px}
.v5-lb.open{display:flex}
.v5-lb-box{max-width:900px;width:100%;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 28px 70px rgba(0,0,0,.45)}
.v5-lb-box img{width:100%;max-height:70vh;object-fit:contain;background:#0B1120;display:block}
.v5-lb-bar{padding:13px 18px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.v5-lb-bar span{font-size:13px;font-weight:700;color:#0F172A}
.v5-lb-close{border:none;background:#0F172A;color:#fff;padding:7px 14px;border-radius:999px;font-size:12.5px;font-weight:700;cursor:pointer}

@media(max-width:920px){
  .v5-nodes{grid-template-columns:1fr 1fr}
  .v5-insp,.v5-fgrid{grid-template-columns:1fr}
  .v5-pip{width:136px;top:48px}
  .v5-pip img{height:74px}
  .v5-dock{flex-direction:column;align-items:flex-start;gap:8px}
  .v5-dock-r{width:100%;justify-content:space-between}
}
@media(max-width:600px){
  .v5-nodes{grid-template-columns:1fr}
  .v5-viewport{height:340px}
  .v5-slide{width:96%;height:320px}
  .v5-pip{display:none}
}
</style>"""


def render_v5_sections(lang, prefix):
    is_ru = (lang == "ru")

    t = {
        "en": {
            "sc_lbl": "REAL-GAME SHOWCASE",
            "sc_h": "Verified Tools Backed by In-Game Captures",
            "sc_sub": "Every card pairs the actual game with the in-game UI we tested against. Click the active card or toggle to inspect the full capture.",
            "flip_on": "Full In-Game Screen",
            "flip_off": "Show Game Cover + PiP",
            "open_tool": "Open tool →",
            "fl_lbl": "CONNECTED WORKFLOWS",
            "fl_h": "How BuffForge Tools Pass Data Downstream",
            "fl_sub": "Click any step to trace the real calculation path and inspect the matching in-game capture.",
            "fn_lbl": "LIVE TELEMETRY FUNNEL",
            "fn_h": "Test Real Patch & Progression Math Here",
            "fn_sub": "Adjust inputs to preview how v1.0.11 fusion odds (unchanged from the v1.0.9 table) or Act 1–3 resistance rewards narrow your target.",
            "tab_poe2": "PoE 2 Pipeline",
            "tab_dps": "DPS v1.0.11 Math",
            "tab_rob": "ROB RUN Loop",
            "ftab_dps": "DPS v1.0.11 Funnel",
            "ftab_poe2": "PoE 2 Res Funnel",
            "close": "Close",
        },
        "ru": {
            "sc_lbl": "ВИТРИНА ИНСТРУМЕНТОВ",
            "sc_h": "Проверенные инструменты с реальными скриншотами",
            "sc_sub": "На каждой карточке — реальная игра и интерфейс, по которому мы сверяли формулы. Нажмите на карточку или кнопку, чтобы раскрыть полный скриншот.",
            "flip_on": "Полный скриншот из игры",
            "flip_off": "Обложка игры + превью UI",
            "open_tool": "Открыть →",
            "fl_lbl": "СВЯЗАННЫЕ СЦЕНАРИИ",
            "fl_h": "Как инструменты BuffForge передают данные друг другу",
            "fl_sub": "Нажмите на любой шаг, чтобы увидеть расчётную цепочку и соответствующий скриншот из игры.",
            "fn_lbl": "ЖИВАЯ ВОРОНКА РАСЧЁТОВ",
            "fn_h": "Проверьте реальные формулы прямо на главной",
            "fn_sub": "Меняйте параметры, чтобы увидеть шансы слияния DPS v1.0.11 (таблица v1.0.9 без изменений) или расчёт бесплатных резистов PoE 2.",
            "tab_poe2": "Цепочка PoE 2",
            "tab_dps": "Формулы DPS v1.0.11",
            "tab_rob": "Цикл ROB RUN",
            "ftab_dps": "Воронка DPS v1.0.11",
            "ftab_poe2": "Воронка резистов PoE 2",
            "close": "Закрыть",
        },
    }[lang]

    slides = [
        {
            "cover": "/assets/games/path-of-exile-2-wide.jpg",
            "proof": "/assets/poe2/character-resistances-ui.webp",
            "alt": "Path of Exile 2 official key art" if not is_ru else "Официальный арт Path of Exile 2",
            "palt": "Path of Exile 2 in-game resistances screen" if not is_ru else "Экран сопротивлений в Path of Exile 2",
            "badge1": "Path of Exile 2 · 1.0",
            "badge2": "Campaign → Gear Sync" if not is_ru else "Кампания → Экипировка",
            "pip_l": "RESISTANCES UI" if not is_ru else "ПАНЕЛЬ РЕЗИСТОВ",
            "pip_r": "ACT 1–3",
            "title": "Elemental Resistance & Campaign Audit" if not is_ru else "Аудит резистов и наград кампании",
            "desc": "Separates Act 1–3 free boss rewards from endgame gear gaps before you craft." if not is_ru else "Отделяет бесплатные награды боссов актов 1–3 от нехватки резистов на вещах.",
            "val": "+30% Free" if not is_ru else "+30% база",
            "sub": "3 Boss Checks" if not is_ru else "3 босса",
            "url": "%s/path-of-exile-2/resistance-calculator/" % prefix,
        },
        {
            "cover": "/assets/games/desktop-pension-squad-wide.jpg",
            "proof": "/assets/dps/workshop-fuse-ui.webp",
            "alt": "Desktop Pension Squad official key art" if not is_ru else "Официальный арт Desktop Pension Squad",
            "palt": "Desktop Pension Squad Workshop Fuse UI" if not is_ru else "Интерфейс мастерской Desktop Pension Squad",
            "badge1": "Desktop Pension Squad · v1.0.11",
            "badge2": "Steam Build 27112704",
            "pip_l": "WORKSHOP UI" if not is_ru else "МАСТЕРСКАЯ",
            "pip_r": "80.25%",
            "title": "Workshop Fusion & Upgrade Planner V2" if not is_ru else "Калькулятор слияния V2 (v1.0.11)",
            "desc": "v1.0.11 client; fusion odds unchanged from the v1.0.9 table (49.88% → 80.00%) with 50%–99% target fuse math." if not is_ru else "Клиент v1.0.11; шансы слияния как в таблице v1.0.9 (49.88% → 80.00%) и расчёт числа попыток.",
            "val": "80.25%",
            "sub": "Per 9-Item Fuse" if not is_ru else "За 1 слияние",
            "url": "%s/desktop-pension-squad/fuse-salvage-calculator/" % prefix,
        },
        {
            "cover": "/assets/rob-run/fel-hero.webp",
            "proof": "/assets/rob-run/fence-deal-ui.webp",
            "alt": "ROB RUN heist gameplay scene" if not is_ru else "Сцена ограбления в ROB RUN",
            "palt": "ROB RUN in-game Fence deal screen" if not is_ru else "Экран сделки со скупщиком в ROB RUN",
            "badge1": "ROB RUN · 569 Items" if not is_ru else "ROB RUN · 569 предметов",
            "badge2": "Loot → Jail Linked" if not is_ru else "Лут → Тюрьма",
            "pip_l": "FENCE UI" if not is_ru else "СКУПЩИК",
            "pip_r": "373 PRICED" if not is_ru else "373 ЦЕНЫ",
            "title": "Loot Profit Analytics V2 & Jail Time Sync" if not is_ru else "Аналитика лута V2 и расчёт срока",
            "desc": "Logs real Fence payouts, ranks route $/hr, and syncs pace into Jail Time." if not is_ru else "Учёт реальных сделок у скупщика, рейтинг маршрутов $/час и расчёт срока.",
            "val": "$500k / yr" if not is_ru else "$500k / год",
            "sub": "373 Priced Items" if not is_ru else "373 цены",
            "url": "%s/rob-run/loot-profit-calculator/" % prefix,
        },
        {
            "cover": "/assets/games/dawn-of-war-4-wide.jpg",
            "proof": "/assets/dow4/last-stand-wave9-xp.webp",
            "alt": "Dawn of War IV official key art" if not is_ru else "Официальный арт Dawn of War IV",
            "palt": "Dawn of War IV Last Stand Wave 9 XP breakdown" if not is_ru else "Экран опыта 9-й волны Last Stand в Dawn of War IV",
            "badge1": "Dawn of War IV",
            "badge2": "251,010 Max XP",
            "pip_l": "WAVE 9 XP" if not is_ru else "ВОЛНА 9 XP",
            "pip_r": "LV. 1–30",
            "title": "Last Stand XP & 20-Wave Level Planner" if not is_ru else "Планировщик опыта Last Stand (20 волн)",
            "desc": "Verified Wave 5/10/15/20 base payouts across all 5 Last Stand commanders." if not is_ru else "Проверенные награды за 5/10/15/20 волны для всех 5 командиров.",
            "val": "5,100 XP",
            "sub": "Wave 20 Base" if not is_ru else "База 20 волны",
            "url": "%s/dawn-of-war-4/last-stand-xp-calculator/" % prefix,
        },
    ]

    pos_map = ["center", "right", "back", "left"]
    slides_html = []
    for i, s in enumerate(slides):
        slides_html.append(
            '<article class="v5-slide" data-idx="%d" data-pos="%s">'
            '<div class="v5-media">'
            '<img class="v5-art" src="%s" alt="%s" loading="lazy">'
            '<img class="v5-proof" src="%s" alt="%s" loading="lazy">'
            '<div class="v5-top"><span class="v5-pill coral">%s</span><span class="v5-pill teal">%s</span></div>'
            '<div class="v5-pip"><img src="%s" alt="" loading="lazy"><div class="v5-pip-cap"><span>%s</span><em>%s</em></div></div>'
            '<div class="v5-dock"><div><h3>%s</h3><p>%s</p></div>'
            '<div class="v5-dock-r"><div class="v5-stat"><strong>%s</strong><small>%s</small></div>'
            '<a class="v5-cta" href="%s">%s</a></div></div>'
            '</div></article>'
            % (i, pos_map[i], s["cover"], _html.escape(s["alt"], quote=True),
               s["proof"], _html.escape(s["palt"], quote=True),
               s["badge1"], s["badge2"], s["proof"], s["pip_l"], s["pip_r"],
               s["title"], s["desc"], s["val"], s["sub"], s["url"], t["open_tool"])
        )

    dots_html = "".join(
        '<button class="v5-dot%s" type="button" data-di="%d" aria-label="Slide %d"></button>'
        % (" active" if i == 0 else "", i, i + 1)
        for i in range(len(slides))
    )

    flows_data = {
        "poe2": [
            {
                "tag": "Audit" if not is_ru else "Аудит",
                "title": "Campaign Boss Check" if not is_ru else "Проверка боссов кампании",
                "desc": "Check Beira, Garukhan & Blackjaw permanent rewards." if not is_ru else "Отметьте награды Беиры, Гарухан и Блэкджо.",
                "metric": "+10% × 3 Elements" if not is_ru else "+10% × 3 стихии",
                "detail": "Before spending orbs on rings, check which permanent Act 1–3 resistance bosses your character already cleared." if not is_ru else "Перед покупкой колец проверьте, какие постоянные награды за боссов актов 1–3 уже получены.",
                "pills": (["Beira: +10% Cold", "Garukhan: +10% Light", "Blackjaw: +10% Fire"] if not is_ru else ["Беира: +10% холод", "Гарухан: +10% молния", "Блэкджо: +10% огонь"]),
                "img": "/assets/poe2/character-resistances-ui.webp",
                "cap": "PoE 2 · Character Resistances Panel" if not is_ru else "PoE 2 · Панель сопротивлений персонажа",
                "url": "%s/path-of-exile-2/campaign-checklist/" % prefix,
                "cta": "Open Campaign Audit →" if not is_ru else "Открыть чек-лист кампании →",
            },
            {
                "tag": "Sync" if not is_ru else "Связка",
                "title": "Local Storage Sync" if not is_ru else "Передача в калькулятор",
                "desc": "Missing boss bonuses pass into Resistance Calculator." if not is_ru else "Недостающие бонусы передаются автоматически.",
                "metric": "?cf=&cc=&cl= Sync",
                "detail": "Your checked campaign rewards sync via localStorage and URL parameters straight into the Resistance Calculator — zero login." if not is_ru else "Отмеченные награды синхронизируются через localStorage и URL-параметры прямо в калькулятор резистов без входа.",
                "pills": (["Zero Double-Counting", "Instant Sync", "No Login"] if not is_ru else ["Без двойного учёта", "Мгновенная синхронизация", "Без входа"]),
                "img": "/assets/poe2/character-resistances-ui.webp",
                "cap": "PoE 2 · Cruel Penalty & Uncapped Totals" if not is_ru else "PoE 2 · Штрафы и сумма без капа",
                "url": "%s/path-of-exile-2/resistance-calculator/" % prefix,
                "cta": "Open Resistance Calc →" if not is_ru else "Открыть калькулятор резистов →",
            },
            {
                "tag": "Compare" if not is_ru else "Сравнение",
                "title": "Gear Swap Delta" if not is_ru else "Замена экипировки",
                "desc": "Compare ring or rune swaps against Cruel -60%." if not is_ru else "Сравнение колец и рун с учётом штрафа -60%.",
                "metric": "Uncapped vs 75%" if not is_ru else "Сумма vs 75%",
                "detail": "Swap a ring or belt in one click to see exact Fire, Cold, Lightning, and Chaos headroom before committing a trade." if not is_ru else "Проверьте замену кольца или пояса в один клик, чтобы не просесть по капам после сделки.",
                "pills": (["Cruel -60% Penalty", "Overcap Buffer", "1-Click Diff"] if not is_ru else ["Штраф -60%", "Запас оверкапа", "Сравнение в 1 клик"]),
                "img": "/assets/poe2/character-resistances-ui.webp",
                "cap": "PoE 2 · Resistance Cap Breakdown" if not is_ru else "PoE 2 · Разбор капов сопротивлений",
                "url": "%s/path-of-exile-2/resistance-calculator/" % prefix,
                "cta": "Test Gear Swaps →" if not is_ru else "Сравнить экипировку →",
            },
            {
                "tag": "Target" if not is_ru else "Цель",
                "title": "75% Endgame Cap" if not is_ru else "Кап 75% в эндгейме",
                "desc": "Clean split: Free Campaign vs. Gear Needed." if not is_ru else "Чёткое деление: кампания против вещей.",
                "metric": "0% Wasted Affixes" if not is_ru else "0% лишних аффиксов",
                "detail": "See immediately whether you need a +30% ring craft or simply forgot to kill Blackjaw in Act 3." if not is_ru else "Сразу видно: нужно ли крафтить кольцо на +30% или вы просто пропустили Блэкджо в 3-м акте.",
                "pills": (["1.0 Launch Ready", "Dec 11 · 11:00 PST", "Verified Dec 2026"] if not is_ru else ["Готово к 1.0", "11 дек · 22:00 МСК", "Проверено дек 2026"]),
                "img": "/assets/poe2/character-resistances-ui.webp",
                "cap": "PoE 2 · Verified Endgame Cap Audit" if not is_ru else "PoE 2 · Проверка эндгейм-капа",
                "url": "%s/path-of-exile-2/resistance-calculator/" % prefix,
                "cta": "Open Resistance Calc →" if not is_ru else "Открыть калькулятор →",
            },
        ],
        "dps": [
            {
                "tag": "Stock" if not is_ru else "Запас",
                "title": "Epic Gear Stock" if not is_ru else "Запас Epic-вещей",
                "desc": "Enter Lv.20–30 Epic items currently in storage." if not is_ru else "Укажите число Epic-предметов 20–30 ур.",
                "metric": "9 Items = 1 Fuse" if not is_ru else "9 шт. = 1 слияние",
                "detail": "Input your storage count to calculate complete 9-item Workshop batches and exact leftover remainder pieces." if not is_ru else "Введите запас на складе, чтобы сразу увидеть число полных партий по 9 предметов и остаток.",
                "pills": (["9-Item Batches", "Remainder Count", "No Login"] if not is_ru else ["Партии по 9 шт.", "Учёт остатка", "Без входа"]),
                "img": "/assets/dps/workshop-fuse-ui.webp",
                "cap": "DPS · In-Game Workshop Fuse UI (Build 27112704)" if not is_ru else "DPS · Интерфейс мастерской (Build 27112704)",
                "url": "%s/desktop-pension-squad/fuse-salvage-calculator/" % prefix,
                "cta": "Open DPS Fuse Calc →" if not is_ru else "Открыть калькулятор DPS →",
            },
            {
                "tag": "Patch" if not is_ru else "Патч",
                "title": "v1.0.11 · odds unchanged" if not is_ru else "v1.0.11 · шансы без изменений",
                "desc": "Verified Build 27112704 buff (+30.12% rate)." if not is_ru else "Подтверждённый бафф Build 27112704 (+30.12%).",
                "metric": "49.88% → 80.00%",
                "detail": "Direct in-client verification: Lv.20–30 Epic → Legendary rate jumped from 49.88% to 80.00% plus 0.25% Immortal crit." if not is_ru else "Проверено в клиенте: шанс Epic → Legendary вырос с 49.88% до 80.00%, плюс 0.25% крит в Immortal.",
                "pills": (["Build 27112704", "80.00% Legendary", "+0.25% Immortal"] if not is_ru else ["Build 27112704", "80.00% Legendary", "+0.25% Immortal"]),
                "img": "/assets/dps/workshop-fuse-ui.webp",
                "cap": "DPS · v1.0.11 client, v1.0.9 Workshop Rates" if not is_ru else "DPS · клиент v1.0.11, шансы Workshop v1.0.9",
                "url": "%s/desktop-pension-squad/fuse-salvage-calculator/" % prefix,
                "cta": "Compare Pre-v1.0.8 Diff →" if not is_ru else "Сравнить с v1.0.8 →",
            },
            {
                "tag": "Planner" if not is_ru else "План",
                "title": "Multi-Fuse Curve" if not is_ru else "Кривая попыток",
                "desc": "Cumulative 50%–99% confidence target planner." if not is_ru else "Сколько попыток нужно для 50%–99% успеха.",
                "metric": "2 Fuses = 96.10%" if not is_ru else "2 слияния = 96.10%",
                "detail": "Computes 1 − (1 − p)^n across your batches so you know exactly how many Epics guarantee a 95% or 99% upgrade." if not is_ru else "Считает совокупную вероятность 1 − (1 − p)^n, чтобы вы точно знали запас под 95% или 99% гарантии.",
                "pills": (["50%–99% Targets", "Exact Batch Math", "Pre-v1.0.8 Diff"] if not is_ru else ["Цели 50%–99%", "Точная формула", "Разница с v1.0.8"]),
                "img": "/assets/dps/primordial-gear-lv80.webp",
                "cap": "DPS · High-Tier Primordial Gear Lv.80 Capture" if not is_ru else "DPS · Высокоуровневая экипировка Lv.80",
                "url": "%s/desktop-pension-squad/fuse-salvage-calculator/" % prefix,
                "cta": "Open Upgrade Planner →" if not is_ru else "Открыть планировщик →",
            },
            {
                "tag": "Tier" if not is_ru else "Тир",
                "title": "Immortal Decision" if not is_ru else "Переход в Immortal",
                "desc": "Compare fusing now vs. Lv.30–40 Immortal tier." if not is_ru else "Слить сейчас или копить на тир 30–40 ур.",
                "metric": "33.28% → 50.00%",
                "detail": "Lv.30–40+ Legendary → Immortal also jumped from 33.28% to 50.00% (+0.17% Ascendant) — check both tiers side by side." if not is_ru else "Шанс Legendary → Immortal (30–40+ ур.) также вырос с 33.28% до 50.00% (+0.17% Ascendant).",
                "pills": (["Immortal 50.00%", "Ascendant 0.17%", "DPS Wiki Verified"] if not is_ru else ["Immortal 50.00%", "Ascendant 0.17%", "Сверено с вики"]),
                "img": "/assets/dps/primordial-gear-lv80.webp",
                "cap": "DPS · Endgame Gear Progression Reference" if not is_ru else "DPS · Прогрессия эндгейм-экипировки",
                "url": "%s/desktop-pension-squad/fuse-salvage-calculator/" % prefix,
                "cta": "Open DPS Fuse Calc →" if not is_ru else "Открыть калькулятор →",
            },
        ],
        "rob": [
            {
                "tag": "Catalog" if not is_ru else "База",
                "title": "569-Item Loot Table" if not is_ru else "База из 569 предметов",
                "desc": "Pick haul items from 373 verified Fence prices." if not is_ru else "Выберите добычу среди 373 проверенных цен.",
                "metric": "373 Priced Items" if not is_ru else "373 точные цены",
                "detail": "Look up exact Fence payout values without digging through outdated community spreadsheets." if not is_ru else "Проверяйте точные выплаты скупщика без поиска по устаревшим таблицам.",
                "pills": (["569 Total Items", "373 Priced", "Instant Filter"] if not is_ru else ["569 предметов", "373 с ценой", "Быстрый фильтр"]),
                "img": "/assets/rob-run/fence-deal-ui.webp",
                "cap": "ROB RUN · In-Game Fence Deal UI" if not is_ru else "ROB RUN · Интерфейс сделки у скупщика",
                "url": "%s/rob-run/loot-profit-calculator/" % prefix,
                "cta": "Open Loot Calculator →" if not is_ru else "Открыть калькулятор лута →",
            },
            {
                "tag": "Logger" if not is_ru else "Журнал",
                "title": "Route $/hr Analytics" if not is_ru else "Аналитика $/час",
                "desc": "Log heist runs locally and rank best routes." if not is_ru else "Записывайте забеги и сравнивайте маршруты.",
                "metric": "CSV Export + Rank" if not is_ru else "Экспорт CSV",
                "detail": "Track real cashout runs in browser storage, rank districts by net $/hr, and export your log to CSV anytime." if not is_ru else "Сохраняйте реальные забеги локально в браузере, ранжируйте районы по $/час и выгружайте в CSV.",
                "pills": (["Local Run Logger", "Route $/hr Rank", "1-Click CSV"] if not is_ru else ["Локальный журнал", "Рейтинг $/час", "Экспорт CSV"]),
                "img": "/assets/rob-run/fence-cash-pickup.webp",
                "cap": "ROB RUN · In-Game Fence Cash Pickup" if not is_ru else "ROB RUN · Получение наличных у скупщика",
                "url": "%s/rob-run/loot-profit-calculator/" % prefix,
                "cta": "Log Your Runs →" if not is_ru else "Открыть журнал забегов →",
            },
            {
                "tag": "Bridge" if not is_ru else "Связка",
                "title": "Pace → Jail Sync" if not is_ru else "Темп → Срок тюрьмы",
                "desc": "Syncs average haul straight into Jail Time." if not is_ru else "Передаёт средний доход в расчёт срока.",
                "metric": "$500,000 = +1 yr" if not is_ru else "$500,000 = +1 год",
                "detail": "One click sends your logged $/hr pace directly into the Jail Time & Authority Calculator to check raid risk." if not is_ru else "Одним кликом ваш темп $/час передаётся в калькулятор тюремного срока для оценки риска облавы.",
                "pills": (["Auto Pace Sync", "Sentence Formula", "Risk Check"] if not is_ru else ["Авто-передача", "Формула срока", "Оценка риска"]),
                "img": "/assets/rob-run/lag-prison.webp",
                "cap": "ROB RUN · In-Game Prison / Raid Consequence" if not is_ru else "ROB RUN · Тюрьма в ROB RUN",
                "url": "%s/rob-run/jail-time-authority-calculator/" % prefix,
                "cta": "Open Jail Calculator →" if not is_ru else "Открыть калькулятор срока →",
            },
            {
                "tag": "Wipe" if not is_ru else "Вайп",
                "title": "7-Day Raid Plan" if not is_ru else "План на 7-дневный вайп",
                "desc": "Cash out before the weekly Federal Raid hits." if not is_ru else "Успейте сбыть лут до еженедельной облавы.",
                "metric": "7-Day Cycle" if not is_ru else "Цикл 7 дней",
                "detail": "Pair your route $/hr with the live 7-day Federal Raid countdown and wipe checklist so nothing gets lost." if not is_ru else "Совместите доход маршрута с таймером 7-дневной Федеральной облавы и чек-листом перед вайпом.",
                "pills": (["Live Raid Timer", "Wipe Checklist", "EU Ping Fixes"] if not is_ru else ["Таймер облавы", "Чек-лист вайпа", "Фикс пинга EU"]),
                "img": "/assets/rob-run/lag-map.webp",
                "cap": "ROB RUN · District Map & Route Planning" if not is_ru else "ROB RUN · Карта районов и маршрутов",
                "url": "%s/rob-run/wipe-planner/" % prefix,
                "cta": "Open Wipe Planner →" if not is_ru else "Открыть планировщик вайпа →",
            },
        ],
    }

    funnel_cfg = {
        "isRu": is_ru,
        "dpsUrl": "%s/desktop-pension-squad/fuse-salvage-calculator/" % prefix,
        "poeUrl": "%s/path-of-exile-2/campaign-checklist/" % prefix,
        "dpsCta": "Open Full DPS Calculator →" if not is_ru else "Открыть полный калькулятор DPS →",
        "poeCta": "Open PoE 2 Campaign Audit →" if not is_ru else "Открыть аудит кампании PoE 2 →",
    }

    payload = _json.dumps({"flows": flows_data, "funnel": funnel_cfg, "t": t}, ensure_ascii=False)

    html = CSS + (
        # Section 1: 3D Real-Game Showcase Carousel
        '<section class="v5-sec" id="v5-showcase">'
        + '<div class="v5-head"><div><p class="sec-label">%s</p><h2>%s</h2><p>%s</p></div>'
        + '<button class="v5-toggle" id="v5-flip-btn" type="button">%s</button></div>'
        + '<div class="v5-stage"><div class="v5-viewport" id="v5-vp">%s</div>'
        + '<div class="v5-nav"><button class="v5-arr" id="v5-prev" type="button" aria-label="Previous">‹</button>'
        + '<div class="v5-dots" id="v5-dots">%s</div>'
        + '<button class="v5-arr" id="v5-next" type="button" aria-label="Next">›</button></div></div>'
        + '</section>'
        # Section 2: Connected Workflow Flowchart
        + '<section class="v5-sec" id="v5-flowchart">'
        + '<div class="v5-head"><div><p class="sec-label">%s</p><h2>%s</h2><p>%s</p></div>'
        + '<div class="v5-tabs" id="v5-ftabs">'
        + '<button class="v5-tab active" type="button" data-f="poe2">%s</button>'
        + '<button class="v5-tab" type="button" data-f="dps">%s</button>'
        + '<button class="v5-tab" type="button" data-f="rob">%s</button></div></div>'
        + '<div class="v5-flow"><div class="v5-flow-wrap" id="v5-fwrap">'
        + '<svg class="v5-flow-svg" id="v5-fsvg"><defs><linearGradient id="v5FlowGrad" x1="0%%" y1="0%%" x2="100%%" y2="0%%">'
        + '<stop offset="0%%" stop-color="#E11D48"/><stop offset="100%%" stop-color="#0D9488"/></linearGradient></defs><g id="v5-flines"></g></svg>'
        + '<div class="v5-nodes" id="v5-fnodes"></div></div>'
        + '<div class="v5-insp"><div><div class="v5-insp-k" id="v5-ik"></div><h3 id="v5-it"></h3><p id="v5-id"></p>'
        + '<div class="v5-insp-foot"><div id="v5-ipills" style="display:flex;flex-wrap:wrap;gap:6px"></div>'
        + '<a class="v5-cta" id="v5-icta" href="#">%s</a></div></div>'
        + '<div class="v5-shot" id="v5-ishot"><img id="v5-iimg" src="" alt="" loading="lazy"><span class="v5-shot-cap" id="v5-icap"></span></div>'
        + '</div></div></section>'
        # Section 3: Interactive Funnel & Telemetry Studio
        + '<section class="v5-sec" id="v5-funnel">'
        + '<div class="v5-head"><div><p class="sec-label">%s</p><h2>%s</h2><p>%s</p></div>'
        + '<div class="v5-tabs" id="v5-fntabs">'
        + '<button class="v5-tab active" type="button" data-fn="dps">%s</button>'
        + '<button class="v5-tab" type="button" data-fn="poe2">%s</button></div></div>'
        + '<div class="v5-fgrid"><div class="v5-panel"><div class="v5-fctrl" id="v5-fnctrl"></div>'
        + '<svg class="v5-fsvg" viewBox="0 0 640 276" preserveAspectRatio="xMidYMid meet"><defs>'
        + '<linearGradient id="v5fg0" x1="0%%" y1="0%%" x2="100%%" y2="0%%"><stop offset="0%%" stop-color="#0F172A"/><stop offset="100%%" stop-color="#334155"/></linearGradient>'
        + '<linearGradient id="v5fg1" x1="0%%" y1="0%%" x2="100%%" y2="0%%"><stop offset="0%%" stop-color="#E11D48"/><stop offset="100%%" stop-color="#FB7185"/></linearGradient>'
        + '<linearGradient id="v5fg2" x1="0%%" y1="0%%" x2="100%%" y2="0%%"><stop offset="0%%" stop-color="#0D9488"/><stop offset="100%%" stop-color="#2DD4BF"/></linearGradient>'
        + '<linearGradient id="v5fg3" x1="0%%" y1="0%%" x2="100%%" y2="0%%"><stop offset="0%%" stop-color="#4F46E5"/><stop offset="100%%" stop-color="#818CF8"/></linearGradient>'
        + '</defs><g id="v5-fnlayers"></g></svg></div>'
        + '<div class="v5-panel v5-gpanel"><div><p class="sec-label" style="margin:0 0 4px">LIVE OUTPUT</p>'
        + '<h3 id="v5-gtitle" style="margin:0;font-size:17px;font-weight:800;color:#0F172A"></h3></div>'
        + '<div class="v5-gwrap"><svg class="v5-gsvg" viewBox="0 0 200 200"><defs>'
        + '<linearGradient id="v5GaugeGrad" x1="0%%" y1="0%%" x2="100%%" y2="100%%"><stop offset="0%%" stop-color="#E11D48"/><stop offset="100%%" stop-color="#0D9488"/></linearGradient>'
        + '</defs><circle class="v5-gtrack" cx="100" cy="100" r="80"/>'
        + '<circle class="v5-garc" id="v5-garc" cx="100" cy="100" r="80" stroke-dasharray="502.65" stroke-dashoffset="502.65"/>'
        + '<text id="v5-gval" x="100" y="102" text-anchor="middle" font-size="30" font-weight="900" fill="#0F172A"></text>'
        + '<text id="v5-gsub" x="100" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="#64748B"></text>'
        + '</svg></div><div><div class="v5-dgrid" id="v5-dcards"></div>'
        + '<a class="v5-cta" id="v5-fncta" href="#" style="width:100%%;justify-content:center"></a></div></div></div></section>'
        # Lightbox
        + '<div class="v5-lb" id="v5-lb"><div class="v5-lb-box"><img id="v5-lbimg" src="" alt="">'
        + '<div class="v5-lb-bar"><span id="v5-lbcap"></span><button class="v5-lb-close" id="v5-lbclose" type="button">%s</button></div></div></div>'
    ) % (
            t["sc_lbl"], t["sc_h"], t["sc_sub"], t["flip_on"], "".join(slides_html), dots_html,
            t["fl_lbl"], t["fl_h"], t["fl_sub"], t["tab_poe2"], t["tab_dps"], t["tab_rob"], t["open_tool"],
            t["fn_lbl"], t["fn_h"], t["fn_sub"], t["ftab_dps"], t["ftab_poe2"],
            t["close"],
        )

    js = """<script>(function(){
var D=__PAYLOAD__;
/* 1. 3D Real-Game Carousel */
var slides=Array.prototype.slice.call(document.querySelectorAll("#v5-vp .v5-slide"));
var dots=Array.prototype.slice.call(document.querySelectorAll("#v5-dots .v5-dot"));
var cur=0,proof=false,flipBtn=document.getElementById("v5-flip-btn");
function renderC(){
  var n=slides.length;
  slides.forEach(function(el,i){
    var d=(i-cur+n)%n;
    el.setAttribute("data-pos",d===0?"center":d===1?"right":d===n-1?"left":"back");
    el.classList.toggle("show-proof",proof);
  });
  dots.forEach(function(d,i){d.classList.toggle("active",i===cur);});
  if(flipBtn){flipBtn.classList.toggle("active",proof);flipBtn.textContent=proof?D.t.flip_off:D.t.flip_on;}
}
slides.forEach(function(el,i){
  el.addEventListener("click",function(e){
    if(e.target.closest("a"))return;
    if(i!==cur){cur=i;renderC();}else{proof=!proof;renderC();}
  });
});
var pBtn=document.getElementById("v5-prev"),nBtn=document.getElementById("v5-next");
if(pBtn)pBtn.addEventListener("click",function(){cur=(cur-1+slides.length)%slides.length;renderC();});
if(nBtn)nBtn.addEventListener("click",function(){cur=(cur+1)%slides.length;renderC();});
dots.forEach(function(d){d.addEventListener("click",function(){cur=parseInt(d.getAttribute("data-di"),10);renderC();});});
if(flipBtn)flipBtn.addEventListener("click",function(){proof=!proof;renderC();});
renderC();

/* Lightbox */
var lb=document.getElementById("v5-lb"),lbImg=document.getElementById("v5-lbimg"),lbCap=document.getElementById("v5-lbcap");
function openLb(src,cap){if(!lb)return;lbImg.src=src;lbCap.textContent=cap;lb.classList.add("open");}
var lbCl=document.getElementById("v5-lbclose");
if(lbCl)lbCl.addEventListener("click",function(){lb.classList.remove("open");});
if(lb)lb.addEventListener("click",function(e){if(e.target===lb)lb.classList.remove("open");});

/* 2. Connected Workflow Flowchart */
var fKey="poe2",fStep=1,fNodes=document.getElementById("v5-fnodes"),fLines=document.getElementById("v5-flines");
function drawLines(){
  var wrap=document.getElementById("v5-fwrap");if(!wrap||!fLines)return;
  var wr=wrap.getBoundingClientRect(),cards=Array.prototype.slice.call(fNodes.querySelectorAll(".v5-node"));
  fLines.innerHTML="";
  for(var i=0;i<cards.length-1;i++){
    var a=cards[i].getBoundingClientRect(),b=cards[i+1].getBoundingClientRect();
    if(Math.abs(a.top-b.top)>36)continue;
    var x1=a.right-wr.left,y1=a.top+a.height/2-wr.top,x2=b.left-wr.left,y2=b.top+b.height/2-wr.top,mx=(x1+x2)/2;
    var d="M "+x1+" "+y1+" C "+mx+" "+y1+", "+mx+" "+y2+", "+x2+" "+y2;
    var p1=document.createElementNS("http://www.w3.org/2000/svg","path");
    p1.setAttribute("d",d);p1.setAttribute("class","v5-path-base");fLines.appendChild(p1);
    if(i<fStep){
      var p2=document.createElementNS("http://www.w3.org/2000/svg","path");
      p2.setAttribute("d",d);p2.setAttribute("class","v5-path-live");fLines.appendChild(p2);
    }
  }
}
function renderFlow(){
  var steps=D.flows[fKey];
  fNodes.innerHTML=steps.map(function(s,i){
    var cls="v5-node"+(i===fStep?" active":i<fStep?" passed":"");
    return '<button type="button" class="'+cls+'" data-st="'+i+'"><div class="v5-node-top"><span class="v5-num">0'+(i+1)+'</span><span class="v5-ntag">'+s.tag+'</span></div><h4>'+s.title+'</h4><p>'+s.desc+'</p><div class="v5-nmet">'+s.metric+'</div></button>';
  }).join("");
  fNodes.querySelectorAll(".v5-node").forEach(function(b){
    b.addEventListener("click",function(){fStep=parseInt(b.getAttribute("data-st"),10);renderFlow();});
  });
  var st=steps[fStep];
  document.getElementById("v5-ik").textContent="STEP 0"+(fStep+1)+" · "+st.tag;
  document.getElementById("v5-it").textContent=st.title;
  document.getElementById("v5-id").textContent=st.detail;
  document.getElementById("v5-ipills").innerHTML=st.pills.map(function(p){return '<span class="v5-chip">'+p+'</span>';}).join("");
  var cta=document.getElementById("v5-icta");cta.href=st.url;cta.textContent=st.cta;
  var img=document.getElementById("v5-iimg");img.src=st.img;img.alt=st.cap;
  document.getElementById("v5-icap").textContent=st.cap;
  document.getElementById("v5-ishot").onclick=function(){openLb(st.img,st.cap);};
  requestAnimationFrame(drawLines);
}
document.querySelectorAll("#v5-ftabs .v5-tab").forEach(function(b){
  b.addEventListener("click",function(){
    document.querySelectorAll("#v5-ftabs .v5-tab").forEach(function(x){x.classList.toggle("active",x===b);});
    fKey=b.getAttribute("data-f");fStep=1;renderFlow();
  });
});
window.addEventListener("resize",drawLines);
renderFlow();

/* 3. Interactive Funnel + Radial Gauge */
var fnMode="dps",epics=18,bosses={beira:true,garukhan:true,blackjaw:false},isRu=D.funnel.isRu;
var fnCtrl=document.getElementById("v5-fnctrl"),fnLayers=document.getElementById("v5-fnlayers");
function drawFunnel(stages){
  var cx=320,maxW=540,h=54,gap=12,y0=10,out="";
  stages.forEach(function(s,i){
    var wt=Math.max(120,maxW*s.t),wb=Math.max(104,maxW*s.b),y1=y0+i*(h+gap),y2=y1+h;
    var d="M "+(cx-wt/2)+" "+y1+" L "+(cx+wt/2)+" "+y1+" L "+(cx+wb/2)+" "+y2+" L "+(cx-wb/2)+" "+y2+" Z";
    out+='<g><path d="'+d+'" fill="url(#v5fg'+i+')" opacity=".95"></path><text x="'+cx+'" y="'+(y1+24)+'" text-anchor="middle" fill="#fff" font-size="13" font-weight="800">'+s.l+'</text><text x="'+cx+'" y="'+(y1+41)+'" text-anchor="middle" fill="rgba(255,255,255,.88)" font-size="11" font-weight="600">'+s.s+'</text></g>';
  });
  fnLayers.innerHTML=out;
}
function setGauge(pct,val,sub,title,cards,url,cta){
  var circ=2*Math.PI*80,c=Math.max(0,Math.min(100,pct));
  document.getElementById("v5-garc").style.strokeDashoffset=(circ*(1-c/100)).toFixed(2);
  document.getElementById("v5-gval").textContent=val;
  document.getElementById("v5-gsub").textContent=sub;
  document.getElementById("v5-gtitle").textContent=title;
  document.getElementById("v5-dcards").innerHTML=cards;
  var a=document.getElementById("v5-fncta");a.href=url;a.textContent=cta;
}
function renderFunnel(){
  if(fnMode==="dps"){
    var fuses=Math.floor(epics/9),cNew=(1-Math.pow(1-0.8025,fuses))*100,cOld=(1-Math.pow(1-0.4988,fuses))*100,imm=(1-Math.pow(1-0.0025,fuses))*100;
    fnCtrl.innerHTML='<div class="v5-srow"><span>'+(isRu?"Запас Epic-вещей (9 шт. = 1 слияние)":"Epic Stock in Storage (9 items = 1 fuse)")+'</span><strong>'+epics+(isRu?" шт. ("+fuses+" попыт.)":" items ("+fuses+" fuse"+(fuses>1?"s":"")+")")+'</strong></div><input id="v5-esl" type="range" min="9" max="54" step="9" value="'+epics+'">';
    document.getElementById("v5-esl").addEventListener("input",function(e){epics=parseInt(e.target.value,10);renderFunnel();});
    drawFunnel([
      {t:1,b:.84,l:(isRu?"Запас: "+epics+" Epic":"Raw Stock: "+epics+" Epics"),s:(isRu?fuses+" полных партий по 9 шт.":fuses+" complete 9-item Workshop batches")},
      {t:.84,b:.68,l:(isRu?"Шанс 1 слияния: 80.25%":"Single Fuse Odds: 80.25%"),s:(isRu?"v1.0.11: таблица v1.0.9 без изменений":"v1.0.11 · v1.0.9 table unchanged (80.00% Leg + 0.25% Imm)")},
      {t:.68,b:.50,l:(isRu?"Итоговый шанс Leg+: ":"Cumulative Leg+: ")+cNew.toFixed(2)+"%",s:(isRu?"Против "+cOld.toFixed(2)+"% до v1.0.8":"vs. "+cOld.toFixed(2)+"% pre-v1.0.8 (+"+(cNew-cOld).toFixed(1)+"%)")},
      {t:.50,b:.34,l:(isRu?"Шанс крита Immortal: ":"Immortal Crit Odds: ")+imm.toFixed(2)+"%",s:(isRu?"Прямой 0.25% крит за "+fuses+" попыт.":"Direct 0.25% crit across "+fuses+" fuse"+(fuses>1?"s":""))}
    ]);
    setGauge(cNew,cNew.toFixed(1)+"%",fuses+(isRu?" ПОПЫТ. · v1.0.11":" FUSES · v1.0.11"),isRu?"Шанс Legendary+ (v1.0.11)":"Cumulative Legendary+ Odds",
      '<div class="v5-dcard"><span>'+(isRu?"До v1.0.8":"Pre-v1.0.8")+'</span><strong>'+cOld.toFixed(1)+'%</strong></div><div class="v5-dcard"><span>'+(isRu?"Прирост с v1.0.9":"Gain since v1.0.9")+'</span><strong class="up">+'+(cNew-cOld).toFixed(1)+'%</strong></div>',
      D.funnel.dpsUrl,D.funnel.dpsCta);
  }else{
    var cl=(bosses.beira?10:0)+(bosses.garukhan?10:0)+(bosses.blackjaw?10:0),need=405-cl,pct=(cl/30)*100;
    fnCtrl.innerHTML='<div class="v5-bchecks">'
      +'<button type="button" class="v5-bchip'+(bosses.beira?" on":"")+'" data-bk="beira">'+(bosses.beira?"✓ ":"+ ")+(isRu?"Беира (+10% холод)":"Beira (+10% Cold)")+'</button>'
      +'<button type="button" class="v5-bchip'+(bosses.garukhan?" on":"")+'" data-bk="garukhan">'+(bosses.garukhan?"✓ ":"+ ")+(isRu?"Гарухан (+10% молния)":"Garukhan (+10% Light)")+'</button>'
      +'<button type="button" class="v5-bchip'+(bosses.blackjaw?" on":"")+'" data-bk="blackjaw">'+(bosses.blackjaw?"✓ ":"+ ")+(isRu?"Блэкджо (+10% огонь)":"Blackjaw (+10% Fire)")+'</button></div>';
    fnCtrl.querySelectorAll(".v5-bchip").forEach(function(b){b.addEventListener("click",function(){var k=b.getAttribute("data-bk");bosses[k]=!bosses[k];renderFunnel();});});
    drawFunnel([
      {t:1,b:.85,l:(isRu?"Цель эндгейма: 405% сумма":"Endgame Target: 405% Total Res"),s:(isRu?"3 стихии × (75% кап + 60% штраф)":"3 Elements × (75% Cap + 60% Cruel Penalty)")},
      {t:.85,b:.67,l:(isRu?"Получено в кампании: +":"Free Campaign Claimed: +")+cl+"%",s:(cl/10)+(isRu?" из 3 постоянных боссов актов 1–3":" of 3 Permanent Act 1–3 Bosses")},
      {t:.67,b:.52,l:(isRu?"Нужно добрать с вещей: ":"Remaining Gear Burden: ")+need+"%",s:(30-cl)+(isRu?"% ещё можно забрать бесплатно":"% still claimable free from campaign")},
      {t:.52,b:.36,l:(isRu?"Готовность к 75% капам":"75% Elemental Cap Readiness"),s:(isRu?"Синхронизируется с калькулятором резистов":"Synced directly into Resistance Calculator")}
    ]);
    setGauge(pct,"+"+cl+"%",(cl/10)+(isRu?" / 3 БОССА":" / 3 BOSSES"),isRu?"Бесплатные резисты кампании":"Free Campaign Resistance Audit",
      '<div class="v5-dcard"><span>'+(isRu?"Пропущено":"Missing Free")+'</span><strong>'+(30-cl)+'%</strong></div><div class="v5-dcard"><span>'+(isRu?"С вещей":"Gear Needed")+'</span><strong class="up">'+need+'%</strong></div>',
      D.funnel.poeUrl,D.funnel.poeCta);
  }
}
document.querySelectorAll("#v5-fntabs .v5-tab").forEach(function(b){
  b.addEventListener("click",function(){
    document.querySelectorAll("#v5-fntabs .v5-tab").forEach(function(x){x.classList.toggle("active",x===b);});
    fnMode=b.getAttribute("data-fn");renderFunnel();
  });
});
renderFunnel();
})();</script>""".replace("__PAYLOAD__", payload)

    return html + js
