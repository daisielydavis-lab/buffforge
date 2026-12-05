#!/usr/bin/env python3
"""ROB RUN Restricted Servers Evergreen Guide + Interactive Eligibility Checker (EN + RU).

Run: cd <repo root> && python3 scripts/build_rob_restricted.py
First pilot guide under BuffForge's E-E-A-T & Evergreen Content Standard:
- Evergreen URL: /rob-run/restricted-servers/ & /ru/rob-run/restricted-servers/
- Answer-first hero + interactive Eligibility Checker directly below hero
- Strict separation of Official (Kefir Dec 1 update / Build 27059819 / Microsoft docs),
  Community reports (Steam & Reddit), and Unverified items
- Schema: Article + BreadcrumbList + FAQPage. The eligibility checker stays
  on the page; the guide is not marked up as a WebApplication or Offer.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import (BASE, breadcrumb_jsonld, crumbs_html, page)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _faq_jsonld(pairs):
    return {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in pairs
        ],
    }

STEAM_DEC1 = "https://store.steampowered.com/news/app/4262460/view/712293302073822080"
STEAM_DEC4 = "https://store.steampowered.com/news/app/4262460/view/1851095567578528"
STEAMDB_BUILD = "https://steamdb.info/patchnotes/27059819/"
KEFIR_HC = "https://kefirgames.helpshift.com/hc/en/14-rob-run/"
MS_TPM = "https://support.microsoft.com/en-us/windows/security/devicesecurity/enable-tpm-2-0-on-your-pc"
MS_SEC = "https://support.microsoft.com/en-us/windows/security/encryption/device-encryption-in-windows"
REDDIT_UPD = "https://www.reddit.com/r/robrun/comments/1ya4a2b/new_robrun_update/"
REDDIT_PREM = "https://www.reddit.com/r/robrun/comments/1ya5sym/see_you_in_the_premium_servers/"

STYLE = """<style>
.rr-wrap{max-width:960px;margin:0 auto;padding:24px 20px 68px}
.rr-hero{background:#fff;border:1px solid #E2E8F0;border-top:3px solid #E11D48;border-radius:16px;padding:26px 28px;margin-bottom:20px;box-shadow:0 6px 20px rgba(15,23,42,.05)}
.rr-meta{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:12px;font-family:var(--mono);font-size:12px;font-weight:700}
.rr-pill{background:#FFF1F2;color:#BE123C;padding:4px 10px;border-radius:999px;border:1px solid rgba(225,29,72,.22)}
.rr-pill.muted{background:#F3F6FA;color:#334155;border-color:#E2E8F0}
.rr-hero h1{margin:0 0 12px;font-size:clamp(1.75rem,3.1vw,2.35rem);line-height:1.15;color:#0F172A;letter-spacing:-.025em}
.rr-hero p{margin:0 0 12px;font-size:15.5px;line-height:1.65;color:#334155}
.rr-hero p:last-child{margin-bottom:0}

/* Eligibility Checker Widget */
.rr-chk-box{background:#fff;border:1.5px solid #CBD5E1;border-top:4px solid #E11D48;border-radius:16px;padding:22px 24px;margin-bottom:22px;box-shadow:0 10px 28px rgba(15,23,42,.06)}
.rr-chk-hd{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:16px}
.rr-chk-hd h2{margin:0;font-size:19px;color:#0F172A}
.rr-chk-hd span{font-family:var(--mono);font-size:12px;color:#64748B;background:#F3F6FA;padding:4px 9px;border-radius:6px}
.rr-chk-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px;align-items:start}
.rr-field{margin-bottom:14px}
.rr-field label{display:block;font-size:14px;font-weight:600;color:#1E293B;margin-bottom:6px}
.rr-field input[type="number"],.rr-field select{width:100%;border:1.5px solid #CBD5E1;border-radius:10px;padding:9px 12px;font-size:16px;font-family:inherit;color:#0F172A;background:#fff;outline:none}
.rr-field input:focus,.rr-field select:focus{border-color:#E11D48;box-shadow:0 0 0 3px rgba(225,29,72,.12)}
.rr-seg{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.rr-seg button{appearance:none;border:1.5px solid #CBD5E1;background:#F8FAFC;color:#334155;font-family:inherit;font-size:13.5px;font-weight:700;padding:9px 10px;border-radius:10px;cursor:pointer;text-align:left;line-height:1.35}
.rr-seg button.active{background:#FFF1F2;border-color:#E11D48;color:#BE123C}
.rr-row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.rr-res-panel{background:#F8FAFC;border:1px solid #E2E8F0;border-radius:14px;padding:18px}
.rr-status-banner{border-radius:10px;padding:12px 14px;margin-bottom:14px;font-weight:700;font-size:15px}
.rr-status-banner.pass{background:#F0FDFA;color:#0F766E;border:1px solid rgba(13,148,136,.3)}
.rr-status-banner.warn{background:#FFFBEB;color:#92400E;border:1px solid #FDE68A}
.rr-status-banner.fail{background:#FFF1F2;color:#BE123C;border:1px solid rgba(225,29,72,.28)}
.rr-prog-hd{display:flex;justify-content:space-between;font-size:13.5px;font-weight:600;color:#1E293B;margin-bottom:6px}
.rr-prog-track{height:10px;background:#E2E8F0;border-radius:999px;overflow:hidden;margin-bottom:6px}
.rr-prog-fill{height:100%;background:#E11D48;border-radius:999px;transition:width .25s ease,background .25s ease}
.rr-prog-note{font-size:13.5px;color:#475569;margin:0 0 14px}
.rr-checks{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:12px}
.rr-check-pill{background:#fff;border:1px solid #E2E8F0;border-radius:10px;padding:10px 12px}
.rr-check-pill small{display:block;font-size:12px;color:#64748B;margin-bottom:2px}
.rr-check-pill strong{font-size:14px;color:#0F172A}
.rr-check-pill.ok strong{color:#0F766E}
.rr-check-pill.bad strong{color:#BE123C}
.rr-check-pill.unk strong{color:#92400E}
.rr-disclaimer{font-size:13px;line-height:1.5;color:#64748B;margin:0}

/* Article sections */
.rr-sec{background:#fff;border:1px solid #E2E8F0;border-radius:16px;padding:24px 26px;margin-bottom:18px;box-shadow:0 2px 10px rgba(15,23,42,.03)}
.rr-sec h2{margin:0 0 12px;font-size:20.5px;line-height:1.25;color:#0F172A;letter-spacing:-.02em}
.rr-sec p,.rr-sec li{font-size:15.5px;line-height:1.68;color:#334155}
.rr-sec a{color:#BE123C;font-weight:600}
.rr-sec ol,.rr-sec ul{margin:10px 0 14px;padding-left:22px}
.rr-sec li{margin-bottom:6px}
.rr-tbl-wrap{overflow-x:auto;margin:14px 0}
.rr-tbl{width:100%;border-collapse:collapse;font-size:14.5px}
.rr-tbl th,.rr-tbl td{padding:11px 13px;border-bottom:1px solid #E2E8F0;text-align:left;vertical-align:top}
.rr-tbl th{background:#F8FAFC;font-size:12.5px;text-transform:uppercase;letter-spacing:.04em;color:#475569;font-weight:700}
.rr-callout{background:#FFFBEB;border:1px solid #FDE68A;border-radius:11px;padding:13px 16px;font-size:14.5px;line-height:1.58;color:#78350F;margin:12px 0}
.rr-note{background:#F8FAFC;border-left:3px solid #64748B;border-radius:8px;padding:12px 15px;font-size:14.5px;line-height:1.58;color:#334155;margin:12px 0}
.rr-faq details{border-top:1px solid #E2E8F0;padding:13px 0}
.rr-faq details:first-of-type{border-top:0}
.rr-faq summary{font-weight:700;font-size:16px;color:#0F172A;cursor:pointer}
.rr-faq p{margin:8px 0 0}
@media(max-width:780px){.rr-chk-grid,.rr-seg,.rr-row2,.rr-checks{grid-template-columns:1fr}}
</style>"""


def checker_js(lang):
    if lang == "en":
        s = {
            "pass": "Eligible based on your inputs",
            "warn": "Unverified PC security settings",
            "fail": "Requirements not met",
            "jt_lbl": "Jail time",
            "sp_lbl": "Total purchases",
            "jt_need": "{n} more jail years needed.",
            "jt_ok": "Meets the 500-year jail time threshold.",
            "sp_need": "${n} more in qualifying purchases needed.",
            "sp_ok": "Meets the $17.99 cumulative purchase threshold.",
            "ok": "Enabled",
            "bad": "Disabled (required)",
            "unk": "Not verified",
        }
    else:
        s = {
            "pass": "Условия выполнены (по вашим данным)",
            "warn": "Нужно проверить TPM 2.0 / Secure Boot",
            "fail": "Требования пока не выполнены",
            "jt_lbl": "Тюремный срок",
            "sp_lbl": "Сумма покупок",
            "jt_need": "Не хватает ещё {n} лет срока.",
            "jt_ok": "Порог в 500 лет срока выполнен.",
            "sp_need": "Не хватает ещё ${n} покупок в игре.",
            "sp_ok": "Порог в $17.99 покупок выполнен.",
            "ok": "Включено",
            "bad": "Отключено (обязательно)",
            "unk": "Не проверено",
        }
    return f"""<script>
(function(){{
  var S={s!r};
  var mode='jail';
  var fJail=document.getElementById('rr-jail'),fSpend=document.getElementById('rr-spend'),fTpm=document.getElementById('rr-tpm'),fSb=document.getElementById('rr-sb');
  function evalChk(){{
    var j=Math.max(0,parseFloat(fJail.value)||0);
    var sp=Math.max(0,parseFloat(fSpend.value)||0);
    var tpm=fTpm.value, sb=fSb.value;
    var primaryOk=false, pct=0, lbl='', valTxt='', note='';
    if(mode==='jail'){{
      primaryOk=(j>=500);
      pct=Math.min(100,Math.round((j/500)*100));
      lbl=S.jt_lbl;
      valTxt=Math.round(j)+' / 500';
      note=primaryOk?S.jt_ok:S.jt_need.replace('{{n}}',Math.ceil(500-j));
    }}else{{
      primaryOk=(sp>=17.99);
      pct=Math.min(100,Math.round((sp/17.99)*100));
      lbl=S.sp_lbl;
      valTxt='$'+sp.toFixed(2)+' / $17.99';
      note=primaryOk?S.sp_ok:S.sp_need.replace('{{n}}',(17.99-sp).toFixed(2));
    }}
    document.getElementById('rr-p-lbl').textContent=lbl;
    document.getElementById('rr-p-val').textContent=valTxt;
    var fill=document.getElementById('rr-p-fill');
    fill.style.width=pct+'%';
    fill.style.background=primaryOk?'#0D9488':'#E11D48';
    document.getElementById('rr-p-note').textContent=note;

    function setPill(id,st){{
      var el=document.getElementById(id),stEl=document.getElementById(id+'-v');
      el.className='rr-check-pill '+(st==='yes'?'ok':(st==='no'?'bad':'unk'));
      stEl.textContent=(st==='yes'?S.ok:(st==='no'?S.bad:S.unk));
    }}
    setPill('rr-out-tpm',tpm);
    setPill('rr-out-sb',sb);

    var banner=document.getElementById('rr-banner');
    if(primaryOk && tpm==='yes' && sb==='yes'){{
      banner.className='rr-status-banner pass'; banner.textContent=S.pass;
    }}else if(primaryOk && tpm!=='no' && sb!=='no'){{
      banner.className='rr-status-banner warn'; banner.textContent=S.warn;
    }}else{{
      banner.className='rr-status-banner fail'; banner.textContent=S.fail;
    }}
  }}
  document.querySelectorAll('#rr-mode button').forEach(function(b){{
    b.addEventListener('click',function(){{
      mode=b.getAttribute('data-m');
      document.querySelectorAll('#rr-mode button').forEach(function(x){{x.classList.toggle('active',x===b);}});
      evalChk();
    }});
  }});
  [fJail,fSpend,fTpm,fSb].forEach(function(el){{el.addEventListener('input',evalChk);el.addEventListener('change',evalChk);}});

  try{{
    var qp=new URLSearchParams(window.location.search);
    if(qp.get('m')==='spend'){{mode='spend';document.querySelectorAll('#rr-mode button').forEach(function(x){{x.classList.toggle('active',x.getAttribute('data-m')==='spend');}});}}
    if(qp.has('j')) fJail.value=qp.get('j');
    if(qp.has('s')) fSpend.value=qp.get('s');
    if(qp.has('tpm')) fTpm.value=qp.get('tpm');
    if(qp.has('sb')) fSb.value=qp.get('sb');
  }}catch(e){{}}
  var shBtn=document.getElementById('rr-share');
  if(shBtn){{shBtn.addEventListener('click',function(){{
    var q=new URLSearchParams({{m:mode,j:fJail.value,s:fSpend.value,tpm:fTpm.value,sb:fSb.value}});
    var u=window.location.origin+window.location.pathname+'?'+q.toString();
    try{{window.history.replaceState(null,'',u);}}catch(e){{}}
    if(navigator.clipboard&&navigator.clipboard.writeText){{navigator.clipboard.writeText(u).then(function(){{shBtn.textContent='✓ Link copied';setTimeout(function(){{shBtn.textContent='Copy shareable check link';}},1800);}});}}
  }});}}
  evalChk();
}})();
</script>"""


def build_en():
    canon = "/rob-run/restricted-servers/"
    alt = {"en": "/rob-run/restricted-servers/", "ru": "/ru/rob-run/restricted-servers/"}
    title = "ROB RUN Restricted Servers: Requirements & How to Join — BuffForge"
    desc = "Learn how to join ROB RUN restricted servers, check the 500-year jail time and $17.99 purchase requirements, and verify TPM 2.0 and Secure Boot."

    checker_html = (
        '<section class="rr-chk-box" id="checker">'
        '<div class="rr-chk-hd"><h2>ROB RUN Restricted Server Eligibility Checker</h2><span>Based on the December 1, 2026 update</span></div>'
        '<div class="rr-chk-grid"><div>'
        '<div class="rr-field"><label>Target server requirement</label>'
        '<div class="rr-seg" id="rr-mode">'
        '<button class="active" type="button" data-m="jail">500 years of accumulated jail time</button>'
        '<button type="button" data-m="spend">$17.99 in total in-game purchases</button>'
        '</div></div>'
        '<div class="rr-row2">'
        '<div class="rr-field"><label for="rr-jail">Your jail time (years)</label><input id="rr-jail" type="number" min="0" value="120"></div>'
        '<div class="rr-field"><label for="rr-spend">Total purchases (USD)</label><input id="rr-spend" type="number" min="0" step="0.01" value="0"></div>'
        '</div><div class="rr-row2">'
        '<div class="rr-field"><label for="rr-tpm">TPM 2.0</label><select id="rr-tpm"><option value="unk">Not checked</option><option value="yes">Enabled (2.0)</option><option value="no">Disabled / Not found</option></select></div>'
        '<div class="rr-field"><label for="rr-sb">Secure Boot</label><select id="rr-sb"><option value="unk">Not checked</option><option value="yes">On</option><option value="no">Off / Unsupported</option></select></div>'
        '</div></div>'
        '<div class="rr-res-panel">'
        '<div class="rr-status-banner fail" id="rr-banner">Requirements not met</div>'
        '<div class="rr-prog-hd"><span id="rr-p-lbl">Jail time</span><strong id="rr-p-val">120 / 500</strong></div>'
        '<div class="rr-prog-track"><div class="rr-prog-fill" id="rr-p-fill" style="width:24%"></div></div>'
        '<p class="rr-prog-note" id="rr-p-note">380 more jail years needed.</p>'
        '<div class="rr-checks">'
        '<div class="rr-check-pill unk" id="rr-out-tpm"><small>TPM 2.0</small><strong id="rr-out-tpm-v">Not verified</strong></div>'
        '<div class="rr-check-pill unk" id="rr-out-sb"><small>Secure Boot</small><strong id="rr-out-sb-v">Not verified</strong></div>'
        '</div>'
        '<button type="button" class="btn btn-secondary" id="rr-share" style="width:100%;margin-bottom:10px;padding:8px 12px;font-size:13.5px">Copy shareable check link</button><p class="rr-disclaimer">This checker uses self-reported information. It cannot inspect your Steam account, PC firmware or live server availability, and does not guarantee access.</p>'
        '</div></div></section>'
    )

    body = (
        f'{STYLE}<main id="main" class="rr-wrap">'
        + crumbs_html("en", [("ROB RUN", "/rob-run/"), ("Restricted Servers", None)])
        + '<section class="rr-hero">'
        + '<div class="rr-meta"><span class="rr-pill">EVERGREEN GUIDE</span><span class="rr-pill muted">Last reviewed: December 5, 2026</span><span class="rr-pill muted">Build 27059819</span></div>'
        + '<h1>How to Join Restricted Servers in ROB RUN: Jail Time, TPM and Secure Boot</h1>'
        + '<p>ROB RUN introduced restricted servers on December 1, 2026, as part of Kefir\'s ongoing efforts to combat cheating and ban evasion.</p>'
        + f'<p>Kefir\'s <a href="{STEAM_DEC4}" target="_blank" rel="noopener noreferrer">4 December 2026 update</a> calls them <strong>Seasoned servers</strong>.</p>'
        + '<p>Depending on the server, players need at least <strong>500 years of accumulated jail time</strong> or <strong>$17.99 in total in-game purchases</strong>. Both <strong>TPM 2.0</strong> and <strong>Secure Boot</strong> must also be enabled on your PC.</p>'
        + '<p>If you cannot join a restricted server, check its specific entry requirement before spending money or changing your Windows settings.</p>'
        + '</section>'
        + checker_html

        + '<section class="rr-sec" id="requirements"><h2>ROB RUN Restricted Server Requirements</h2>'
        + '<div class="rr-tbl-wrap"><table class="rr-tbl"><thead><tr><th>Requirement</th><th>Restricted servers</th></tr></thead><tbody>'
        + '<tr><td><strong>Accumulated jail time</strong></td><td>At least 500 years on applicable servers</td></tr>'
        + '<tr><td><strong>Total in-game purchases</strong></td><td>At least $17.99 on applicable servers</td></tr>'
        + '<tr><td><strong>TPM 2.0</strong></td><td>Enabled</td></tr>'
        + '<tr><td><strong>Secure Boot</strong></td><td>Enabled</td></tr>'
        + '<tr><td><strong>Matchmaking</strong></td><td>Separate from standard servers (including Looty Bay)</td></tr>'
        + '</tbody></table></div>'
        + '<div class="rr-callout">The jail time and purchase requirements depend on which server you select. Do not assume that every restricted server accepts both methods of entry. These conditions may change in future updates.</div>'
        + f'<p>Source: <a href="{STEAM_DEC1}" target="_blank" rel="noopener noreferrer">Kefir\'s December 1 update</a> (<a href="{STEAMDB_BUILD}" target="_blank" rel="noopener noreferrer">SteamDB Build 27059819</a>).</p>'
        + '</section>'

        + '<section class="rr-sec" id="what-are"><h2>What Are Restricted Servers in ROB RUN?</h2>'
        + '<p>Restricted servers are an additional anti-cheat measure designed to make it more difficult for banned players to create new accounts and immediately return to the same matchmaking pool.</p>'
        + '<p>They are sometimes called <em>premium servers</em> or <em>paid servers</em> by the ROB RUN community. However, these names can be misleading because some restricted servers use a progression-based entry requirement instead of a purchase requirement.</p>'
        + '<p>Restricted and standard servers have separate matchmaking pools, including in Looty Bay. Kefir has also confirmed that both server types continue to receive the same anti-cheat protections and updates.</p>'
        + '</section>'

        + '<section class="rr-sec" id="how-to-join"><h2>How to Join a Restricted Server in ROB RUN</h2>'
        + '<p>If you are currently playing on a standard server, you may need to return to the server selection screen. Kefir\'s official server-changing instructions describe the following process:</p>'
        + '<ol><li>Open the global map.</li><li>Select the <strong>Prison</strong> location.</li><li>Choose <strong>Surrender to Feds</strong>.</li><li>Follow the game\'s prompts to return to server selection.</li><li>Look for a restricted server and review its entry requirements.</li></ol>'
        + '<p>Before surrendering, check what will happen to your current equipment, property and cash. Do not assume that all server-specific possessions will transfer. See our <a href="/rob-run/wipe-planner/">ROB RUN Wipe Planner</a> for more information about progression and resets.</p>'
        + '<div class="rr-note"><strong>Verification note:</strong> The standard server-changing process is documented by Kefir. The exact restricted-server selection interface and transfer behavior still need independent in-game verification.</div>'
        + '</section>'

        + '<section class="rr-sec" id="jail-time"><h2>Do You Really Need 500 Years of Jail Time?</h2>'
        + '<p>The 500-year requirement refers to <strong>accumulated in-game jail time</strong>, not 500 hours of real-world gameplay.</p>'
        + '<p>Jail time is part of ROB RUN\'s progression system. Federal Raids convert accumulated assets into progression, and previously earned jail time carries over after a wipe. Players targeting a jail-time-restricted server should check their accumulated progression rather than their Steam playtime — you can also estimate your wipe sentences with our <a href="/rob-run/jail-time-authority-calculator/">ROB RUN Jail Time &amp; Authority Calculator</a>.</p>'
        + '<p>Kefir has introduced limits on how much jail time players can accumulate. However, the December 1 announcement does not provide a new formula for calculating the fastest route to 500 years. We recommend checking your current in-game values instead of relying on outdated farming estimates.</p>'
        + '</section>'

        + '<section class="rr-sec" id="purchases"><h2>Can You Join Restricted Servers by Paying $17.99?</h2>'
        + '<p>Some restricted servers use a minimum total purchase requirement of <strong>$17.99</strong>. This is described as cumulative in-game spending, rather than a newly announced monthly server subscription.</p>'
        + '<p>However, several details remain unclear:</p>'
        + '<ul><li>How purchases made in other currencies are calculated.</li><li>Whether every type of in-game purchase qualifies.</li><li>How quickly new purchases are reflected in server eligibility.</li></ul>'
        + '<p>One player in the Steam community discussion reported purchasing a €9.99 pass and expressed concern about the new entry requirements. If you have already purchased a battle pass or other in-game items, check your eligibility before making additional purchases.</p>'
        + '</section>'

        + '<section class="rr-sec" id="tpm"><h2>How to Check TPM 2.0 for ROB RUN</h2>'
        + '<p>You can check your TPM status in Windows without installing third-party software:</p>'
        + '<ol><li>Press <strong>Windows + R</strong>.</li><li>Enter <code>tpm.msc</code>.</li><li>Check whether the TPM is ready for use.</li><li>Find <strong>Specification Version</strong> and confirm that it shows <strong>2.0</strong>.</li></ol>'
        + f'<p>If Windows cannot detect a compatible TPM, it may be disabled in your motherboard firmware or unsupported by your hardware. Refer to <a href="{MS_TPM}" target="_blank" rel="noopener noreferrer">Microsoft\'s TPM 2.0 guide</a> and your motherboard manufacturer\'s instructions before changing firmware settings.</p>'
        + f'<p>Kefir\'s <a href="{STEAM_DEC4}" target="_blank" rel="noopener noreferrer">4 December 2026 update</a> added extended prompts upon entering Seasoned servers if the game identifies TPM 2.0 or Secure Boot errors.</p>'
        + '</section>'

        + '<section class="rr-sec" id="secure-boot"><h2>How to Check Secure Boot for ROB RUN</h2>'
        + '<p>To check whether Secure Boot is enabled:</p>'
        + '<ol><li>Press <strong>Windows + R</strong>.</li><li>Enter <code>msinfo32</code>.</li><li>Open <strong>System Summary</strong>.</li><li>Find <strong>Secure Boot State</strong>.</li><li>Confirm that it shows <strong>On</strong>.</li></ol>'
        + f'<div class="rr-callout">Do not clear your TPM or change your boot mode without understanding the consequences. If BitLocker or device encryption is enabled, make sure you have access to your recovery key before changing firmware settings (<a href="{MS_SEC}" target="_blank" rel="noopener noreferrer">Microsoft Device Encryption guide</a>).</div>'
        + '</section>'

        + '<section class="rr-sec" id="troubleshooting"><h2>Why Can\'t I Join a ROB RUN Restricted Server?</h2>'
        + '<div class="rr-tbl-wrap"><table class="rr-tbl"><thead><tr><th>Situation</th><th>What to check</th></tr></thead><tbody>'
        + '<tr><td>Less than 500 years of jail time</td><td>Whether the selected server requires jail time</td></tr>'
        + '<tr><td>Previous purchases below $17.99</td><td>Whether the selected server uses the purchase requirement</td></tr>'
        + '<tr><td>TPM 2.0 disabled</td><td>TPM status in Windows (<code>tpm.msc</code>)</td></tr>'
        + '<tr><td>Secure Boot disabled</td><td>Secure Boot State in System Information (<code>msinfo32</code>)</td></tr>'
        + '<tr><td>All published requirements appear satisfied</td><td>Restart the game, verify the selected server\'s requirements and contact support if necessary</td></tr>'
        + '<tr><td>Cannot connect to standard servers either</td><td>Check for maintenance or a wider connection problem</td></tr>'
        + '</tbody></table></div>'
        + '<p>Meeting the published access requirements does not guarantee that a server is currently available. For wider server problems, check <a href="/rob-run/server-status/">official ROB RUN server announcements</a>.</p>'
        + '</section>'

        + '<section class="rr-sec" id="cheaters"><h2>Are Restricted Servers Actually Better Against Cheaters?</h2>'
        + '<p>Community reactions have been mixed. Some players welcome the additional barriers to account creation, while others question the spending requirement, the time needed to reach 500 jail years and whether existing cheaters will still gain access.</p>'
        + f'<p>These concerns can be seen in the community discussions <a href="{REDDIT_UPD}" target="_blank" rel="noopener noreferrer">New RobRun Update!</a> and <a href="{REDDIT_PREM}" target="_blank" rel="noopener noreferrer">See you in the premium servers!</a>.</p>'
        + '<p>Restricted access may increase the cost and effort of ban evasion. However, it does not guarantee cheat-free gameplay. At the time of writing, there is not enough verified post-update data to determine how effective restricted servers are compared with standard servers.</p>'
        + '</section>'

        + '<section class="rr-sec rr-faq" id="faq"><h2>Frequently Asked Questions</h2>'
        + '<details open><summary>Are ROB RUN restricted servers free?</summary><p>Some restricted servers use a jail-time requirement rather than a spending requirement. Standard free-to-play servers also remain available.</p></details>'
        + '<details><summary>Can standard and restricted server players meet in Looty Bay?</summary><p>No. Kefir has confirmed that the two matchmaking pools remain separate, including in Looty Bay.</p></details>'
        + '<details><summary>Is $17.99 a monthly subscription?</summary><p>The official announcement describes cumulative in-game purchases, not a monthly subscription.</p></details>'
        + '<details><summary>Can I join without TPM 2.0 or Secure Boot?</summary><p>The published restricted-server requirements specify that both must be enabled.</p></details>'
        + '<details><summary>Can a VPN unlock restricted servers?</summary><p>A VPN does not satisfy account progression, purchase or hardware security requirements. Restricted servers are not a conventional geographical region lock.</p></details>'
        + '<details><summary>Can the entry requirements change?</summary><p>Yes. Kefir has stated that the requirements may be adjusted based on how the system performs.</p></details>'
        + '</section>'

        + '<section class="rr-sec" id="same-update"><h2>What else changed on December 1</h2>'
        + '<p>The same Steam post, published 1 December 2026 at 22:10 Beijing time (14:10 UTC), also describes two other changes. It does not change the seven-day Federal Raid, the keep-or-lose wipe list, or item sale prices.</p>'
        + '<ul><li><strong>City matchmaking.</strong> Kefir said matchmaking in the city now pairs players from servers even closer in wipe age. Rare weapons, vehicles, and settlement titles can still appear in the first minutes of a match.</li>'
        + '<li><strong>Red fuse.</strong> Kefir added a red fuse variant with enhanced protection. It is loot only, with a low drop chance. The notes publish no durability, drop rate, or sale price, so this site does not list one.</li></ul>'
        + '<p>This page does not treat that announcement, or a Steam player count, as a live server-status reading. For connection problems, use <a href="/rob-run/server-status/">official Steam announcements</a>.</p>'
        + '</section>'
        + '<section class="rr-sec" id="sources"><h2>Sources and Verification</h2>'
        + '<p>This guide is based on the December 1 ROB RUN update, official support documentation, Microsoft technical instructions and public player discussions:</p>'
        + f'<ul><li><a href="{STEAM_DEC4}" target="_blank" rel="noopener noreferrer">Official ROB RUN 4 December 2026 Update (Steam News)</a> — Seasoned servers; extended TPM 2.0 and Secure Boot prompts</li>'
        + f'<li><a href="{STEAM_DEC1}" target="_blank" rel="noopener noreferrer">Official ROB RUN December 1 Update (Steam News)</a></li>'
        + f'<li><a href="{STEAMDB_BUILD}" target="_blank" rel="noopener noreferrer">SteamDB — Build 27059819</a></li>'
        + f'<li><a href="{KEFIR_HC}" target="_blank" rel="noopener noreferrer">ROB RUN Official Help Center (Kefir)</a></li>'
        + f'<li><a href="{MS_TPM}" target="_blank" rel="noopener noreferrer">Microsoft — Enable TPM 2.0 on your PC</a></li>'
        + f'<li><a href="{MS_SEC}" target="_blank" rel="noopener noreferrer">Microsoft — Device Encryption in Windows</a></li></ul>'
        + '<p>Community reports are treated as individual player experiences, not independently verified results. BuffForge is an independent gaming tools and guides website and is not affiliated with Kefir.</p>'
        + '<p><strong>Update log — December 5, 2026:</strong> Official name Seasoned servers, and the 4 December extended prompts when the game identifies a TPM 2.0 or Secure Boot error.</p>'
        + '<p><strong>Update log — December 2, 2026:</strong> Initial evergreen guide and eligibility checker published following the December 1 restricted-server update.</p>'
        + '</section></main>'
    )

    jl = [
        breadcrumb_jsonld("en", [("Home", "/"), ("ROB RUN", "/rob-run/"), ("Restricted Servers", canon)]),
        {
            "@context": "https://schema.org", "@type": "Article",
            "headline": "How to Join Restricted Servers in ROB RUN: Jail Time, TPM and Secure Boot",
            "description": desc,
            "datePublished": "2026-12-02", "dateModified": "2026-12-05",
            "author": {"@type": "Organization", "name": "BuffForge Editorial Team", "url": BASE + "/about/"},
            "publisher": {"@type": "Organization", "name": "BuffForge", "url": BASE + "/"},
            "mainEntityOfPage": BASE + canon,
        },
        _faq_jsonld([
            ("Are ROB RUN restricted servers free?",
             "Some restricted servers use a jail-time requirement rather than a spending requirement. Standard free-to-play servers also remain available."),
            ("Can standard and restricted server players meet in Looty Bay?",
             "No. Kefir has confirmed that the two matchmaking pools remain separate, including in Looty Bay."),
            ("Is $17.99 a monthly subscription?",
             "The official announcement describes cumulative in-game purchases, not a monthly subscription."),
            ("Can I join without TPM 2.0 or Secure Boot?",
             "The published restricted-server requirements specify that both must be enabled."),
            ("Can a VPN unlock restricted servers?",
             "A VPN does not satisfy account progression, purchase or hardware security requirements. Restricted servers are not a conventional geographical region lock."),
            ("Can the entry requirements change?",
             "Yes. Kefir has stated that the requirements may be adjusted based on how the system performs."),
        ]),
    ]
    html_out = page("en", title, desc, canon, alt, body, jsonld=jl, games=("rob-run",), tail=checker_js("en"))
    out = os.path.join(ROOT, "rob-run/restricted-servers/index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("wrote", os.path.relpath(out, ROOT))


def build_ru():
    canon = "/ru/rob-run/restricted-servers/"
    alt = {"en": "/rob-run/restricted-servers/", "ru": "/ru/rob-run/restricted-servers/"}
    title = "Ограниченные серверы ROB RUN: требования и как зайти (500 лет, $17.99, TPM 2.0) — BuffForge"
    desc = "Как зайти на ограниченные серверы (Restricted Servers) в ROB RUN: проверьте требования по сроку 500 лет или покупкам от $17.99, а также статус TPM 2.0 и Secure Boot."

    checker_html = (
        '<section class="rr-chk-box" id="checker">'
        '<div class="rr-chk-hd"><h2>Проверка доступа к ограниченным серверам ROB RUN</h2><span>По обновлению от 1 декабря 2026</span></div>'
        '<div class="rr-chk-grid"><div>'
        '<div class="rr-field"><label>Требование выбранного сервера</label>'
        '<div class="rr-seg" id="rr-mode">'
        '<button class="active" type="button" data-m="jail">500 лет накопленного срока</button>'
        '<button type="button" data-m="spend">$17.99 суммарных покупок в игре</button>'
        '</div></div>'
        '<div class="rr-row2">'
        '<div class="rr-field"><label for="rr-jail">Ваш срок (лет)</label><input id="rr-jail" type="number" min="0" value="120"></div>'
        '<div class="rr-field"><label for="rr-spend">Сумма покупок (USD)</label><input id="rr-spend" type="number" min="0" step="0.01" value="0"></div>'
        '</div><div class="rr-row2">'
        '<div class="rr-field"><label for="rr-tpm">TPM 2.0</label><select id="rr-tpm"><option value="unk">Не проверено</option><option value="yes">Включён (2.0)</option><option value="no">Отключён / не найден</option></select></div>'
        '<div class="rr-field"><label for="rr-sb">Secure Boot</label><select id="rr-sb"><option value="unk">Не проверено</option><option value="yes">Включён (On)</option><option value="no">Отключён</option></select></div>'
        '</div></div>'
        '<div class="rr-res-panel">'
        '<div class="rr-status-banner fail" id="rr-banner">Требования пока не выполнены</div>'
        '<div class="rr-prog-hd"><span id="rr-p-lbl">Тюремный срок</span><strong id="rr-p-val">120 / 500</strong></div>'
        '<div class="rr-prog-track"><div class="rr-prog-fill" id="rr-p-fill" style="width:24%"></div></div>'
        '<p class="rr-prog-note" id="rr-p-note">Не хватает ещё 380 лет срока.</p>'
        '<div class="rr-checks">'
        '<div class="rr-check-pill unk" id="rr-out-tpm"><small>TPM 2.0</small><strong id="rr-out-tpm-v">Не проверено</strong></div>'
        '<div class="rr-check-pill unk" id="rr-out-sb"><small>Secure Boot</small><strong id="rr-out-sb-v">Не проверено</strong></div>'
        '</div>'
        '<button type="button" class="btn btn-secondary" id="rr-share" style="width:100%;margin-bottom:10px;padding:8px 12px;font-size:13.5px">Скопировать ссылку на проверку</button><p class="rr-disclaimer">Калькулятор работает по введённым вами данным. Он не подключается к Steam, не сканирует BIOS и не гарантирует доступ на сервер.</p>'
        '</div></div></section>'
    )

    body = (
        f'{STYLE}<main id="main" class="rr-wrap">'
        + crumbs_html("ru", [("ROB RUN", "/ru/rob-run/"), ("Ограниченные серверы", None)])
        + '<section class="rr-hero">'
        + '<div class="rr-meta"><span class="rr-pill">ПОСТОЯННЫЙ ГАЙД</span><span class="rr-pill muted">Проверено: 5 декабря 2026</span><span class="rr-pill muted">Build 27059819</span></div>'
        + '<h1>Как зайти на ограниченные серверы ROB RUN: срок 500 лет, TPM 2.0 и Secure Boot</h1>'
        + '<p>1 декабря 2026 года Kefir добавила в ROB RUN ограниченные серверы (Restricted Servers) для борьбы с читерами и массовым созданием новых аккаунтов.</p>'
        + f'<p>В <a href="{STEAM_DEC4}" target="_blank" rel="noopener noreferrer">обновлении от 4 декабря 2026</a> Kefir называет их серверами <strong>«Бывалых»</strong> (Seasoned servers).</p>'
        + '<p>В зависимости от сервера для входа требуется <strong>минимум 500 лет накопленного тюремного срока</strong> или <strong>минимум $17.99 суммарных покупок в игре</strong>. На ПК также обязательно должны быть включены <strong>TPM 2.0</strong> и <strong>Secure Boot</strong>.</p>'
        + '<p>Если вас не пускает на ограниченный сервер, проверьте точное условие выбранного сервера, прежде чем тратить деньги или менять настройки BIOS.</p>'
        + '</section>'
        + checker_html

        + '<section class="rr-sec" id="requirements"><h2>Требования ограниченных серверов ROB RUN</h2>'
        + '<div class="rr-tbl-wrap"><table class="rr-tbl"><thead><tr><th>Параметр</th><th>Условие для ограниченных серверов</th></tr></thead><tbody>'
        + '<tr><td><strong>Накопленный срок (Jail Time)</strong></td><td>От 500 лет на соответствующих серверах</td></tr>'
        + '<tr><td><strong>Суммарные покупки в игре</strong></td><td>От $17.99 на соответствующих серверах</td></tr>'
        + '<tr><td><strong>TPM 2.0</strong></td><td>Включён</td></tr>'
        + '<tr><td><strong>Secure Boot</strong></td><td>Включён</td></tr>'
        + '<tr><td><strong>Подбор игроков</strong></td><td>Изолирован от обычных серверов (включая Looty Bay)</td></tr>'
        + '</tbody></table></div>'
        + '<div class="rr-callout">Порог в 500 лет срока или $17.99 зависит от конкретного сервера — не считайте автоматически, что каждый ограниченный сервер принимает оба варианта сразу. Условия могут меняться в будущих патчах.</div>'
        + f'<p>Источник: <a href="{STEAM_DEC1}" target="_blank" rel="noopener noreferrer">официальный патчноут от 1 декабря</a> (<a href="{STEAMDB_BUILD}" target="_blank" rel="noopener noreferrer">SteamDB Build 27059819</a>).</p>'
        + '</section>'

        + '<section class="rr-sec" id="how-to-join"><h2>Как сменить сервер и зайти на Restricted Server</h2>'
        + '<p>Согласно официальной инструкции Kefir для смены сервера:</p>'
        + '<ol><li>Откройте глобальную карту.</li><li>Выберите локацию <strong>Тюрьма (Prison)</strong>.</li><li>Нажмите <strong>Сдаться федералам (Surrender to Feds)</strong>.</li><li>Следуйте подсказкам игры для возврата к списку серверов.</li><li>Выберите ограниченный сервер и проверьте его условия входа.</li></ol>'
        + '<p>Перед переходом проверьте, что сохраняется, а что сбрасывается, в нашем <a href="/ru/rob-run/wipe-planner/">Планировщике вайпа ROB RUN</a>, а накопленный срок — в <a href="/ru/rob-run/jail-time-authority-calculator/">Калькуляторе тюремного срока</a>.</p>'
        + '<div class="rr-note"><strong>Примечание о проверке:</strong> базовый процесс смены сервера подтверждён документацией Kefir; точный интерфейс списка ограниченных серверов и переноса вещей требует отдельной проверки в игре.</div>'
        + '</section>'

        + '<section class="rr-sec" id="tpm-sb"><h2>Как проверить TPM 2.0 и Secure Boot в Windows</h2>'
        + '<ol><li><strong>TPM 2.0:</strong> нажмите <code>Windows + R</code>, введите <code>tpm.msc</code> и убедитесь, что статус готов и <em>Specification Version</em> равна <strong>2.0</strong> (<a href="' + MS_TPM + '" target="_blank" rel="noopener noreferrer">инструкция Microsoft</a>).</li>'
        + '<li><strong>Secure Boot:</strong> нажмите <code>Windows + R</code>, введите <code>msinfo32</code>, откройте <em>Сведения о системе</em> и проверьте, что <em>Состояние безопасной загрузки</em> (Secure Boot State) равно <strong>Вкл. (On)</strong>.</li></ol>'
        + f'<div class="rr-callout">Не очищайте TPM и не меняйте режим загрузки, если у вас включён BitLocker, без сохранённого ключа восстановления (<a href="{MS_SEC}" target="_blank" rel="noopener noreferrer">справка Microsoft</a>).</div>'
        + f'<p>В <a href="{STEAM_DEC4}" target="_blank" rel="noopener noreferrer">том же обновлении от 4 декабря</a> добавлены расширенные подсказки при входе на серверы «Бывалых», если игра распознает ошибку TPM 2.0 или Secure Boot.</p>'
        + '</section>'

        + '<section class="rr-sec rr-faq" id="faq"><h2>Частые вопросы</h2>'
        + '<details open><summary>Ограниченные серверы платные?</summary><p>Часть серверов требует 500 лет игрового срока без доната, а обычные бесплатные серверы также остаются доступными.</p></details>'
        + '<details><summary>$17.99 — это ежемесячная подписка?</summary><p>Нет, в официальном объявлении указаны суммарные внутриигровые покупки, а не ежемесячная подписка.</p></details>'
        + '<details><summary>Поможет ли VPN попасть на ограниченный сервер?</summary><p>Нет. Это не географическая блокировка, а проверка прогресса/покупок и TPM 2.0 + Secure Boot.</p></details>'
        + '<details><summary>Встречаются ли игроки обычных и ограниченных серверов в Looty Bay?</summary><p>Нет, Kefir подтвердила раздельный матчмейкинг, включая Looty Bay.</p></details>'
        + '</section>'

        + '<section class="rr-sec" id="same-update"><h2>Что ещё изменилось 1 декабря</h2>'
        + '<p>Тот же пост Steam, опубликованный 1 декабря 2026 в 22:10 по Пекину (14:10 UTC), описывает ещё два изменения. Семидневную Федеральную облаву, список того, что вайп сохраняет или стирает, и цены продажи предметов он не меняет.</p>'
        + '<ul><li><strong>Подбор в городе.</strong> Kefir пишет, что матчмейкинг в городе теперь сводит игроков с серверов, ещё ближе по возрасту вайпа. Редкое оружие, транспорт и документы на поселение по-прежнему могут встретиться в первые минуты матча.</li>'
        + '<li><strong>Красный предохранитель.</strong> Добавлен вариант с усиленной защитой. Он только в добыче и с низким шансом. В заметках нет прочности, шанса дропа или цены продажи, поэтому здесь этих цифр нет.</li></ul>'
        + '<p>Это объявление и счётчик игроков Steam не являются живым статусом серверов. О проблемах со входом — на странице <a href="/ru/rob-run/server-ne-rabotaet/">официальных объявлений Steam</a>.</p>'
        + '</section>'
        + '<section class="rr-sec" id="sources"><h2>Источники и проверка</h2>'
        + f'<ul><li><a href="{STEAM_DEC4}" target="_blank" rel="noopener noreferrer">Официальное обновление ROB RUN от 4 декабря (Steam)</a> — серверы «Бывалых» и расширенные подсказки TPM 2.0 / Secure Boot</li>'
        + f'<li><a href="{STEAM_DEC1}" target="_blank" rel="noopener noreferrer">Официальное обновление ROB RUN от 1 декабря (Steam)</a></li>'
        + f'<li><a href="{STEAMDB_BUILD}" target="_blank" rel="noopener noreferrer">SteamDB — Build 27059819</a></li>'
        + f'<li><a href="{KEFIR_HC}" target="_blank" rel="noopener noreferrer">Официальный справочный центр ROB RUN (Kefir)</a></li>'
        + f'<li><a href="{MS_TPM}" target="_blank" rel="noopener noreferrer">Microsoft — Включение TPM 2.0</a></li></ul>'
        + '<p>BuffForge — независимый проект и не связан с Kefir. Обновлено 5 декабря 2026: официальное имя «Бывалых» и расширенные подсказки TPM 2.0 / Secure Boot из патча 4 декабря.</p>'
        + '</section></main>'
    )

    jl = [
        breadcrumb_jsonld("ru", [("Главная", "/ru/"), ("ROB RUN", "/ru/rob-run/"), ("Ограниченные серверы", canon)]),
        {
            "@context": "https://schema.org", "@type": "Article",
            "headline": "Как зайти на ограниченные серверы ROB RUN: срок 500 лет, TPM 2.0 и Secure Boot",
            "description": desc,
            "datePublished": "2026-12-02", "dateModified": "2026-12-05",
            "author": {"@type": "Organization", "name": "BuffForge Editorial Team", "url": BASE + "/ru/about/"},
            "publisher": {"@type": "Organization", "name": "BuffForge", "url": BASE + "/ru/"},
            "mainEntityOfPage": BASE + canon,
        },
        _faq_jsonld([
            ("Ограниченные серверы платные?",
             "Часть серверов требует 500 лет игрового срока без доната, а обычные бесплатные серверы также остаются доступными."),
            ("$17.99 — это ежемесячная подписка?",
             "Нет, в официальном объявлении указаны суммарные внутриигровые покупки, а не ежемесячная подписка."),
            ("Поможет ли VPN попасть на ограниченный сервер?",
             "Нет. Это не географическая блокировка, а проверка прогресса/покупок и TPM 2.0 + Secure Boot."),
            ("Встречаются ли игроки обычных и ограниченных серверов в Looty Bay?",
             "Нет, Kefir подтвердила раздельный матчмейкинг, включая Looty Bay."),
        ]),
    ]
    html_out = page("ru", title, desc, canon, alt, body, jsonld=jl, games=("rob-run",), tail=checker_js("ru"))
    out = os.path.join(ROOT, "ru/rob-run/restricted-servers/index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("wrote", os.path.relpath(out, ROOT))


def main():
    build_en()
    build_ru()
    print("rob run restricted servers guide done")


if __name__ == "__main__":
    main()
