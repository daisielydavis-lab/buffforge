#!/usr/bin/env python3
"""Build Silver Palace PC FPS Drops & Stutter Fix Guide (EN + RU).

Grounded in Dec 14–16, 2026 PC player hardware benchmark reports, official Elementa
Games PC requirements (115 GB SSD, GTX 1060 6 GB / RTX 3060), and Unreal Engine 5
optimization guides (games.gg, dtgre.com, windowsforum.com, silverpalacebuild.com).

Run: cd <repo root> && python3 scripts/build_silver_palace_guide.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import BASE, breadcrumb_jsonld, crumbs_html, page  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SRC_REQ = "https://www.silverpalacebuild.com/requirements"
SRC_GAMESGG = "https://games.gg/silver-palace/guides/best-silver-palace-pc-settings/"
SRC_DTGRE = "https://www.dtgre.com/2026/12/silver-palace-fps-drops-silvernia-cpu-bottleneck-stuttering-fix.html"
SRC_WINFORUM = "https://windowsforum.com/news/silver-palace-pc-settings-guide-windows-10-and-11-requirements-and-fps-tuning.456901/"

STYLE = """<style>
.spg-wrap{max-width:980px;margin:0 auto;padding:24px 20px 68px}
.spg-hero{background:#fff;border:1px solid #E2E8F0;border-top:3px solid #E11D48;border-radius:16px;padding:24px 26px;margin-bottom:22px;box-shadow:0 8px 24px rgba(15,23,42,.05)}
.spg-meta{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:12px;font-family:var(--mono);font-size:12px;font-weight:700}
.spg-pill{background:#FFF1F2;color:#BE123C;padding:4px 10px;border-radius:999px;border:1px solid rgba(225,29,72,.22)}
.spg-pill.date{background:#F3F6FA;color:#334155;border-color:#E2E8F0}
.spg-hero h1{margin:0 0 12px;font-size:clamp(1.75rem,3.1vw,2.35rem);line-height:1.15;color:#0F172A;letter-spacing:-.025em}
.spg-hero p.lede{margin:0 0 16px;font-size:16px;line-height:1.65;color:#334155}
.spg-hero-art{margin:0 0 16px;border-radius:12px;overflow:hidden;border:1px solid #E2E8F0;background:#0F172A}
.spg-hero-art img{display:block;width:100%;height:auto;max-height:340px;object-fit:cover;object-position:center 28%}
.spg-hero-cap{padding:8px 12px;font-size:12px;color:#64748B;background:#F8FAFC;border-top:1px solid #E2E8F0}
.spg-signals{display:flex;flex-wrap:wrap;gap:8px}
.spg-sig{font-size:13.5px;font-weight:600;color:#0F172A;background:#F8FAFC;border:1px solid #CBD5E1;padding:6px 12px;border-radius:9px;text-decoration:none}
.spg-sig:hover{border-color:#E11D48;color:#BE123C}
.spg-toc{background:#fff;border:1px solid #E2E8F0;border-radius:14px;padding:18px 22px;margin-bottom:24px}
.spg-toc h2{margin:0 0 10px;font-size:14px;text-transform:uppercase;letter-spacing:.05em;color:#64748B}
.spg-toc-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 18px}
.spg-toc a{font-size:15px;font-weight:600;color:#0F172A;text-decoration:none}
.spg-toc a:hover{color:#E11D48}
.spg-sec{background:#fff;border:1px solid #E2E8F0;border-radius:16px;padding:24px 26px;margin-bottom:20px;box-shadow:0 3px 12px rgba(15,23,42,.03)}
.spg-sec h2{margin:0 0 12px;font-size:21px;line-height:1.25;color:#0F172A;letter-spacing:-.02em}
.spg-sec h3{margin:18px 0 8px;font-size:17.5px;color:#0F172A}
.spg-sec p,.spg-sec li{font-size:15.5px;line-height:1.68;color:#334155}
.spg-sec a{color:#BE123C;font-weight:600}
.spg-callout{background:#FFF1F2;border:1px solid rgba(225,29,72,.22);border-left:4px solid #E11D48;border-radius:12px;padding:14px 16px;margin:14px 0;font-size:14.8px;line-height:1.6;color:#1E293B}
.spg-callout.teal{background:#F0FDFA;border-color:rgba(13,148,136,.28);border-left-color:#0D9488}
.spg-tbl-wrap{overflow-x:auto;margin:14px 0}
.spg-tbl{width:100%;border-collapse:collapse;font-size:14.2px}
.spg-tbl th,.spg-tbl td{padding:11px 12px;border-bottom:1px solid #E2E8F0;text-align:left;vertical-align:top}
.spg-tbl th{background:#F8FAFC;font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:#475569;font-weight:700}
.spg-badge{display:inline-block;padding:2px 8px;border-radius:999px;font-size:11.5px;font-weight:700;font-family:var(--mono);white-space:nowrap}
.spg-badge.cpu{background:#FEF3C7;color:#92400E}
.spg-badge.vram{background:#FFE4E6;color:#9F1239}
.spg-badge.shader{background:#E0F2FE;color:#075985}
.spg-badge.ok{background:#CCFBF1;color:#115E59}
.spg-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:14px 0}
.spg-card{background:#F8FAFC;border:1px solid #E2E8F0;border-left:4px solid #E11D48;border-radius:12px;padding:15px 17px}
.spg-card h3{margin:0 0 6px;font-size:16px}
.spg-card p{margin:0;font-size:14.5px;line-height:1.58}
.spg-chk-list{display:grid;gap:9px;margin:14px 0}
.spg-chk{display:flex;align-items:flex-start;gap:11px;padding:12px 14px;background:#F8FAFC;border:1px solid #E2E8F0;border-radius:11px;cursor:pointer;font-size:15px;color:#1E293B;transition:background .15s,border-color .15s}
.spg-chk input{width:18px;height:18px;accent-color:#0D9488;margin-top:2px;flex-shrink:0}
.spg-chk.done{background:#F0FDFA;border-color:rgba(13,148,136,.35);text-decoration:line-through;color:#64748B}
.spg-tools{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:14px}
.spg-tool-link{display:block;padding:16px 18px;background:#FFF1F2;border:1px solid rgba(225,29,72,.22);border-radius:12px;text-decoration:none;color:#0F172A}
.spg-tool-link:hover{border-color:#E11D48}
.spg-tool-link strong{display:block;font-size:16px;color:#BE123C;margin-bottom:4px}
.spg-tool-link span{font-size:14px;color:#334155}
.spg-faq details{border-top:1px solid #E2E8F0;padding:13px 0}
.spg-faq details:first-of-type{border-top:0}
.spg-faq summary{font-weight:700;font-size:16px;color:#0F172A;cursor:pointer}
.spg-faq p{margin:8px 0 0}
.spg-srcs{font-size:13.5px;color:#475569;line-height:1.6}
@media(max-width:740px){.spg-toc-grid,.spg-cards,.spg-tools{grid-template-columns:1fr}}
</style>"""

SCRIPT = """<script>
(function(){
  var K='bf_sp_fps_chk_v1', saved={};
  try{saved=JSON.parse(localStorage.getItem(K)||'{}');}catch(e){}
  document.querySelectorAll('[data-spc]').forEach(function(cb){
    var id=cb.getAttribute('data-spc');
    if(saved[id]){cb.checked=true;cb.parentElement.classList.add('done');}
    cb.addEventListener('change',function(){
      saved[id]=cb.checked; cb.parentElement.classList.toggle('done',cb.checked);
      try{localStorage.setItem(K,JSON.stringify(saved));}catch(e){}
    });
  });
})();
</script>"""


def build_en():
    canon = "/silver-palace/pc-fps-stutter-guide/"
    alt = {"en": canon, "ru": "/ru/silver-palace/pc-fps-stutter-guide/"}
    title = "Silver Palace PC FPS Drops & Stutter Fix: Benchmarks & Settings — BuffForge"
    desc = "Fix Silver Palace PC FPS drops, Silvernia city CPU stutter, flying mount frame dips (30–45 FPS), and post-patch shader hitches using real Dec 14–16 hardware reports."

    checks = [
        ("sp1", "Install Silver Palace on an NVMe or SATA SSD with at least 115 GB free (the PC launcher flags HDD installs and city streaming stalls on spinning drives)."),
        ("sp2", "Wait for title-screen shader compilation to finish 100% after launch, every GPU driver update, or any client patch before entering Silvernia."),
        ("sp3", "Cap Frame Rate to 60 FPS (or 90/120 on 8-core+ CPUs) instead of Unlimited so Silvernia crowd & asset streaming does not pin your CPU at 100%."),
        ("sp4", "Turn Ray Tracing Off and drop Shadows, Volumetric Fog, Global Illumination, and Reflections to Medium/Low — wet Silvernia streets double reflection cost."),
        ("sp5", "Enable DLSS Quality/Balanced (RTX) or FSR / UE5 TSR (Radeon/GTX). Keep Frame Generation Off unless your base framerate is already a steady 60+ FPS."),
        ("sp6", "Use Fullscreen (Borderless Fullscreen is missing in the 1.0 launch build) and restart or toggle display mode if frame pacing degrades after heavy Alt+Tabbing."),
    ]
    chk_html = "".join(
        f'<label class="spg-chk"><input type="checkbox" data-spc="{k}"><span>{txt}</span></label>'
        for k, txt in checks
    )

    body = (
        f'{STYLE}<main id="main" class="spg-wrap">'
        + crumbs_html("en", [("Silver Palace", "/silver-palace/"), ("PC FPS & Stutter Guide", None)])
        + '<section class="spg-hero">'
        + '<div class="spg-meta"><span class="spg-pill">PC PERFORMANCE · LAUNCH 1.0</span><span class="spg-pill date">Verified Dec 16, 2026 · Real Hardware Reports</span></div>'
        + '<h1>Silver Palace PC FPS Drops &amp; Stutter Fix: Real Benchmarks &amp; Best Settings</h1>'
        + '<p class="lede"><strong>Silver Palace runs smoothly indoors and stutters in Silvernia&rsquo;s open streets</strong> — even on high-end rigs. Dec 14&ndash;16 launch reports show four specific bottlenecks: 100% CPU spikes on 6-core processors, 30&ndash;45 FPS drops while flying on the Silverium Pegasus mount, post-patch Unreal Engine 5 shader rebuilds, and a missing Borderless Fullscreen option. Here is what players actually measured and which settings fix each issue without gutting character visuals.</p>'
        + '<figure class="spg-hero-art"><img src="/assets/silver-palace/keyart-launch.webp" alt="Silver Palace 1.0 official launch artwork in Silvernia" width="1920" height="1080" loading="eager"><figcaption class="spg-hero-cap">Official Silver Palace 1.0 launch artwork &copy; Elementa Games. Open-world Silvernia exploration mixes rain reflections, dense NPC crowds, and aerial mount streaming.</figcaption></figure>'
        + '<div class="spg-signals">'
        + '<a class="spg-sig" href="/silver-palace/pity-calculator/">Gacha &amp; Pity Calculator &rarr;</a>'
        + '<a class="spg-sig" href="/silver-palace/safe-codes/">All 36 Safe Codes Finder &rarr;</a>'
        + '<a class="spg-sig" href="/silver-palace/">Silver Palace Hub &rarr;</a>'
        + '</div></section>'

        + '<nav class="spg-toc"><h2>In this guide</h2><div class="spg-toc-grid">'
        + '<a href="#symptoms">1. Quick Symptom-to-Fix Table</a>'
        + '<a href="#benchmarks">2. Real PC Hardware Benchmarks (Dec 14&ndash;15)</a>'
        + '<a href="#settings">3. Best Settings by GPU &amp; VRAM Tier</a>'
        + '<a href="#upscaling">4. DLSS, FSR, Frame Gen &amp; Shader Cache</a>'
        + '<a href="#checklist">5. 6-Step Stutter Fix Checklist</a>'
        + '<a href="#faq">6. PC Performance FAQ</a>'
        + '</div></nav>'

        + '<section class="spg-sec" id="symptoms"><h2>1. Quick Symptom-to-Fix Diagnostic Table</h2>'
        + '<p>Match what happens on your screen to the underlying Unreal Engine 5 bottleneck reported on the 1.0 launch build:</p>'
        + '<div class="spg-tbl-wrap"><table class="spg-tbl"><thead><tr><th>What You See In-Game</th><th>Root Cause</th><th>Fastest Fix</th></tr></thead><tbody>'
        + '<tr><td><strong>Smooth indoors, micro-stutters in Silvernia streets</strong></td><td><span class="spg-badge cpu">CPU 100%</span> Crowd &amp; UE5 city streaming saturates 6-core CPUs.</td><td>Drop <strong>Crowd Density</strong> &amp; <strong>Scene Detail</strong> to Medium/Low; cap FPS at <strong>60</strong> instead of Unlimited.</td></tr>'
        + '<tr><td><strong>50&ndash;60 FPS on foot, 30&ndash;45 FPS while flying on mount</strong></td><td><span class="spg-badge vram">VRAM / Streaming</span> Aerial view loads multiple city blocks &amp; wet reflections at once.</td><td>Set <strong>Textures</strong> to Medium on 6 GB GPUs, <strong>Volumetric Fog</strong> &amp; <strong>Reflections</strong> Low/Medium, use DLSS/FSR Balanced.</td></tr>'
        + '<tr><td><strong>Sudden stutter right after a driver update or game patch</strong></td><td><span class="spg-badge shader">Shader Cache</span> Stale or incomplete UE5 PSO shader compilation.</td><td>Wait on the title screen until shader pre-compilation hits 100%; clear GPU shader cache if hitches persist.</td></tr>'
        + '<tr><td><strong>High FPS (140+) yet sluggish camera / Alt+Tab hitches</strong></td><td><span class="spg-badge cpu">Display / Frame Gen</span> No Borderless Fullscreen mode (Fullscreen or Windowed only) + Frame Gen queue delay.</td><td>Disable <strong>Frame Generation</strong> while testing; toggle Fullscreen/Windowed or restart client after heavy Alt+Tabbing.</td></tr>'
        + '<tr><td><strong>Audio desync during pre-rendered cutscenes</strong></td><td><span class="spg-badge shader">Decode / Streaming</span> Frame-time spikes at 4K Unlimited FPS or slow storage read.</td><td>Cap FPS to <strong>60&ndash;120</strong> during story chapters and verify install is on an SSD (115 GB required).</td></tr>'
        + '<tr><td><strong>Cannot see FPS anywhere in Settings</strong></td><td><span class="spg-badge ok">No Built-In Counter</span> Launch client has no native FPS overlay.</td><td>Press <strong>Alt + R</strong> (NVIDIA Overlay), <strong>Ctrl + Shift + O</strong> (AMD Adrenalin), or run MSI Afterburner / RTSS.</td></tr>'
        + '</tbody></table></div></section>'

        + '<section class="spg-sec" id="benchmarks"><h2>2. Real PC Hardware Benchmarks (Dec 14&ndash;15 Launch Reports)</h2>'
        + '<p>Instead of generic guesswork, these are actual launch-window PC configurations and measured frame rates reported across December 14&ndash;15, 2026:</p>'
        + '<div class="spg-tbl-wrap"><table class="spg-tbl"><thead><tr><th>Hardware Rig</th><th>Observed Performance</th><th>Primary Bottleneck &amp; Fix</th></tr></thead><tbody>'
        + '<tr><td><strong>RTX 4090 + Ryzen 9 7950X + 64 GB RAM</strong> (4K)</td><td>Hits <strong>~140 FPS peak</strong>, yet suffers constant frame-time spikes and audio desync in pre-rendered cutscenes.</td><td>Uncapped 4K streaming + lack of Borderless Fullscreen. Cap at <strong>120 FPS</strong>, keep Ray Tracing Off, and avoid Alt+Tabbing in Fullscreen.</td></tr>'
        + '<tr><td><strong>RX 9070 XT + Intel i5-12500</strong> (1440p Max)</td><td><strong>70&ndash;90 FPS</strong> with FSR Super High Quality; <strong>150&ndash;190 FPS</strong> with FSR Frame Gen (noticeable input delay).</td><td>Older 6-core/12-thread CPU hits <strong>100% utilization</strong> in dense Silvernia streets. Drop Crowd Density/Shadows to Medium and turn Frame Gen Off for parry combat.</td></tr>'
        + '<tr><td><strong>RTX 3060 6 GB Laptop + i5-11400H + 16 GB RAM</strong> (1080p Max)</td><td><strong>50&ndash;60 FPS</strong> on the ground, drops to <strong>30&ndash;45 FPS</strong> while flying on the mount.</td><td>6 GB VRAM + laptop thermal/CPU limit during aerial streaming. Drop Textures to Medium and Fog/Reflections to Low/Medium with DLSS Balanced.</td></tr>'
        + '<tr><td><strong>RX 6600 + Ryzen 5 5500</strong> (1080p 120Hz)</td><td>Steady <strong>~60 FPS</strong> once <strong>FSR</strong> is enabled.</td><td>Baseline 8 GB GPU sweet spot at 1080p. Keep 60 FPS cap, Shadows/GI Medium, RT Off for consistent frame times.</td></tr>'
        + '<tr><td><strong>RTX 3070</strong> (1440p DLSS Quality + Frame Gen)</td><td>Smooth at initial launch, then began stuttering immediately after a <strong>GPU driver update + game patch</strong>.</td><td>Invalidated UE5 shader cache. Let title-screen shader compilation complete 100% and disable Frame Gen during the first 10 minutes in Silvernia.</td></tr>'
        + '</tbody></table></div>'
        + '<div class="spg-callout"><strong>Key takeaway from the 4090 &amp; RX 9070 XT reports:</strong> Throwing a faster GPU at Silver Palace does not eliminate city traversal stutters if your CPU hits 100% or if Unlimited FPS lets frame times swing wildly between 45 and 140 FPS. Locking a stable frame cap fixes perceived smoothness faster than dropping resolution alone.</div>'
        + '</section>'

        + '<section class="spg-sec" id="settings"><h2>3. Best PC Settings by GPU &amp; VRAM Tier (Keep Character Detail High)</h2>'
        + f'<p>Elementa&rsquo;s official PC specs (<a href="{SRC_REQ}" target="_blank" rel="noopener noreferrer">Silver Palace Requirements</a>) list <strong>115 GB SSD storage</strong>, <strong>12 GB RAM / GTX 1060 6 GB / RX 580 8 GB</strong> minimum, and <strong>16 GB RAM / RTX 3060 / RX 6600 XT (8 GB VRAM)</strong> recommended. Cross-checking <a href="{SRC_GAMESGG}" target="_blank" rel="noopener noreferrer">PC settings benchmarks</a> and <a href="{SRC_DTGRE}" target="_blank" rel="noopener noreferrer">Silvernia CPU/GPU tests</a>, these three presets give the cleanest frame times:</p>'
        + '<div class="spg-tbl-wrap"><table class="spg-tbl"><thead><tr><th>Setting</th><th>6 GB VRAM / Min (1080p)</th><th>8 GB VRAM / Rec (1080p&ndash;1440p)</th><th>12 GB+ High-End (1440p&ndash;4K)</th></tr></thead><tbody>'
        + '<tr><td><strong>Display Mode</strong></td><td>Fullscreen</td><td>Fullscreen</td><td>Fullscreen (no Borderless in 1.0)</td></tr>'
        + '<tr><td><strong>FPS Cap</strong></td><td>60 FPS</td><td>60 or 90 FPS</td><td>120 FPS (avoid Unlimited)</td></tr>'
        + '<tr><td><strong>Upscaling</strong></td><td>FSR / TSR Balanced</td><td>DLSS / FSR Quality</td><td>DLSS / FSR Quality</td></tr>'
        + '<tr><td><strong>Frame Generation</strong></td><td>Off</td><td>Off (only if base &ge; 60 FPS)</td><td>Optional (Off if parrying feels floaty)</td></tr>'
        + '<tr><td><strong>Ray Tracing</strong></td><td>Off</td><td>Off</td><td>Off (major city hitch source)</td></tr>'
        + '<tr><td><strong>Textures</strong></td><td>Medium</td><td>High (8 GB+ VRAM)</td><td>High / Ultra</td></tr>'
        + '<tr><td><strong>Shadows &amp; Global Illumination</strong></td><td>Low / Medium</td><td>Medium</td><td>Medium / High</td></tr>'
        + '<tr><td><strong>Reflections &amp; Volumetric Fog</strong></td><td>Low</td><td>Medium / Low</td><td>Medium (rain streets hit hard)</td></tr>'
        + '<tr><td><strong>Crowd Density / Scene Detail</strong></td><td>Low</td><td>Medium</td><td>Medium (on 6-core) / High (8-core+)</td></tr>'
        + '<tr><td><strong>Character Detail</strong></td><td>High</td><td>High</td><td>High (low GPU cost, keeps faces sharp)</td></tr>'
        + '<tr><td><strong>Motion Blur</strong></td><td>Off</td><td>Off</td><td>Off</td></tr>'
        + '</tbody></table></div></section>'

        + '<section class="spg-sec" id="upscaling"><h2>4. DLSS, FSR, Frame Generation &amp; Shader Cache Rules</h2>'
        + '<div class="spg-cards">'
        + '<div class="spg-card"><h3>DLSS vs. FSR vs. UE5 TSR</h3><p>Use <strong>DLSS Quality</strong> on RTX cards (Balanced at 4K or on 6 GB laptops). On Radeon or older GTX 10-series cards, <strong>FSR</strong> delivers a reliable ~60 FPS baseline (as confirmed on RX 6600 + R5 5500), while <strong>UE5 TSR</strong> is a clean fallback if FSR shimmers on thin rain-soaked railings.</p></div>'
        + '<div class="spg-card"><h3>When Frame Generation Hurts</h3><p>Players on RX 9070 XT and RTX 3070 both noticed that Frame Generation can jump counters to 150&ndash;190 FPS while introducing <strong>perceptible input delay</strong> or post-combat micro-stutter. Only toggle Frame Gen on when your native/upscaled base framerate already holds <strong>60+ FPS</strong>, and turn it off first when diagnosing stutters.</p></div>'
        + '<div class="spg-card"><h3>115 GB SSD &amp; Shader Pre-Compilation</h3><p>Silver Palace requires <strong>115 GB on an SSD</strong> (and warns explicitly if you pick an HDD). After any NVIDIA/AMD driver update or Elementa hotfix, stay on the title screen until shader compilation reaches 100%, then expect 5&ndash;10 minutes of mild traversal caching in Silvernia before frame times flatten out.</p></div>'
        + '<div class="spg-card"><h3>No Borderless Mode &amp; Alt+Tab</h3><p>The 1.0 PC menu only exposes <strong>Fullscreen</strong> and <strong>Windowed</strong>. Rapidly Alt+Tabbing out of Fullscreen can lock UE5 into choppy frame pacing or cause cutscene audio drift. If frame times suddenly degrade mid-session, toggle Windowed &rarr; Fullscreen once or relaunch the client.</p></div>'
        + '</div></section>'

        + '<section class="spg-sec" id="checklist"><h2>5. 6-Step PC Stutter Fix Checklist (Saves Locally)</h2>'
        + '<p>Work through these steps in order — progress saves automatically in your browser:</p>'
        + f'<div class="spg-chk-list">{chk_html}</div>'
        + '<div class="spg-tools">'
        + '<a class="spg-tool-link" href="/silver-palace/pity-calculator/"><strong>Silver Palace Gacha &amp; Pity Calculator &rarr;</strong><span>Plan your 100-pull Character &amp; 80-pull Motive hard pity across all 5 launch banners.</span></a>'
        + '<a class="spg-tool-link" href="/silver-palace/safe-codes/"><strong>All 36 Safe Codes Finder &rarr;</strong><span>Search every Challenger&rsquo;s Lockbox, Sewer, Quest, and Note code by district.</span></a>'
        + '</div></section>'

        + '<section class="spg-sec ag-faq spg-faq" id="faq"><h2>6. Silver Palace PC Performance FAQ</h2>'
        + '<details open><summary>Why does Silver Palace lag in Silvernia streets even on an RTX 4090 or RX 9070 XT?</summary><p>Open-world Silvernia combines Unreal Engine 5 city asset streaming, wet rain reflections, and dense NPC crowds, which frequently bottlenecks 6-core CPUs at 100% utilization or causes frame-time spikes when FPS is left Unlimited. Capping FPS at 60&ndash;120 and lowering Crowd Density, Shadows, and Reflections to Medium stabilizes frame pacing far more effectively than lowering resolution.</p></details>'
        + '<details><summary>Why does my FPS drop from 60 to 30&ndash;45 when flying on the mount?</summary><p>Flying on the Silverium Pegasus forces the engine to stream multiple Silvernia districts simultaneously from the air. On 6 GB VRAM GPUs (such as an RTX 3060 Laptop), dropping Textures to Medium, Reflections/Volumetric Fog to Low, and enabling DLSS or FSR Balanced prevents VRAM spillover.</p></details>'
        + '<details><summary>Does Silver Palace have Borderless Fullscreen or a built-in FPS counter?</summary><p>Not in the 1.0 launch build. Display Settings only offer Fullscreen and Windowed, and there is no native FPS readout. Use NVIDIA Overlay (<code>Alt + R</code>), AMD Adrenalin (<code>Ctrl + Shift + O</code>), or MSI Afterburner / RivaTuner to monitor frame times.</p></details>'
        + '<details><summary>Why did my game start stuttering after a GPU driver update or patch?</summary><p>Driver updates and client patches invalidate Unreal Engine 5&rsquo;s compiled shader cache. Wait for the title-screen shader compilation bar to finish 100%, disable Frame Generation temporarily if you use it, and give the client one short traversal pass through Silvernia to rebuild cached PSOs.</p></details>'
        + '</section>'

        + '<section class="spg-sec"><h2>Sources &amp; Verification</h2>'
        + '<p class="spg-srcs">Checked December 16, 2026 against Dec 14&ndash;15 PC player hardware benchmark reports (RTX 4090, RX 9070 XT, RTX 3070, RTX 3060 6 GB Laptop, RX 6600), '
        + f'<a href="{SRC_REQ}" target="_blank" rel="noopener noreferrer">Official Elementa PC Requirements (115 GB SSD)</a>, '
        + f'<a href="{SRC_GAMESGG}" target="_blank" rel="noopener noreferrer">GAMES.GG Best PC Settings</a>, '
        + f'<a href="{SRC_DTGRE}" target="_blank" rel="noopener noreferrer">DTGRE Silvernia CPU/GPU Stutter Analysis</a>, and '
        + f'<a href="{SRC_WINFORUM}" target="_blank" rel="noopener noreferrer">WindowsForum PC Tuning Guide</a>.</p></section></main>'
    )

    jl = [
        breadcrumb_jsonld("en", [("Home", "/"), ("Silver Palace", "/silver-palace/"), ("PC FPS & Stutter Guide", canon)]),
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": title,
            "description": desc,
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
            "author": {"@type": "Organization", "name": "BuffForge"},
            "mainEntityOfPage": BASE + canon,
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": "Why does Silver Palace lag in Silvernia streets even on an RTX 4090 or RX 9070 XT?",
                    "acceptedAnswer": {"@type": "Answer", "text": "Open-world Silvernia combines UE5 city asset streaming, wet rain reflections, and dense NPC crowds, which bottlenecks 6-core CPUs at 100% or causes frame-time spikes when FPS is Unlimited. Capping FPS at 60-120 and lowering Crowd Density, Shadows, and Reflections to Medium stabilizes frame pacing."},
                },
                {
                    "@type": "Question",
                    "name": "Why does my FPS drop from 60 to 30-45 when flying on the mount?",
                    "acceptedAnswer": {"@type": "Answer", "text": "Aerial mount traversal streams multiple city districts simultaneously. On 6 GB VRAM GPUs like an RTX 3060 Laptop, setting Textures to Medium, Reflections and Volumetric Fog to Low, and enabling DLSS/FSR Balanced prevents VRAM spillover."},
                },
                {
                    "@type": "Question",
                    "name": "Does Silver Palace have Borderless Fullscreen or a built-in FPS counter?",
                    "acceptedAnswer": {"@type": "Answer", "text": "Not in the 1.0 launch build. Display settings only offer Fullscreen and Windowed, and there is no native FPS counter. Use Alt+R (NVIDIA), Ctrl+Shift+O (AMD), or MSI Afterburner."},
                },
                {
                    "@type": "Question",
                    "name": "Why did my game start stuttering after a GPU driver update or patch?",
                    "acceptedAnswer": {"@type": "Answer", "text": "Driver updates and patches invalidate the UE5 shader cache. Wait for title-screen shader compilation to finish 100% and temporarily disable Frame Generation while rebuilding cached shaders in Silvernia."},
                },
            ],
        },
    ]

    html_out = page("en", title, desc, canon, alt, body, jsonld=jl, games=("silver-palace",), tail=SCRIPT)
    out = os.path.join(ROOT, "silver-palace/pc-fps-stutter-guide/index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("wrote", os.path.relpath(out, ROOT))


def build_ru():
    canon = "/ru/silver-palace/pc-fps-stutter-guide/"
    alt = {"en": "/silver-palace/pc-fps-stutter-guide/", "ru": canon}
    title = "Silver Palace на ПК: как убрать фризы и падения FPS — настройки и тесты — BuffForge"
    desc = "Реальные тесты ПК в Silver Palace (14–16 дек 2026): почему падает FPS в Сильвернии и на летающем маунте (30–45 FPS), фризы после патча и оптимальные настройки графики."

    checks = [
        ("sp1", "Установите Silver Palace на NVMe или SATA SSD со свободными 115 ГБ (лаунчер предупреждает при выборе HDD, а подгрузка города на жёстком диске вызывает жёсткие фризы)."),
        ("sp2", "Дождитесь 100% компиляции шейдеров на титульном экране после первого запуска, каждого обновления драйвера GPU или патча клиента."),
        ("sp3", "Ограничьте FPS до 60 (или 90/120 на 8+ ядерных CPU) вместо «Без ограничений», чтобы улицы Сильвернии не нагружали процессор на 100%."),
        ("sp4", "Выключите трассировку лучей (Ray Tracing) и снизьте Тени, Объёмный туман, Глобальное освещение и Отражения до Средних/Низких — мокрые улицы сильно бьют по GPU."),
        ("sp5", "Включите DLSS Качество/Баланс (RTX) или FSR / UE5 TSR (Radeon/GTX). Держите Генерацию кадров выключенной, если базовый FPS ниже стабильных 60."),
        ("sp6", "Используйте Полноэкранный режим (режима «Окно без рамки» в версии 1.0 нет) и перезапускайте клиент или переключайте режим, если плавность упала после Alt+Tab."),
    ]
    chk_html = "".join(
        f'<label class="spg-chk"><input type="checkbox" data-spc="{k}"><span>{txt}</span></label>'
        for k, txt in checks
    )

    body = (
        f'{STYLE}<main id="main" class="spg-wrap">'
        + crumbs_html("ru", [("Silver Palace", "/ru/silver-palace/"), ("Гайд по FPS и фризам на ПК", None)])
        + '<section class="spg-hero">'
        + '<div class="spg-meta"><span class="spg-pill">ОПТИМИЗАЦИЯ ПК · РЕЛИЗ 1.0</span><span class="spg-pill date">Проверено 16 дек 2026 · Реальные тесты игроков</span></div>'
        + '<h1>Silver Palace: как убрать фризы и падения FPS на ПК (тесты и лучшие настройки)</h1>'
        + '<p class="lede"><strong>В помещениях Silver Palace идёт плавно, а на улицах Сильвернии начинаются фризы</strong> — даже на топовых сборках. Замеры игроков на старте (14&ndash;16 декабря) выявили четыре главных причины: загрузка 6-ядерных процессоров на 100%, просадки до 30&ndash;45 FPS при полёте на маунте, сброс кэша шейдеров Unreal Engine 5 после патчей и отсутствие режима «Окно без рамки». Ниже — реальные цифры по видеокартам и точные настройки без мыла на персонажах.</p>'
        + '<figure class="spg-hero-art"><img src="/assets/silver-palace/keyart-launch.webp" alt="Официальный арт запуска Silver Palace 1.0 в Сильвернии" width="1920" height="1080" loading="eager"><figcaption class="spg-hero-cap">Официальный арт Silver Palace 1.0 &copy; Elementa Games. В открытом городе одновременно работают дождевые отражения, толпы NPC и подгрузка кварталов с воздуха.</figcaption></figure>'
        + '<div class="spg-signals">'
        + '<a class="spg-sig" href="/ru/silver-palace/pity-calculator/">Калькулятор гаранта и круток &rarr;</a>'
        + '<a class="spg-sig" href="/ru/silver-palace/safe-codes/">Все 36 кодов сейфов &rarr;</a>'
        + '<a class="spg-sig" href="/ru/silver-palace/">Раздел Silver Palace &rarr;</a>'
        + '</div></section>'

        + '<nav class="spg-toc"><h2>Содержание гайда</h2><div class="spg-toc-grid">'
        + '<a href="#symptoms">1. Быстрая диагностика симптомов</a>'
        + '<a href="#benchmarks">2. Реальные тесты ПК (14&ndash;15 декабря)</a>'
        + '<a href="#settings">3. Лучшие настройки под объём VRAM</a>'
        + '<a href="#upscaling">4. DLSS, FSR, Frame Gen и кэш шейдеров</a>'
        + '<a href="#checklist">5. Чек-лист из 6 шагов</a>'
        + '<a href="#faq">6. Частые вопросы (FAQ)</a>'
        + '</div></nav>'

        + '<section class="spg-sec" id="symptoms"><h2>1. Быстрая таблица «Симптом &rarr; Причина &rarr; Решение»</h2>'
        + '<p>Сопоставьте то, что происходит на экране, с конкретным узким местом Unreal Engine 5 в релизной версии 1.0:</p>'
        + '<div class="spg-tbl-wrap"><table class="spg-tbl"><thead><tr><th>Что происходит в игре</th><th>Причина</th><th>Быстрое решение</th></tr></thead><tbody>'
        + '<tr><td><strong>Внутри зданий плавно, на улицах Сильвернии дёргает</strong></td><td><span class="spg-badge cpu">CPU 100%</span> Толпа NPC и подгрузка города упираются в 6-ядерный процессор.</td><td>Снизьте <strong>Плотность толпы</strong> и <strong>Детализацию сцен</strong> до Средних/Низких; поставьте лимит <strong>60 FPS</strong> вместо Без ограничений.</td></tr>'
        + '<tr><td><strong>50&ndash;60 FPS пешком, падает до 30&ndash;45 FPS в полёте на маунте</strong></td><td><span class="spg-badge vram">VRAM / Стриминг</span> Обзор с воздуха грузит сразу несколько кварталов и мокрые отражения.</td><td>На картах с 6 ГБ поставьте <strong>Текстуры</strong> на Средние, <strong>Туман</strong> и <strong>Отражения</strong> на Низкие/Средние, включите DLSS/FSR Баланс.</td></tr>'
        + '<tr><td><strong>Резкие фризы сразу после обновления драйвера или патча</strong></td><td><span class="spg-badge shader">Кэш шейдеров</span> Устаревший или несобранный кэш PSO Unreal Engine 5.</td><td>Дождитесь 100% компиляции на титульном экране; при затяжных статтерах очистите кэш шейдеров GPU.</td></tr>'
        + '<tr><td><strong>Высокий FPS (140+), но рваная камера или лаги после Alt+Tab</strong></td><td><span class="spg-badge cpu">Экран / Frame Gen</span> В игре нет «Окна без рамки» (только Полный экран / Окно) + задержка Frame Gen.</td><td>Отключите <strong>Генерацию кадров</strong> на время проверки; переключите Полный экран/Окно или перезапустите клиент после Alt+Tab.</td></tr>'
        + '<tr><td><strong>Рассинхрон звука в пререндеренных кат-сценах</strong></td><td><span class="spg-badge shader">Декодирование / Диск</span> Скачки времени кадра в 4K без лимита FPS или медленный диск.</td><td>Ограничьте FPS до <strong>60&ndash;120</strong> в сюжетных главах и проверьте, что игра стоит на SSD (нужно 115 ГБ).</td></tr>'
        + '<tr><td><strong>В настройках нет счётчика FPS</strong></td><td><span class="spg-badge ok">Нет встроенного оверлея</span> В клиенте 1.0 нет своего индикатора кадров.</td><td>Нажмите <strong>Alt + R</strong> (NVIDIA), <strong>Ctrl + Shift + O</strong> (AMD Adrenalin) или используйте MSI Afterburner / RTSS.</td></tr>'
        + '</tbody></table></div></section>'

        + '<section class="spg-sec" id="benchmarks"><h2>2. Реальные тесты ПК на старте (14&ndash;15 декабря 2026)</h2>'
        + '<p>Ниже собраны фактические замеры игроков на разных конфигурациях ПК в первые два дня после глобального релиза:</p>'
        + '<div class="spg-tbl-wrap"><table class="spg-tbl"><thead><tr><th>Конфигурация ПК</th><th>Реальный результат</th><th>Узкое место и что помогло</th></tr></thead><tbody>'
        + '<tr><td><strong>RTX 4090 + Ryzen 9 7950X + 64 ГБ ОЗУ</strong> (4K)</td><td>Пик <strong>~140 FPS</strong>, но постоянные микрофризы и рассинхрон звука в кат-сценах.</td><td>Разлоченный 4K-стриминг и отсутствие «Окна без рамки». Поставьте лимит <strong>120 FPS</strong>, выключите Ray Tracing и не сворачивайте игру через Alt+Tab.</td></tr>'
        + '<tr><td><strong>RX 9070 XT + Intel i5-12500</strong> (1440p Макс)</td><td><strong>70&ndash;90 FPS</strong> с FSR Super High Quality; <strong>150&ndash;190 FPS</strong> с FSR Frame Gen (заметный инпут-лаг).</td><td>6-ядерный i5-12500 упирается в <strong>100% загрузки</strong> в центре Сильвернии. Снизьте Толпу/Тени до Средних и отключите Frame Gen для парирований.</td></tr>'
        + '<tr><td><strong>RTX 3060 6 ГБ Ноутбук + i5-11400H + 16 ГБ</strong> (1080p Макс)</td><td><strong>50&ndash;60 FPS</strong> на земле, просадки до <strong>30&ndash;45 FPS</strong> в полёте на маунте.</td><td>Лимит 6 ГБ видеопамяти при обзоре сверху. Текстуры на Средние, Туман и Отражения на Низкие/Средние + DLSS Баланс.</td></tr>'
        + '<tr><td><strong>RX 6600 + Ryzen 5 5500</strong> (1080p 120 Гц)</td><td>Ровные <strong>~60 FPS</strong> при включённом <strong>FSR</strong>.</td><td>Оптимальный бюджетный ориентир для 1080p: лимит 60 FPS, Тени и GI на Средних, RT Выкл.</td></tr>'
        + '<tr><td><strong>RTX 3070</strong> (1440p DLSS Качество + Frame Gen)</td><td>Шла плавно на старте, но начала сильно фризить сразу после <strong>обновления драйвера + патча</strong>.</td><td>Сброшенный кэш шейдеров UE5. Дождитесь полной компиляции на титульном экране и временно отключите Frame Gen на 10 минут прогулки по городу.</td></tr>'
        + '</tbody></table></div>'
        + '<div class="spg-callout"><strong>Главный вывод по замерам RTX 4090 и RX 9070 XT:</strong> более мощная видеокарта сама по себе не убирает городские статтеры, если процессор забит на 100% или FPS скачет от 45 до 140 без ограничения. Жёсткий лимит кадров даёт более ровное время кадра, чем простое снижение разрешения.</div>'
        + '</section>'

        + '<section class="spg-sec" id="settings"><h2>3. Лучшие настройки графики под вашу видеокарту (без потери чёткости героев)</h2>'
        + f'<p>Официальные требования (<a href="{SRC_REQ}" target="_blank" rel="noopener noreferrer">Silver Palace Requirements</a>) запрашивают <strong>115 ГБ на SSD</strong>, минимум <strong>12 ГБ ОЗУ / GTX 1060 6 ГБ / RX 580 8 ГБ</strong> и рекомендуют <strong>16 ГБ ОЗУ / RTX 3060 / RX 6600 XT (8 ГБ VRAM)</strong>. По совокупности <a href="{SRC_GAMESGG}" target="_blank" rel="noopener noreferrer">тестов графики</a> и <a href="{SRC_DTGRE}" target="_blank" rel="noopener noreferrer">анализа нагрузки CPU/GPU</a> оптимальные пресеты выглядят так:</p>'
        + '<div class="spg-tbl-wrap"><table class="spg-tbl"><thead><tr><th>Параметр</th><th>6 ГБ VRAM / Мин (1080p)</th><th>8 ГБ VRAM / Реком (1080p&ndash;1440p)</th><th>12+ ГБ Топ (1440p&ndash;4K)</th></tr></thead><tbody>'
        + '<tr><td><strong>Режим экрана</strong></td><td>Полный экран</td><td>Полный экран</td><td>Полный экран (без рамки пока нет)</td></tr>'
        + '<tr><td><strong>Лимит FPS</strong></td><td>60 FPS</td><td>60 или 90 FPS</td><td>120 FPS (не Без ограничений)</td></tr>'
        + '<tr><td><strong>Апскейлинг</strong></td><td>FSR / TSR Баланс</td><td>DLSS / FSR Качество</td><td>DLSS / FSR Качество</td></tr>'
        + '<tr><td><strong>Генерация кадров (Frame Gen)</strong></td><td>Выкл</td><td>Выкл (только при базе &ge; 60 FPS)</td><td>По желанию (Выкл для парирования)</td></tr>'
        + '<tr><td><strong>Трассировка лучей (RT)</strong></td><td>Выкл</td><td>Выкл</td><td>Выкл (сильный источник фризов)</td></tr>'
        + '<tr><td><strong>Текстуры</strong></td><td>Средние</td><td>Высокие (от 8 ГБ VRAM)</td><td>Высокие / Ультра</td></tr>'
        + '<tr><td><strong>Тени и Глобальное освещение</strong></td><td>Низкие / Средние</td><td>Средние</td><td>Средние / Высокие</td></tr>'
        + '<tr><td><strong>Отражения и Объёмный туман</strong></td><td>Низкие</td><td>Средние / Низкие</td><td>Средние (дождь в городе тяжёлый)</td></tr>'
        + '<tr><td><strong>Плотность толпы / Детали сцен</strong></td><td>Низкие</td><td>Средние</td><td>Средние (6 ядер) / Высокие (8+ ядер)</td></tr>'
        + '<tr><td><strong>Детализация персонажей</strong></td><td>Высокие</td><td>Высокие</td><td>Высокие (почти не грузит GPU)</td></tr>'
        + '<tr><td><strong>Размытие в движении</strong></td><td>Выкл</td><td>Выкл</td><td>Выкл</td></tr>'
        + '</tbody></table></div></section>'

        + '<section class="spg-sec" id="upscaling"><h2>4. DLSS, FSR, Frame Generation и кэш шейдеров</h2>'
        + '<div class="spg-cards">'
        + '<div class="spg-card"><h3>DLSS против FSR и UE5 TSR</h3><p>На картах RTX включайте <strong>DLSS Качество</strong> (или Баланс в 4K / на 6 ГБ ноутбуках). На Radeon и старых GTX 10-й серии стабильные ~60 FPS даёт <strong>FSR</strong> (подтверждено на RX 6600 + R5 5500), а <strong>UE5 TSR</strong> хорошо выручает, если FSR рябит на мокрых перилах.</p></div>'
        + '<div class="spg-card"><h3>Когда Frame Gen только мешает</h3><p>На RX 9070 XT и RTX 3070 игроки отмечают, что генерация кадров поднимает счётчик до 150&ndash;190 FPS, но добавляет <strong>заметный инпут-лаг</strong> и подёргивания после боёв. Включайте её только при стабильной базе <strong>60+ FPS</strong> и выключайте первой при поиске фризов.</p></div>'
        + '<div class="spg-card"><h3>115 ГБ SSD и компиляция шейдеров</h3><p>Игре строго нужен <strong>SSD на 115 ГБ</strong> (при выборе HDD лаунчер выдаёт предупреждение). После каждого патча или обновления драйверов дождитесь 100% шкалы шейдеров на стартовом экране — первые 5&ndash;10 минут бега по Сильвернии затем окончательно выровняют фреймтайм.</p></div>'
        + '<div class="spg-card"><h3>Нет «Окна без рамки» и Alt+Tab</h3><p>В меню 1.0 доступны только <strong>Полный экран</strong> и <strong>Окно</strong>. Частый Alt+Tab из полноэкранного режима ломает плавность кадров или сдвигает звук в роликах. Если игра внезапно залагала посреди сессии — один раз переключите Окно &rarr; Полный экран или перезапустите клиент.</p></div>'
        + '</div></section>'

        + '<section class="spg-sec" id="checklist"><h2>5. Чек-лист из 6 шагов от фризов (сохраняется в браузере)</h2>'
        + '<p>Проходите пункты по порядку — отметки сохраняются локально:</p>'
        + f'<div class="spg-chk-list">{chk_html}</div>'
        + '<div class="spg-tools">'
        + '<a class="spg-tool-link" href="/ru/silver-palace/pity-calculator/"><strong>Калькулятор гаранта и круток &rarr;</strong><span>Точный расчёт 100/80 жёсткого гаранта и Кристаллов реактора для всех 5 баннеров.</span></a>'
        + '<a class="spg-tool-link" href="/ru/silver-palace/safe-codes/"><strong>Все 36 кодов сейфов Silver Palace &rarr;</strong><span>Фильтр по районам, канализации, квестам, загадкам и локальный трекер.</span></a>'
        + '</div></section>'

        + '<section class="spg-sec ag-faq spg-faq" id="faq"><h2>6. Частые вопросы о производительности на ПК</h2>'
        + '<details open><summary>Почему Silver Palace фризит в Сильвернии даже на RTX 4090 и RX 9070 XT?</summary><p>В открытом городе одновременно работают стриминг UE5, отражения на мокрой брусчатке и толпы NPC — это упирается в 6-ядерные процессоры (100% загрузки) или вызывает скачки времени кадра при разлоченном FPS. Лимит 60&ndash;120 FPS и снижение Плотности толпы, Теней и Отражений до Средних решают проблему лучше, чем снижение разрешения.</p></details>'
        + '<details><summary>Почему на земле 60 FPS, а в полёте на маунте падает до 30&ndash;45?</summary><p>В полёте на Silverium Pegasus движок одновременно подгружает сразу несколько кварталов сверху. На видеокартах с 6 ГБ VRAM (например, ноутбучной RTX 3060) поставьте Текстуры на Средние, Туман и Отражения на Низкие и включите DLSS/FSR Баланс.</p></details>'
        + '<details><summary>Есть ли в игре режим «Окно без рамки» и встроенный счётчик FPS?</summary><p>В релизной версии 1.0 их нет: доступны только Полный экран и Оконный режим. Для контроля FPS и фреймтайма используйте NVIDIA Overlay (<code>Alt + R</code>), AMD Adrenalin (<code>Ctrl + Shift + O</code>) или MSI Afterburner.</p></details>'
        + '<details><summary>Почему игра начала статтерить после обновления драйвера видеокарты или патча?</summary><p>Обновление драйвера или клиента сбрасывает скомпилированный кэш шейдеров UE5. Дождитесь окончания компиляции на титульном экране на 100% и временно выключите Генерацию кадров во время первой пробежки по Сильвернии.</p></details>'
        + '</section>'

        + '<section class="spg-sec"><h2>Источники и проверка данных</h2>'
        + '<p class="spg-srcs">Проверено 16 декабря 2026 года по реальным отчётам игроков на ПК (RTX 4090, RX 9070 XT, RTX 3070, RTX 3060 6 ГБ Ноутбук, RX 6600), '
        + f'<a href="{SRC_REQ}" target="_blank" rel="noopener noreferrer">официальным системным требованиям Elementa (115 ГБ SSD)</a>, '
        + f'<a href="{SRC_GAMESGG}" target="_blank" rel="noopener noreferrer">гайду настроек GAMES.GG</a>, '
        + f'<a href="{SRC_DTGRE}" target="_blank" rel="noopener noreferrer">разбору статтеров Сильвернии на DTGRE</a> и '
        + f'<a href="{SRC_WINFORUM}" target="_blank" rel="noopener noreferrer">руководству по оптимизации WindowsForum</a>.</p></section></main>'
    )

    jl = [
        breadcrumb_jsonld("ru", [("Главная", "/ru/"), ("Silver Palace", "/ru/silver-palace/"), ("Гайд по FPS и фризам на ПК", canon)]),
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": title,
            "description": desc,
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
            "author": {"@type": "Organization", "name": "BuffForge"},
            "mainEntityOfPage": BASE + canon,
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": "Почему Silver Palace фризит в Сильвернии даже на RTX 4090 и RX 9070 XT?",
                    "acceptedAnswer": {"@type": "Answer", "text": "В открытом городе одновременно работают стриминг UE5, отражения на мокрой брусчатке и толпы NPC — это упирается в 6-ядерные процессоры или вызывает скачки времени кадра при разлоченном FPS. Помогает лимит 60-120 FPS и снижение Плотности толпы, Теней и Отражений до Средних."},
                },
                {
                    "@type": "Question",
                    "name": "Почему на земле 60 FPS, а в полёте на маунте падает до 30-45?",
                    "acceptedAnswer": {"@type": "Answer", "text": "В полёте движок подгружает несколько кварталов сверху одновременно. На 6 ГБ видеокартах поставьте Текстуры на Средние, Туман и Отражения на Низкие и включите DLSS/FSR Баланс."},
                },
                {
                    "@type": "Question",
                    "name": "Есть ли в игре режим «Окно без рамки» и встроенный счётчик FPS?",
                    "acceptedAnswer": {"@type": "Answer", "text": "В версии 1.0 их нет: только Полный экран и Оконный режим. Для замера FPS используйте Alt+R (NVIDIA), Ctrl+Shift+O (AMD) или MSI Afterburner."},
                },
                {
                    "@type": "Question",
                    "name": "Почему игра начала статтерить после обновления драйвера видеокарты или патча?",
                    "acceptedAnswer": {"@type": "Answer", "text": "Обновление драйвера или клиента сбрасывает кэш шейдеров UE5. Дождитесь 100% компиляции на титульном экране и временно выключите Генерацию кадров."},
                },
            ],
        },
    ]

    html_out = page("ru", title, desc, canon, alt, body, jsonld=jl, games=("silver-palace",), tail=SCRIPT)
    out = os.path.join(ROOT, "ru/silver-palace/pc-fps-stutter-guide/index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("wrote", os.path.relpath(out, ROOT))


def main():
    build_en()
    build_ru()
    print("silver palace pc fps guide done")


if __name__ == "__main__":
    main()
