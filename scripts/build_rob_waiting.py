#!/usr/bin/env python3
"""Evergreen ROB RUN connection guide, EN + RU.

Called from build_rob.py. URL (both languages):
/rob-run/waiting-for-server-response/

Primary intent is the stuck loading message ("Waiting for Server Response"),
not a news post and not the Failed to Enter Location guide.

Checked 11 Dec 2026:
- Steam news API, app 4262460: experimental update titled "Update" at
  2026-12-10 07:49 UTC (15:49 Beijing). Body: temporary Solo city mode,
  Mixed-mode changes, "Made technical improvements to the anti-cheat."
  No community announcement dated 8 Dec in that feed; the previous one
  is 4 Dec 2026. Store URL used below is the public announcement page.
- Kefir help articles 1398, 1399, and 1400 return 200 in English and
  Russian. Article 1377 returns 404. Code meanings below follow those
  three live articles. Kefir's own "last updated" label is relative, so
  it is not turned into a calendar date.
- Independent tracker https://robrunstatus.com/maintenance (read 11 Dec
  2026): maintenance flag 10 Dec 07:30–07:45 UTC; detected "players and
  reports back to normal" 07:50–08:40 UTC (all); EU detection 10 Dec
  22:45 UTC through 11 Dec 00:50 UTC. Detected intervals are Steam player
  counts and player reports, not official live status. The maintenance
  mark is the tracker's reading of a public config flag.

Not re-opened from this environment (Reddit returned 403; the Steam
discussion body was an empty shell): comment-level detail on the public
threads, including who tried player_prefs. Those sentences follow the
11 Dec 2026 review of the public posts and link the threads.

The article figure is a screenshot of a Steam community post, not an
in-game error dialog: Augusto Pinochet, "Waiting for server response –
Developers, we need a solution!", posted 9 Dec 2026 at 20:42 Beijing.
https://steamcommunity.com/app/4262460/discussions/0/564801682560553801/
The file is the attached PNG converted to webp at the original
656x819, without a crop. The Spanish loading-screen art and the
30005 Easy Anti-Cheat dialog are not used.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import BASE, breadcrumb_jsonld, crumbs_html, page  # noqa: E402

STEAM_UPDATE = "https://store.steampowered.com/news/app/4262460/view/717924069889016062"
TRACKER = "https://robrunstatus.com/maintenance"
THREAD_LOAD = "https://www.reddit.com/r/robrun/comments/1ygc2rq/stuck_in_loadingscreen_waiting_for_server_response/"
THREAD_MAP = "https://www.reddit.com/r/robrun/comments/1ygeznd/bug_where_you_load_into_game_on_map_but_cant/"
THREAD_EU = "https://www.reddit.com/r/robrun/comments/1yhvxrd/are_rob_run_server_on_euw_down/"
THREAD_STEAM = "https://steamcommunity.com/app/4262460/discussions/0/564801682560532258/"
STEAM_POST = "https://steamcommunity.com/app/4262460/discussions/0/564801682560553801/"

HC = {
    "en": {
        "root": "https://kefirgames.helpshift.com/hc/en/14-rob-run/",
        "net": "https://kefirgames.helpshift.com/hc/en/14-rob-run/faq/1398-network-and-data/",
        "files": "https://kefirgames.helpshift.com/hc/en/14-rob-run/faq/1399-game-version-and-files/",
        "auth": "https://kefirgames.helpshift.com/hc/en/14-rob-run/faq/1400-account-and-authorization/",
        "net_l": "Network and data",
        "files_l": "Game version and files",
        "auth_l": "Account and authorization",
        "root_l": "ROB RUN Help Center",
    },
    "ru": {
        "root": "https://kefirgames.helpshift.com/hc/ru/14-rob-run/",
        "net": "https://kefirgames.helpshift.com/hc/ru/14-rob-run/faq/1398-network-and-data/?l=ru",
        "files": "https://kefirgames.helpshift.com/hc/ru/14-rob-run/faq/1399-game-version-and-files/?l=ru",
        "auth": "https://kefirgames.helpshift.com/hc/ru/14-rob-run/faq/1400-account-and-authorization/?l=ru",
        "net_l": "Сеть и загрузка данных",
        "files_l": "Версия игры и файлы",
        "auth_l": "Аккаунт и авторизация",
        "root_l": "Справка ROB RUN",
    },
}

PATHS = {
    "en": {
        "self": "/rob-run/waiting-for-server-response/",
        "hub": "/rob-run/",
        "home": "/",
        "home_l": "Home",
        "status": "/rob-run/server-status/",
        "lag": "/rob-run/lag-and-high-ping/",
        "restricted": "/rob-run/restricted-servers/",
        "wipe": "/rob-run/wipe-planner/",
        "map": "",
    },
    "ru": {
        "self": "/ru/rob-run/waiting-for-server-response/",
        "hub": "/ru/rob-run/",
        "home": "/ru/",
        "home_l": "Главная",
        "status": "/ru/rob-run/server-ne-rabotaet/",
        "lag": "/ru/rob-run/kak-ubrat-lagi/",
        "restricted": "/ru/rob-run/restricted-servers/",
        "wipe": "/ru/rob-run/wipe-planner/",
        "map": "/ru/rob-run/failed-to-enter-location/",
    },
}


def _a(href, label):
    return '<a href="%s">%s</a>' % (href, label)


def _ext(href, label):
    return '<a href="%s" rel="nofollow noopener" target="_blank">%s</a>' % (href, label)


def _faq_html(pairs):
    bits = []
    svg = (
        '<span class="plus" aria-hidden="true">'
        '<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6">'
        '<path d="M6 1v10M1 6h10"/></svg></span>'
    )
    for i, (q, a) in enumerate(pairs):
        bits.append(
            '<details%s><summary><h3>%s</h3>%s</summary><p>%s</p></details>'
            % (" open" if i == 0 else "", q, svg, a)
        )
    return "".join(bits)


def _rows(rows):
    return "".join("<tr><th>%s</th><td>%s</td></tr>" % (a, b) for a, b in rows)


def _player_shot(src, width, height, alt, caption, lazy):
    """Same figure.shot shell as the lag guide, with a longer player-report caption."""
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return (
        '<figure class="shot"><img src="%s" width="%d" height="%d" alt="%s"%s>'
        '<figcaption>%s</figcaption></figure>'
        % (src, width, height, alt, extra, caption)
    )


def _script(copy):
    return (
        "<script>\n(function () {\n"
        "  var COPY = %s;\n"
        "  var buttons = document.querySelectorAll('#symChoices button');\n"
        "  var result = document.getElementById('symResult');\n"
        "  var current = '';\n"
        "  buttons.forEach(function (btn) {\n"
        "    btn.addEventListener('click', function () {\n"
        "      current = btn.getAttribute('data-value') || '';\n"
        "      buttons.forEach(function (b) {\n"
        "        b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');\n"
        "      });\n"
        "    });\n"
        "  });\n"
        "  document.getElementById('symBtn').addEventListener('click', function () {\n"
        "    var html = COPY.results[current] || COPY.results.none;\n"
        "    result.className = 'result show neutral';\n"
        "    result.innerHTML = COPY.banner + html;\n"
        "  });\n"
        "})();\n</script>\n"
    ) % json.dumps(copy, ensure_ascii=False)


COPY = {
    "en": {
        "title": "ROB RUN Waiting for Server Response: what to check — BuffForge",
        "desc": "ROB RUN stays on Waiting for Server Response after you press RUN. How to separate a shared outage from a network or account problem, and what to check next.",
        "h1": "ROB RUN stuck on Waiting for Server Response? What to check",
        "crumb": "Waiting for server response",
        "lede": "Waiting for Server Response means the client is still waiting for a reply. The message does not say whether that is a shared outage, your network, or the account. The checks below are symptoms and public reports. This page does not test a live server.",
        "updated": "Updated 11 December 2026. First publication of this guide.",
        "quick_h": "Check these first",
        "shot_wait_alt": "Steam community post titled Waiting for server response – Developers, we need a solution!, where a player says they get stuck on Waiting for server response after pressing RUN.",
        "shot_wait_cap": "Screenshot of a Steam community post, not an in-game error dialog. Posted 9 December 2026 at 20:42 Beijing.",
        "shot_src": "Steam discussion",
        "quick": [
            "See whether other people on your server are stuck, and read the latest official Steam announcement.",
            "Quit ROB RUN and Steam completely, then launch the game from the Steam library once it is up to date.",
            "If the same account fails on another computer and another network, write to Kefir support instead of reinstalling again.",
            "A Steam player count, and any site that watches that count, is not official live server status.",
        ],
        "mean_h": "What the message means",
        "mean_p1": "You reach the main menu, press RUN, and the client stays on “Waiting for Server Response.” Sometimes the world map appears later and Enter does nothing. Either way, the text only says the game is waiting. It does not name a region, a world, or a file.",
        "mean_p2": "Possible branches are a regional disruption, one world or realm, the account or its session, your network, damaged or outdated files, or Steam authentication. Those are checks, not a confirmed cause. Kefir has not said a server-session bug explains these reports, and the 10 December patch notes do not say that update caused them.",
        "match_h": "Match a symptom",
        "match_p": "Pick the closest case. The result only points at the matching checks. It does not open the game, read your account, or measure EU or East US.",
        "match_label": "What is happening?",
        "match_hint": "Symptom match only. This is not a live server test and not an account test.",
        "match_btn": "Show the matching checks",
        "buttons": [
            ("load", "Stuck after RUN"),
            ("map", "Map loads, Enter does nothing"),
            ("account", "Friends play, I cannot"),
            ("lag", "Delay after I am in"),
            ("restricted", "Restricted server"),
            ("code", "Error code on screen"),
        ],
        "banner": "<p><b>Symptom match only.</b> This is not a live server test and not an account test.</p>",
        "noscript_h": "Same choices without JavaScript",
        "steps_h": "What to try, in order",
        "steps": [
            ("Compare with other players, then read official news.",
             "Ask someone on the same server whether they can press RUN and get in. Then open the official Steam announcements. A global Steam player count cannot tell you that one world is accepting players. Silence in the news list is not an all-clear."),
            ("Restart the game and Steam, and take the update.",
             "Quit ROB RUN completely, quit Steam, start Steam, and launch ROB RUN from the library. If Steam is still downloading a build, wait for it. Do not treat a half-applied update as a connection failure."),
            ("Verify the game files.",
             "In Steam: Library, ROB RUN, Properties, Installed Files, Verify integrity of game files. This checks the local install. It does not repair a server that is not answering."),
            ("Try a second network, without changing accounts.",
             "A phone hotspot is enough for a comparison. If you are already in the world and the only problem is delay, that is the lag guide, not this page."),
            ("See whether the problem follows the account.",
             "If you can, sign in with the same account on another computer or another network. Do not share the Steam password, and do not post it in a thread. If friends on the same server get in and this account does not, anywhere you try, stop reinstalling and use the support list below."),
        ],
        "amber": "None of these steps is a confirmed fix. In the public reports from 9–11 December 2026 (Beijing time), restarting, verifying files, and reinstalling did not clear the stuck state for the people who wrote that they tried those steps.",
        "rep_h": "What players reported in December 2026",
        "rep_p1": "This guide is for the symptom whenever it happens. The dates below are context from public posts, about 9–11 December 2026 in Beijing time. They are not a claim that the problem started on 8 December or ended on 10 December.",
        "rep_p2": "On 10 December 2026 at 07:49 UTC (15:49 Beijing), Kefir published an experimental update. It added a temporary Solo city mode that a party cannot join, changed Mixed mode (Solo bonus, cop count, cop gear refill, and the Most Wanted threshold), and said it made technical improvements to the anti-cheat. The notes do not say this update caused connection failures. Similar loading reports were already public on 9 December, before this post.",
        "rep_p3": "Steam’s news list has no announcement dated 8 December. The previous community update in that list is 4 December 2026. One Steam player wrote that the stuck state began after an 8 December update. That date is the player’s description, not a Steam news post.",
        "track_p": "An independent tracker recorded three marks around that update. It is not an official status page. The maintenance line is the tracker’s reading of a flag in Kefir’s public game config. The other two lines were detected from Steam player counts and player reports, then marked resolved by the same method. A resolved mark does not mean every account recovered.",
        "track_rows": [
            ("10 Dec, 15:30–15:45 Beijing (07:30–07:45 UTC)",
             "Maintenance flag, all regions. The tracker says the client showed server maintenance and logins were closed. Lasted 15 minutes."),
            ("10 Dec, 15:50–16:40 Beijing (07:50–08:40 UTC)",
             "Detected “players and reports back to normal,” all regions. Steam player counts and player reports, not a live server probe."),
            ("11 Dec, 06:45–08:50 Beijing (10 Dec 22:45 UTC – 11 Dec 00:50 UTC)",
             "Detected EU incident, 2 hours 5 minutes, then marked resolved. Same detection method: Steam player counts and player reports."),
        ],
        "recover_p": "Recovery was uneven. On 11 December at 06:36 Beijing (22:36 UTC on 10 December), one player on the loading-screen thread wrote that the bug was fixed. Later replies on that thread said they were still stuck. That comment is not the same thing as the tracker’s EU mark, which starts at 06:45 Beijing.",
        "case_p": "Three public reports, in short. Outcomes were not reproduced on a client for this page.",
        "case_rows": [
            ("Loading screen. Reddit, posted 9 Dec, 07:56 Beijing.",
             "The original poster said restarting the PC, verifying files, and reinstalling did not help. A commenter, not the original poster, said clearing the local player_prefs file did not help either, and that a second account could play while the main account stayed stuck."),
            ("World map. Reddit, posted 9 Dec, 10:20 Beijing.",
             "The map loaded, Enter controls were unavailable, and Looty Bay kept a loading indicator. The poster said the same account failed on another computer, in another place, with a fresh install."),
            ("Steam discussion, posted 9 Dec, 12:46 Beijing.",
             "The poster said they were still on “Waiting for server response” more than five hours after what they called an 8 December update, while friends could play. They listed reinstalling, verifying files, resetting preferences, and turning Steam Cloud off. Comments also said resetting player_prefs and changing network did not help. Steam has no 8 December news post."),
        ],
        "eu_p": "A later thread, posted 11 December at 06:51 Beijing, asked whether EU was down. Replies included people stuck while connecting to a region, and people whose Enter button did nothing. That thread is one region’s reports. It does not make this page an EU-only guide, and it is not an official outage notice.",
        "map_h": "If the map loads and Enter does nothing",
        "map_ps": [
            "This is a later step than the loading message. Players described a world map where Enter stayed unavailable, and a destination — including Looty Bay — that kept spinning. Other destinations could fail the same way.",
            "Ask someone on the same realm to try the same place. Write down the realm, the destination, the time with the time zone, and what you were doing before it stuck. Do not assume the Federal Raid deleted your progress because a button stopped responding.",
            "There is no separate English page for a map that loads but will not let you in. Use the ordered checks above, and write down the realm and the destination before you contact support.",
        ],
        "code_h": "Error codes Kefir publishes",
        "code_p": "If a code is on screen, use Kefir’s current articles. Meanings below match those pages, read 11 December 2026. Kefir’s own “last updated” label is a relative time, so it is not converted into a date here. The older single article, faq/1377, now returns 404. The server-news page on this site still links that older article; use the three links in this table instead.",
        "code_rows_meta": [
            ("E-0101 / E-0110", "The game cannot connect to the server to download configuration or startup data.", "net"),
            ("E-0201", "The game was already running, but the connection to the game server was lost and was not restored.", "net"),
            ("E-0301 / E-0302", "An outdated version of the game.", "files"),
            ("E-0303 / E-0304", "Game data was downloaded corrupted or does not match the current game version.", "files"),
            ("E-0401", "Failed to authenticate the Steam account.", "auth"),
        ],
        "code_more": "Those articles also list further codes (for example E-0102, E-0124, E-0202, and E-0403 through E-0408). A code says what failed. It does not prove that a whole region is down.",
        "pref_h": "Resetting local preferences",
        "pref_path": "%USERPROFILE%\\AppData\\LocalLow\\Kefir\\ROB RUN\\player_prefs",
        "pref_p1": "Players have named this file. Clearing it is not a verified fix for the stuck loading screen, and it is not the first step.",
        "pref_p2": "On the loading-screen thread, the original poster did not report trying it. A commenter did, and said it did not help. The map-thread poster and the Steam poster also described moving or resetting preferences without getting in. Do not delete the file in a loop, and do not expect it to repair a server that is not answering.",
        "rest_h": "Restricted servers",
        "rest_p": "A loading message is not the same as being turned away by a restricted server. Those servers ask for 500 years of jail time or $17.99 in purchases, plus TPM 2.0 and Secure Boot. If the game is refusing the join for that reason, use the restricted-servers page. The symptom matcher sends that choice there and does not repeat the eligibility rules.",
        "sup_h": "When to contact support",
        "sup_p": "Write to Kefir when friends on the same server can connect and you cannot, when the same account fails on another device and network, when you are stuck on the world map, or when the problem continues after other people say an outage has ended. Use the help center. Do not post your Steam password.",
        "sup_items": [
            "Region (EU or East US) and the realm or server name.",
            "The exact on-screen message, and a screenshot if you have one.",
            "The time, with the time zone.",
            "What you were doing last, and which steps you already tried.",
        ],
        "faq_h": "Frequently asked questions",
        "faq": [
            ("Is ROB RUN down if I see Waiting for Server Response?",
             "Not necessarily. The message means the client is waiting for a reply. The cause can be a shared disruption, one world, your network, or the account. This page cannot tell those apart, and it does not read live server status."),
            ("Will reinstalling fix the infinite loading?",
             "Not as a first or repeated step. In public reports from 9–11 December 2026 (Beijing time), people wrote that reinstalling, verifying files, and restarting did not clear the stuck state. If the same account fails on another computer and network, contact support instead of installing again."),
            ("Can a VPN fix a ROB RUN connection problem?",
             "A VPN only changes the route. It does not make a silent server answer, and it does not help when the same account fails on a different network. Delay after you are already in the world is covered on the lag page. This page does not recommend a product."),
            ("Why can my friends play when I cannot?",
             "If friends on the same server get in and your account does not, including on another computer, the public reports look more like the account or its session than a region-wide outage. That is still not a confirmed cause. Contact Kefir with the details in this guide, and do not share your Steam password."),
            ("Will I lose my loot if the connection drops?",
             "A failed connection is not the Federal Raid. The loading message does not say your progress was deleted. The wipe planner lists what a raid actually resets. If you cannot re-enter, write down the realm and the time before you assume anything was removed."),
            ("Do I need to wait for the next server wipe?",
             "Kefir has not said a Federal Raid clears this stuck state. A player comment mentioned waiting for a wipe. That is a suggestion, not a published fix. The wipe planner explains the seven-day raid. It is not a connection test."),
        ],
        "src_h": "Sources",
        "related_h": "Other ROB RUN pages",
        "related": [
            ("status", "Official Steam server news", "Announcements requested when you open the page. Not a live EU or East US probe."),
            ("lag", "Lag and high ping", "Delay after you are already in the world. Not a login test."),
            ("restricted", "Restricted servers", "Jail time, the purchase threshold, TPM 2.0, and Secure Boot."),
            ("wipe", "Wipe planner", "What a Federal Raid resets, and what carries over."),
        ],
        "data_line": "Sources checked 11 December 2026. Public player reports were not reproduced on a client. Official help:",
        "sym": {},  # filled below
    },
    "ru": {
        "title": "ROB RUN Waiting for Server Response: что проверить — BuffForge",
        "desc": "Клиент ROB RUN остаётся на Waiting for Server Response после кнопки RUN. Как отличить общий сбой от сети или аккаунта и что проверить дальше.",
        "h1": "ROB RUN зависла на Waiting for Server Response? Что проверить",
        "crumb": "Ожидание ответа сервера",
        "lede": "Waiting for Server Response значит, что клиент всё ещё ждёт ответ. Сообщение не говорит, общий это сбой, ваша сеть или аккаунт. Ниже — проверки и публичные отчёты. Эта страница не тестирует сервер вживую.",
        "updated": "Обновлено 11 декабря 2026. Первая публикация этого гайда.",
        "quick_h": "С чего начать",
        "shot_wait_alt": "Пост в обсуждении Steam с заголовком Waiting for server response – Developers, we need a solution! Игрок пишет, что после кнопки RUN зависает на Waiting for server response.",
        "shot_wait_cap": "Снимок поста в обсуждении Steam, а не внутриигровое окно ошибки. Опубликован 9 декабря 2026 года в 20:42 по Пекину.",
        "shot_src": "Обсуждение Steam",
        "quick": [
            "Посмотрите, зависли ли другие на вашем сервере, и откройте последнее официальное объявление Steam.",
            "Полностью закройте ROB RUN и Steam, затем запустите игру из библиотеки, когда сборка уже обновилась.",
            "Если тот же аккаунт не входит на другом компьютере и в другой сети, напишите в поддержку Kefir, а не ставьте игру заново.",
            "Число игроков Steam и сайт, который следит за этим числом, — не официальный статус серверов.",
        ],
        "mean_h": "Что означает это сообщение",
        "mean_p1": "Вы доходите до главного меню, нажимаете RUN, и клиент остаётся на «Waiting for Server Response» — ожидании ответа сервера. Иногда карта мира появляется позже, а кнопка входа не отвечает. В обоих случаях текст лишь говорит, что игра ждёт. Он не называет регион, мир или файл.",
        "mean_p2": "Ветки проверки: сбой региона, один мир, аккаунт или его сессия, ваша сеть, повреждённые или старые файлы, авторизация Steam. Это не установленная причина. Kefir не подтверждала, что эти отчёты вызваны ошибкой серверной сессии, а заметка от 10 декабря не говорит, что это обновление вызвало сбой входа.",
        "match_h": "Сопоставить симптом",
        "match_p": "Выберите ближайший случай. Ответ только покажет, какие проверки к нему относятся. Он не открывает игру, не читает аккаунт и не измеряет EU или East US.",
        "match_label": "Что происходит?",
        "match_hint": "Только сопоставление симптома. Это не проверка живого сервера и не проверка аккаунта.",
        "match_btn": "Показать подходящие проверки",
        "buttons": [
            ("load", "Зависание после RUN"),
            ("map", "Карта есть, войти нельзя"),
            ("account", "Друзья играют, я нет"),
            ("lag", "Лаги, когда уже в мире"),
            ("restricted", "Ограниченный сервер"),
            ("code", "На экране код ошибки"),
        ],
        "banner": "<p><b>Только сопоставление симптома.</b> Это не проверка живого сервера и не проверка аккаунта.</p>",
        "noscript_h": "Те же варианты без JavaScript",
        "steps_h": "Что проверить по порядку",
        "steps": [
            ("Сравните с другими игроками и откройте официальные новости.",
             "Спросите кого-нибудь на том же сервере, проходит ли у них RUN. Затем откройте официальные объявления Steam. Общее число игроков Steam не показывает, пускает ли конкретный мир. Молчание ленты — не отбой."),
            ("Перезапустите игру и Steam и дождитесь обновления.",
             "Полностью закройте ROB RUN, закройте Steam, запустите Steam и откройте ROB RUN из библиотеки. Если Steam ещё качает сборку, дождитесь конца. Недоставленное обновление — не диагноз «сервер молчит»."),
            ("Проверьте файлы игры.",
             "В Steam: библиотека, ROB RUN, «Свойства», «Установленные файлы», «Проверить целостность файлов игры». Это проверка локальной копии. Сервер, который не отвечает, она не поднимет."),
            ("Попробуйте вторую сеть, не меняя аккаунт.",
             "Хватит раздачи с телефона. Если вы уже в мире и мешает только задержка, это гайд про лаги, а не эта страница."),
            ("Проверьте, следует ли проблема за аккаунтом.",
             "Если можете, войдите тем же аккаунтом на другом компьютере или в другой сети. Пароль Steam никому не передавайте и не публикуйте его в обсуждении. Если друзья на том же сервере входят, а этот аккаунт не входит нигде, перестаньте переустанавливать игру и соберите данные для поддержки."),
        ],
        "amber": "Ни один из этих шагов не является подтверждённым исправлением. В публичных отчётах примерно с 9 по 11 декабря 2026 года по пекинскому времени перезапуск, проверка файлов и переустановка не сняли зависание у тех, кто об этом написал.",
        "rep_h": "Что писали игроки в декабре 2026",
        "rep_p1": "Гайд про этот симптом в любой день. Даты ниже — контекст публичных сообщений, примерно с 9 по 11 декабря 2026 года по пекинскому времени. Это не утверждение, что проблема началась 8 декабря или закончилась 10 декабря.",
        "rep_p2": "10 декабря 2026 года в 07:49 UTC (15:49 по Пекину) Kefir опубликовала экспериментальное обновление. В нём — временный городской режим Solo, куда не пускают группу, изменения смешанного режима (бонус Solo, число полицейских, время пополнения их снаряжения и порог Most Wanted) и технические улучшения античита. В заметке не сказано, что обновление вызвало сбои входа. Похожие жалобы на зависание уже были 9 декабря, до этого поста.",
        "rep_p3": "В списке новостей Steam нет объявления от 8 декабря. Предыдущее обновление сообщества в этом списке — 4 декабря 2026 года. Один игрок в обсуждении Steam написал, что зависание началось после обновления 8 декабря. Это его формулировка, а не датированная новость Steam.",
        "track_p": "Независимый трекер записал три отметки рядом с этим обновлением. Это не официальная страница статуса. Строка про обслуживание — чтение трекером флага в публичной конфигурации игры Kefir. Две другие строки обнаружены по числу игроков Steam и по сообщениям игроков и затем помечены как закрытые тем же способом. Пометка «закрыто» не значит, что каждый аккаунт восстановился.",
        "track_rows": [
            ("10 дек, 15:30–15:45 Пекин (07:30–07:45 UTC)",
             "Флаг обслуживания, все регионы. Трекер пишет, что клиент показывал обслуживание сервера и вход был закрыт. Длилось 15 минут."),
            ("10 дек, 15:50–16:40 Пекин (07:50–08:40 UTC)",
             "Обнаружено «игроки и жалобы вернулись к обычным уровням», все регионы. Число игроков Steam и сообщения игроков, не живой опрос сервера."),
            ("11 дек, 06:45–08:50 Пекин (10 дек 22:45 UTC – 11 дек 00:50 UTC)",
             "Обнаруженный инцидент EU, 2 часа 5 минут, затем помечен закрытым. Тот же способ: число игроков Steam и сообщения игроков."),
        ],
        "recover_p": "Восстановление было неровным. 11 декабря в 06:36 по Пекину (22:36 UTC 10 декабря) один игрок в ветке про экран загрузки написал, что ошибку исправили. Поздние ответы в той же ветке — что люди всё ещё зависают. Этот комментарий — не отметка EU у трекера: она начинается в 06:45 по Пекину.",
        "case_p": "Три публичных отчёта коротко. На клиенте для этой страницы их не повторяли.",
        "case_rows": [
            ("Экран загрузки. Reddit, пост 9 дек, 07:56 Пекин.",
             "Автор поста написал, что перезапуск компьютера, проверка файлов и переустановка не помогли. Комментатор, не автор поста, написал, что очистка локального файла player_prefs тоже не помогла и что второй аккаунт играет, а основной остаётся в зависании."),
            ("Карта мира. Reddit, пост 9 дек, 10:20 Пекин.",
             "Карта загрузилась, кнопки входа были недоступны, а Looty Bay продолжала крутить индикатор загрузки. Автор написал, что тот же аккаунт не вошёл на другом компьютере, в другом месте, на чистой установке."),
            ("Обсуждение Steam, пост 9 дек, 12:46 Пекин.",
             "Автор написал, что больше пяти часов остаётся на «Waiting for server response» после того, что он назвал обновлением 8 декабря, хотя друзья играют. Он перечислил переустановку, проверку файлов, сброс настроек и отключение Steam Cloud. В комментариях также писали, что сброс player_prefs и смена сети не помогли. Новости Steam от 8 декабря нет."),
        ],
        "eu_p": "В более поздней ветке, 11 декабря в 06:51 по Пекину, спрашивали, не лежит ли EU. В ответах были люди, застрявшие на подключении к региону, и люди, у которых не отвечала кнопка входа. Это отчёты одного обсуждения, а не официальное сообщение о сбое, и не повод делать весь гайд только про EU.",
        "map_h": "Если карта открылась, а войти нельзя",
        "map_ps": [
            "Это более поздний шаг, чем сообщение ожидания. Игроки описывали карту, на которой вход недоступен, и точку — в том числе Looty Bay — с бесконечным индикатором. Так же могут не открываться и другие места.",
            "Для случая, когда карта уже открыта, а дом, поселение или локация не пускает, есть отдельная страница. Эта страница туда не пересказывает тот разбор и не конкурирует с ним: откройте гайд по входу в локацию и вернитесь сюда, только если клиент так и не уходит с сообщения ожидания.",
            "Попросите кого-нибудь на том же мире попробовать ту же точку. Запишите мир, место, время с часовым поясом и что вы делали до зависания. Не считайте, что Федеральная облава стёрла прогресс, только потому что кнопка перестала отвечать.",
        ],
        "code_h": "Коды ошибок Kefir",
        "code_p": "Если на экране есть код, откройте текущие статьи Kefir. Формулировки ниже совпадают с этими страницами, сверка 11 декабря 2026 года. Пометка «обновлено» у Kefir — относительное время, в календарную дату мы её не переводим. Старая общая статья faq/1377 теперь отвечает 404. Страница новостей серверов на этом сайте всё ещё ссылается на неё; для кодов используйте три ссылки в таблице.",
        "code_rows_meta": [
            ("E-0101 / E-0110", "Игра не может связаться с сервером для загрузки настроек или стартовых данных.", "net"),
            ("E-0201", "Игра уже работала, связь с игровым сервером пропала и не восстановилась.", "net"),
            ("E-0301 / E-0302", "Установлена устаревшая версия игры.", "files"),
            ("E-0303 / E-0304", "Игровые данные скачались повреждёнными либо не соответствуют текущей версии игры.", "files"),
            ("E-0401", "Не удалось подтвердить учётную запись Steam.", "auth"),
        ],
        "code_more": "В этих статьях есть и другие коды (например E-0102, E-0124, E-0202 и E-0403–E-0408). Код называет, что не удалось. Он не доказывает, что не работает весь регион.",
        "pref_h": "Сброс локальных настроек",
        "pref_path": "%USERPROFILE%\\AppData\\LocalLow\\Kefir\\ROB RUN\\player_prefs",
        "pref_p1": "Игроки называют этот файл. Очистка не является проверенным способом снять зависание на сообщении ожидания, и это не первый шаг.",
        "pref_p2": "В ветке про экран загрузки автор поста не писал, что пробовал этот файл. Об этом написал комментатор и сказал, что не помогло. Автор ветки про карту и автор обсуждения Steam тоже описывали перенос или сброс настроек без входа в игру. Не удаляйте файл по кругу и не ждите, что он поднимет молчащий сервер.",
        "rest_h": "Ограниченные серверы",
        "rest_p": "Сообщение ожидания — не то же самое, что отказ из-за правил ограниченного сервера. Для таких серверов нужны 500 лет срока или покупки на $17.99, а также TPM 2.0 и Secure Boot. Если игра не пускает по этой причине, откройте страницу ограниченных серверов. В подборе симптома этот вариант ведёт туда и не повторяет правила допуска.",
        "sup_h": "Когда писать в поддержку",
        "sup_p": "Напишите Kefir, если друзья на том же сервере входят, а вы нет; если тот же аккаунт не входит на другом устройстве и в другой сети; если вы застряли на карте мира; или если проблема остаётся после того, как другие пишут, что сбой закончился. Пишите через справочный центр. Пароль Steam не публикуйте.",
        "sup_items": [
            "Регион (EU или East US) и название мира или сервера.",
            "Точный текст на экране и снимок, если он есть.",
            "Время с часовым поясом.",
            "Что вы делали последним и какие шаги уже пробовали.",
        ],
        "faq_h": "Частые вопросы",
        "faq": [
            ("ROB RUN не работает, если я вижу Waiting for Server Response?",
             "Не обязательно. Сообщение значит, что клиент ждёт ответ. Причина может быть общим сбоем, одним миром, вашей сетью или аккаунтом. Эта страница их не различает и не читает живой статус серверов."),
            ("Переустановка уберёт бесконечную загрузку?",
             "Не как первый и не как повторный шаг. В публичных отчётах с 9 по 11 декабря 2026 года по пекинскому времени люди писали, что переустановка, проверка файлов и перезапуск зависание не сняли. Если тот же аккаунт не входит на другом компьютере и в другой сети, напишите в поддержку, а не ставьте игру снова."),
            ("VPN исправит проблему подключения ROB RUN?",
             "VPN только меняет маршрут. Он не заставит молчащий сервер ответить и не поможет, если тот же аккаунт не входит из другой сети. Задержка, когда вы уже в мире, разобрана в гайде про лаги. Продукт здесь не рекомендуется."),
            ("Почему друзья играют, а я не могу?",
             "Если друзья на том же сервере входят, а ваш аккаунт нет, в том числе на другом компьютере, публичные отчёты больше похожи на аккаунт или его сессию, чем на простой всего региона. Это всё ещё не подтверждённая причина. Напишите Kefir с данными из этого гайда и не передавайте пароль Steam."),
            ("Пропадёт ли добыча, если соединение оборвалось?",
             "Обрыв соединения — не Федеральная облава. Сообщение ожидания не говорит, что прогресс удалён. Планировщик вайпа перечисляет, что облава действительно сбрасывает. Если войти не получается, запишите мир и время, прежде чем решать, что что-то пропало."),
            ("Нужно ли ждать следующего вайпа?",
             "Kefir не писала, что Федеральная облава снимает это зависание. В комментарии игрок предлагал ждать вайп. Это предложение, а не опубликованное исправление. Планировщик вайпа объясняет семидневную облаву. Это не проверка соединения."),
        ],
        "src_h": "Источники",
        "related_h": "Ещё по ROB RUN",
        "related": [
            ("status", "Официальные новости Steam", "Объявления запрашиваются при открытии страницы. Это не замер EU или East US."),
            ("map", "Карта есть, а локация не пускает", "Отдельный гайд, если дом или точка не открываются. Не про сообщение ожидания."),
            ("lag", "Лаги и высокий пинг", "Задержка, когда вы уже в мире. Не проверка входа."),
            ("restricted", "Ограниченные серверы", "Срок, порог покупок, TPM 2.0 и Secure Boot."),
            ("wipe", "Планировщик вайпа", "Что сбрасывает Федеральная облава и что остаётся."),
        ],
        "data_line": "Источники сверены 11 декабря 2026 года. Публичные отчёты игроков на клиенте не повторялись. Официальная справка:",
        "sym": {},
    },
}


def _fill_symptoms(lang):
    c = COPY[lang]
    p = PATHS[lang]
    hc = HC[lang]
    status = _a(p["status"], "official Steam announcements" if lang == "en" else "официальные объявления Steam")
    lag = _a(p["lag"], "lag and high ping guide" if lang == "en" else "гайд про лаги и высокий пинг")
    restricted = _a(p["restricted"], "restricted servers page" if lang == "en" else "страницу ограниченных серверов")
    if lang == "en":
        c["sym"] = {
            "banner": c["banner"],
            "results": {
                "load": "<p>Stay on this page and use the <a href=\"#steps\">ordered checks</a>: other players and %s, then a full restart, file verification, a second network, and whether the problem follows the account.</p>" % status,
                "map": "<p>The world map is a later step than the loading message. Read <a href=\"#map\">If the map loads and Enter does nothing</a>. Compare with someone on the same realm, and write down the destination and the time.</p>",
                "account": "<p>If friends on the same server get in and this account does not, collect the details under <a href=\"#support\">When to contact support</a>. Do not send your Steam password.</p>",
                "lag": "<p>Delay after you are already in the world is a different page. Open the %s.</p>" % lag,
                "restricted": "<p>A restricted server is an eligibility question, not this loading message. Open the %s.</p>" % restricted,
                "code": "<p>Match the code in the <a href=\"#codes\">error-code table</a> and open Kefir’s current article. The code names a failure. It does not prove a region is down.</p>",
                "none": "<p>Pick the closest symptom first. A blank choice is not a server reading.</p>",
            },
        }
        c["noscript_items"] = [
            ("#steps", "Stuck after RUN"),
            ("#map", "Map loads, Enter does nothing"),
            ("#support", "Friends can play, this account cannot"),
            (p["lag"], "Delay after you are already in"),
            (p["restricted"], "Restricted server"),
            ("#codes", "An error code is on screen"),
        ]
    else:
        map_guide = _a(p["map"], "гайд, если карта открылась, а локация не пускает")
        c["sym"] = {
            "banner": c["banner"],
            "results": {
                "load": "<p>Оставайтесь на этой странице и пройдите <a href=\"#steps\">проверки по порядку</a>: другие игроки и %s, затем полный перезапуск, проверка файлов, вторая сеть и вопрос, следует ли проблема за аккаунтом.</p>" % status,
                "map": "<p>Карта уже открылась — это другой случай, не зависание на сообщении ожидания. Откройте %s.</p>" % map_guide,
                "account": "<p>Если друзья на том же сервере входят, а этот аккаунт нет, соберите данные в разделе <a href=\"#support\">Когда писать в поддержку</a>. Пароль Steam не отправляйте.</p>",
                "lag": "<p>Задержка, когда вы уже в мире, — другая страница. Откройте %s.</p>" % lag,
                "restricted": "<p>Ограниченный сервер — вопрос допуска, а не это сообщение ожидания. Откройте %s.</p>" % restricted,
                "code": "<p>Найдите код в <a href=\"#codes\">таблице кодов</a> и откройте текущую статью Kefir. Код называет сбой. Он не доказывает, что регион лежит.</p>",
                "none": "<p>Сначала выберите ближайший симптом. Пустой выбор — не состояние сервера.</p>",
            },
        }
        c["noscript_items"] = [
            ("#steps", "Зависание после RUN"),
            (p["map"], "Карта открылась, а локация не пускает"),
            ("#support", "Друзья играют, этот аккаунт нет"),
            (p["lag"], "Лаги, когда уже в мире"),
            (p["restricted"], "Ограниченный сервер"),
            ("#codes", "На экране код ошибки"),
        ]


def render(lang):
    _fill_symptoms(lang)
    c = COPY[lang]
    p = PATHS[lang]
    hc = HC[lang]
    canon = p["self"]
    alt = {"en": PATHS["en"]["self"], "ru": PATHS["ru"]["self"]}
    status_phrase = ("official Steam announcement" if lang == "en"
                     else "последнее официальное объявление Steam")
    quick_bits = []
    for item in c["quick"]:
        if status_phrase in item:
            item = item.replace(status_phrase, _a(p["status"], status_phrase), 1)
        quick_bits.append("<li>%s</li>" % item)
    quick = "".join(quick_bits)
    steps = "".join("<li><b>%s</b> %s</li>" % pair for pair in c["steps"])
    buttons = "".join(
        '<button type="button" class="btn btn-secondary" data-value="%s" aria-pressed="false">%s</button>'
        % pair for pair in c["buttons"]
    )
    noscript = "".join("<li>%s</li>" % _a(href, label) for href, label in c["noscript_items"])
    code_rows = []
    for code, meaning, key in c["code_rows_meta"]:
        code_rows.append((code, "%s %s" % (meaning, _ext(hc[key], hc[key + "_l"]))))
    sources = [
        _ext(STEAM_UPDATE, "Steam news, 10 December 2026, 07:49 UTC" if lang == "en" else "Новость Steam, 10 декабря 2026, 07:49 UTC"),
        _a(p["status"], "Official Steam announcements on BuffForge" if lang == "en" else "Официальные объявления Steam на BuffForge"),
        _ext(hc["net"], hc["net_l"]),
        _ext(hc["files"], hc["files_l"]),
        _ext(hc["auth"], hc["auth_l"]),
        _ext(TRACKER, "Independent tracker, maintenance and incident log" if lang == "en" else "Независимый трекер, обслуживание и журнал инцидентов"),
        _ext(THREAD_LOAD, "Reddit — stuck on the loading screen" if lang == "en" else "Reddit — зависание на экране загрузки"),
        _ext(THREAD_MAP, "Reddit — map loads, cannot enter" if lang == "en" else "Reddit — карта есть, войти нельзя"),
        _ext(THREAD_EU, "Reddit — EU discussion, 11 December" if lang == "en" else "Reddit — обсуждение EU, 11 декабря"),
        _ext(THREAD_STEAM, "Steam discussion — waiting for server response" if lang == "en" else "Обсуждение Steam — waiting for server response"),
    ]
    map_html = "".join("<p>%s</p>" % para for para in c["map_ps"])
    if lang == "ru":
        map_html = (
            map_html
            + "<p>"
            + _a(p["map"], "Открыть гайд: карта есть, а локация не пускает")
            + "</p>"
        )
    related = []
    for key, title, blurb in c["related"]:
        related.append(
            '<a class="rel" href="%s"><b>%s</b><span>%s</span></a>' % (p[key], title, blurb)
        )
    sup = "".join("<li>%s</li>" % item for item in c["sup_items"])
    src_link = " " + _ext(STEAM_POST, c["shot_src"]) + "."
    wait_shot = _player_shot(
        "/assets/rob-run/steam-waiting-post.webp", 656, 819,
        c["shot_wait_alt"], c["shot_wait_cap"] + src_link, False)
    body = (
        '<main id="main" class="wrap narrow">'
        + crumbs_html(lang, [("ROB RUN", p["hub"]), (c["crumb"], None)])
        + '<h1 class="page-h1">' + c["h1"] + '</h1>'
        + '<p class="page-lede">' + c["lede"] + '</p>'
        + '<p class="intro-note">' + c["updated"] + '</p>'
        + '<div class="prose">'
        + '<div class="note-box"><h2>' + c["quick_h"] + '</h2><ul>' + quick + '</ul></div>'
        + wait_shot
        + '<h2 class="sec">' + c["mean_h"] + '</h2>'
        + '<p>' + c["mean_p1"] + '</p>'
        + '<p>' + c["mean_p2"] + '</p>'
        + '<h2 class="sec" id="match">' + c["match_h"] + '</h2>'
        + '<p>' + c["match_p"] + '</p>'
        + '</div>'
        + '<div class="checker" id="symptom-match">'
        + '<p class="field-label" id="symLabel">' + c["match_label"] + '</p>'
        + '<div class="mode-row" id="symChoices" role="group" aria-labelledby="symLabel">' + buttons + '</div>'
        + '<p class="hint">' + c["match_hint"] + '</p>'
        + '<div class="actions"><button type="button" class="btn btn-primary" id="symBtn">' + c["match_btn"] + '</button></div>'
        + '<div id="symResult" class="result" aria-live="polite"></div>'
        + '<noscript><p class="hint">' + c["noscript_h"] + '</p><ul>' + noscript + '</ul></noscript>'
        + '</div>'
        + '<div class="prose">'
        + '<h2 class="sec" id="steps">' + c["steps_h"] + '</h2>'
        + '<ol>' + steps + '</ol>'
        + '<p>' + _a(p["status"], "Official Steam announcements" if lang == "en" else "Официальные объявления Steam")
        + '. '
        + _a(p["lag"], "Lag and high ping" if lang == "en" else "Лаги и высокий пинг")
        + '.</p>'
        + '<div class="note-box amber"><p>' + c["amber"] + '</p></div>'
        + '<h2 class="sec" id="reports">' + c["rep_h"] + '</h2>'
        + '<p>' + c["rep_p1"] + '</p>'
        + '<p>' + c["rep_p2"] + ' '
        + _ext(STEAM_UPDATE, "Steam news, 10 December 2026" if lang == "en" else "Новость Steam от 10 декабря 2026")
        + '.</p>'
        + '<p>' + c["rep_p3"] + '</p>'
        + '<p>' + c["track_p"] + ' '
        + _ext(TRACKER, "Tracker maintenance log" if lang == "en" else "Журнал обслуживания трекера")
        + '.</p>'
        + '<div class="table-scroll"><table class="fact-table">' + _rows(c["track_rows"]) + '</table></div>'
        + '<p>' + c["recover_p"] + '</p>'
        + '<p>' + c["case_p"] + '</p>'
        + '<div class="table-scroll"><table class="fact-table">' + _rows(c["case_rows"]) + '</table></div>'
        + '<p>' + c["eu_p"] + ' '
        + _ext(THREAD_EU, "EU discussion" if lang == "en" else "Обсуждение EU")
        + '.</p>'
        + '<h2 class="sec" id="map">' + c["map_h"] + '</h2>'
        + map_html
        + '<h2 class="sec" id="codes">' + c["code_h"] + '</h2>'
        + '<p>' + c["code_p"] + '</p>'
        + '<div class="table-scroll"><table class="fact-table">' + _rows(code_rows) + '</table></div>'
        + '<p>' + c["code_more"] + '</p>'
        + '<h2 class="sec" id="prefs">' + c["pref_h"] + '</h2>'
        + '<p><code>' + c["pref_path"] + '</code></p>'
        + '<p>' + c["pref_p1"] + '</p>'
        + '<p>' + c["pref_p2"] + '</p>'
        + '<h2 class="sec" id="restricted">' + c["rest_h"] + '</h2>'
        + '<p>' + c["rest_p"] + ' '
        + _a(p["restricted"], "Restricted servers" if lang == "en" else "Ограниченные серверы")
        + '.</p>'
        + '<h2 class="sec" id="support">' + c["sup_h"] + '</h2>'
        + '<p>' + c["sup_p"] + ' '
        + _ext(hc["root"], hc["root_l"])
        + '.</p>'
        + '<ul>' + sup + '</ul>'
        + '<section class="faq" id="faq"><h2 class="sec">' + c["faq_h"] + '</h2>'
        + _faq_html(c["faq"])
        + '</section>'
        + '<h2 class="sec">' + c["src_h"] + '</h2><ul>'
        + "".join("<li>%s</li>" % item for item in sources)
        + '</ul></div>'
        + '<section class="related"><h2>' + c["related_h"] + '</h2><div class="related-grid">'
        + "".join(related)
        + '</div></section>'
        + '<p class="data-line">' + c["data_line"] + ' '
        + _ext(hc["root"], hc["root_l"])
        + '.</p></main>'
    )
    jl = [
        breadcrumb_jsonld(lang, [
            (p["home_l"], p["home"]),
            ("ROB RUN", p["hub"]),
            (c["crumb"], canon),
        ]),
        {"@context": "https://schema.org", "@type": "Article",
         "headline": c["h1"], "description": c["desc"], "inLanguage": lang,
         "datePublished": "2026-12-11", "dateModified": "2026-12-11",
         "author": {"@type": "Organization", "name": "BuffForge", "url": BASE},
         "publisher": {"@type": "Organization", "name": "BuffForge", "url": BASE},
         "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + canon}},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [
             {"@type": "Question", "name": q,
              "acceptedAnswer": {"@type": "Answer", "text": a}}
             for q, a in c["faq"]]},
    ]
    return page(lang, c["title"], c["desc"], canon, alt, body, jsonld=jl,
                games=("rob-run",), tail=_script(c["sym"]))
