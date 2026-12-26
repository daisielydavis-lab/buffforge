#!/usr/bin/env python3
"""Re-skin legacy tool pages into the unified shell (spec sections 8, 13).

Run:  cd <repo root> && python3 scripts/transform_legacy.py
- AION 2 tracker (EN + RU): original countdown / checklist / localStorage
  logic is preserved VERBATIM — only the <head>, CSS, header and footer
  change. Google Fonts links are removed; the tracker now uses
  assets/site.css (.tracker styles, light shell only).
- GTA 6 Wanted Evidence Helper moved out 2026-11-23: it is now a live
  tool built by scripts/build_wanted_level.py (same URL).
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import (EMAIL, breadcrumb_jsonld, crumbs_html, page)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TRACKER_SRC = os.path.join(ROOT, "scripts", "legacy", "aion-2-daily-tracker.html")
# NOTE: these are the pre-shell artifact originals (git 92c3234). The transform
# reads them, never the generated pages — so re-running is idempotent.


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", rel)


def extract_script(html):
    # Longest inline script wins: the tool JS, not the small shell helpers.
    scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
    assert scripts, "no inline script found"
    return max(scripts, key=len)


def extract_main(html):
    m = re.search(r"<main[^>]*>(.*?)</main>", html, re.S)
    assert m, "no <main> found"
    return m.group(1)


def replace_block(script, varname, new_js_literal):
    """Replace `var NAME = [...];` (possibly multiline) with a new literal."""
    pat = re.compile(r"var %s = \[.*?\n        \];" % varname, re.S)
    assert pat.search(script), "block %s not found" % varname
    return pat.sub("var %s = %s;" % (varname, new_js_literal), script, count=1)


# ---------------------------------------------------------------- tracker
def tracker_body_en():
    html = read(TRACKER_SRC)
    m = re.search(r"    <div class=\"wrap\">(.*?)    </div>\n\n    <script>", html, re.S)
    assert m, "tracker wrap not found"
    inner = m.group(1)
    inner = inner.replace(
        '<p class="disclaimer"><strong>Disclaimer:</strong>',
        '<p><strong>Spotted a wrong number?</strong> Email '
        '<a href="mailto:%s">%s</a> with the page and the number.</p>\n        '
        '<p class="disclaimer"><strong>Disclaimer:</strong>' % (EMAIL, EMAIL))
    return inner


RU_DAILY = [
    {"id": "duty", "name": "Ежедневные задания",
     "detail": "<strong>5</strong> платных выполнений в день. Единственный счётчик, который <strong>нельзя накопить</strong>, — используйте или потеряете.",
     "chips": [["scope", "На сервер"], ["refill", "Обновляется при сбросе"], ["nobank", "Не копится"]]},
    {"id": "odyl", "name": "Эфирная энергия",
     "detail": "Восстанавливается <strong>+15 каждые 3 часа</strong> (120 в день). Траты на кубы подземелий — <strong>40 за получение</strong>.",
     "chips": [["cap", "Лимит 560 · 840 с подпиской"]]},
    {"id": "nightmare-daily", "name": "Кошмар",
     "detail": "<strong>2 попытки</strong> в день, неиспользованные попытки накапливаются.",
     "chips": [["cap", "Копится до 14"]]},
    {"id": "shugo", "name": "Ключи фестиваля Шуго",
     "detail": "<strong>+3 ключа</strong> в день.",
     "chips": [["scope", "На сервер"], ["cap", "Лимит 12 · 21 с подпиской"], ["verify", "Проверьте в игре — трекеры расходятся (другой указывает 28/56)"]]},
    {"id": "invasion", "name": "Вторжение измерений",
     "detail": "<strong>1 ключ награды</strong> в день.",
     "chips": [["scope", "Общий на сервер"], ["cap", "Копится до 7"]]},
    {"id": "conquest-daily", "name": "Счётчик наград завоевания",
     "detail": "Восстанавливается <strong>+1 каждые 8 часов</strong>.",
     "chips": [["cap", "Лимит 21"], ["verify", "Проверьте в игре — трекеры расходятся (другой указывает 2/день, лимит 14)"]]},
    {"id": "transcendence-daily", "name": "Счётчик наград превосходства",
     "detail": "Восстанавливается <strong>+1 каждые 12 часов</strong>.",
     "chips": [["cap", "Лимит 14"]]},
    {"id": "gathering", "name": "Собирательство",
     "detail": "<strong>1000 сборов</strong> в день.",
     "chips": [["scope", "На сервер"]]},
]

RU_WEEKLY = [
    {"id": "ludra", "name": "Кузница Бездны — Лудра",
     "detail": "Рейд святилища, 10 игроков. <strong>4 попытки</strong>, <strong>1 награда за убийство</strong> на персонажа. Уровень предметов <strong>2800</strong> обычный / <strong>3000</strong> сложный. Сундук стоит <strong>40 эфирной энергии</strong>. Лимит времени — 2 часа (патч 11 ноября).",
     "chips": [["scope", "На персонажа"]]},
    {"id": "ascension", "name": "Испытание восхождения",
     "detail": "<strong>3 входа</strong> в неделю.", "chips": []},
    {"id": "abyss-time", "name": "Время в Бездне",
     "detail": "<strong>7 часов</strong> Нижняя Решанта · <strong>7 часов</strong> Средняя Решанта · <strong>3 часа</strong> Внешняя Решанта.",
     "chips": []},
    {"id": "boss-kills", "name": "Финальные боссы завоевания и превосходства",
     "detail": "Завоевание: <strong>35 убийств</strong> в неделю. Превосходство: <strong>28 убийств</strong> в неделю.",
     "chips": []},
    {"id": "fissure", "name": "Подземелье — Неизвестный разлом",
     "detail": "<strong>14 входов</strong> в неделю.",
     "chips": [["scope", "Общий на сервер"]]},
    {"id": "nightmare-shop", "name": "Магазин Кошмара",
     "detail": "Кодекс души <strong>×5</strong> в неделю · Кодекс души: сброс <strong>×3</strong> в неделю.",
     "chips": []},
    {"id": "sync-stones", "name": "Еженедельные задания — камни синхронизации",
     "detail": "Максимум <strong>3 камня синхронизации</strong> в неделю (патч 11 ноября).",
     "chips": []},
    {"id": "unclaimed", "name": "Незабранные заходы в подземелья",
     "detail": "<strong>10</strong> в неделю. Выход из подземелья без получения куба тратит один заход.",
     "chips": [["scope", "На сервер"]]},
]

RU_EVENTS = [
    {"name": "Открытие Dying Dramata’s Nest",
     "detail": "Подземелье второй волны 2 сезона (Normal 180K CP / Hard 220K CP).",
     "endsLabel": "Открывается 23 декабря 2026 (10:00 МСК)",
     "end": "Date.UTC(2026, 11, 23, 7, 0, 0)"},
    {"name": "Middle Abyss и Abyss Outland",
     "detail": "Наземный слой Middle Abyss (~200K CP) и королевская битва Abyss Outland на 100 игроков (45+ ур.).",
     "endsLabel": "Открывается 30 декабря 2026 (10:00 МСК)",
     "end": "Date.UTC(2026, 11, 30, 7, 0, 0)"},
    {"name": "Подарочный код SEASON2CELEBRATION",
     "detail": "Активируйте в игре: Abyssal Forge Voucher ×1, Sync Stone (Unique) ×5, Key: Hidden Cube ×5, Growth Pet Chest ×20 и др. (награды привязаны).",
     "endsLabel": "Действует до техработ 10 марта 2027",
     "end": "Date.UTC(2027, 2, 10, 7, 0, 0)"},
    {"name": "Монеты 2 сезона и Daeva Pass",
     "detail": "Oath Coins и Daeva Pass Shop Coins 2 сезона действуют до окончания сезона.",
     "endsLabel": "Действует до 10 марта 2027",
     "end": "Date.UTC(2027, 2, 10, 7, 0, 0)"},
]


def js_literal_with_dates(items):
    """JSON-dump items, but keep Date.UTC(...) expressions as raw JS."""
    parts = []
    for it in items:
        fields = []
        for k, v in it.items():
            if k == "end":
                fields.append('"end": %s' % v)
            else:
                fields.append('%s: %s' % (json.dumps(k, ensure_ascii=False),
                                          json.dumps(v, ensure_ascii=False)))
        parts.append("{" + ", ".join(fields) + "}")
    return "[\n          " + ",\n          ".join(parts) + "\n        ]"


def tracker_ru_script():
    script = extract_script(read(TRACKER_SRC))
    script = replace_block(script, "DAILY", json.dumps(RU_DAILY, ensure_ascii=False))
    script = replace_block(script, "WEEKLY", json.dumps(RU_WEEKLY, ensure_ascii=False))
    script = replace_block(script, "EVENTS", js_literal_with_dates(RU_EVENTS))
    script = script.replace('"aion2-tracker-daily-v1"', '"aion2-tracker-daily-v1-ru"')
    script = script.replace('"aion2-tracker-weekly-v1"', '"aion2-tracker-weekly-v1-ru"')
    script = script.replace('date.toLocaleString(undefined, opts)',
                            'date.toLocaleString("ru-RU", opts)')
    script = script.replace('"Ended"', '"Завершено"')
    script = script.replace("'<span class=\"unit\">h left</span>'", "'<span class=\"unit\">ч осталось</span>'")
    script = script.replace("'<span class=\"unit\">m left</span>'", "'<span class=\"unit\">мин осталось</span>'")
    script = script.replace("'<span class=\"unit\">h</span>' + pad(m) + '<span class=\"unit\">m left</span>'",
                            "'<span class=\"unit\">ч</span>' + pad(m) + '<span class=\"unit\">мин осталось</span>'")
    script = script.replace("'<span class=\"unit\">s left</span>'", "'<span class=\"unit\">с осталось</span>'")
    script = script.replace("'<span class=\"unit\">d</span>'", "'<span class=\"unit\">д</span>'")
    script = script.replace("'<span class=\"unit\">h</span>'", "'<span class=\"unit\">ч</span>'")
    script = script.replace("'<span class=\"unit\">m</span>'", "'<span class=\"unit\">мин</span>'")
    script = script.replace("'<span class=\"unit\">s</span>'", "'<span class=\"unit\">с</span>'")
    return script


def tracker_ru_body():
    return """
      <header>
        <p class="kicker">Глобальные серверы · NA / EU / SA / Азия</p>
        <h1>Трекер ежедневных и еженедельных заданий AION 2</h1>
        <p class="lede">Все ежедневные и еженедельные счётчики, важные на 45 уровне, с живым обратным отсчётом до сброса. Отмечайте выполненное — галочки сохраняются на этом устройстве и сами сбрасываются после сброса.</p>
        <span class="stamp">Обновлено 16 декабря 2026 · Старт 2 сезона</span>
      </header>

      <div class="resets">
        <div class="reset-card">
          <p class="label">До ежедневного сброса</p>
          <p class="count" id="daily-count">—</p>
          <p class="reset-meta">Сброс <strong>в 10:00 МСК (07:00 UTC)</strong> каждый день · ваше время: <strong id="daily-local">—</strong></p>
        </div>
        <div class="reset-card">
          <p class="label">До еженедельного сброса</p>
          <p class="count" id="weekly-count">—</p>
          <p class="reset-meta">Сброс <strong>в среду в 10:00 МСК (07:00 UTC)</strong> · ваше время: <strong id="weekly-local">—</strong></p>
          <p class="maint-note">Еженедельное техобслуживание начинается примерно за 30 минут до сброса в среду.</p>
        </div>
      </div>

      <section aria-labelledby="daily-h">
        <div class="section-head">
          <h2 id="daily-h">Ежедневные задания</h2>
          <span class="progress-text"><b id="daily-done">0</b> из 8 выполнено</span>
        </div>
        <div class="progress-bar" role="progressbar" aria-label="Прогресс за день" aria-valuemin="0" aria-valuemax="8" aria-valuenow="0" id="daily-bar-wrap"><div class="progress-fill" id="daily-bar"></div></div>
        <p class="section-note">Все счётчики ниже сбрасываются в 10:00 МСК (07:00 UTC). Лимиты — для персонажа 45 уровня, по данным трекеров из клиента; где трекеры расходятся, строка помечена, чтобы вы сверились в игре.</p>
        <p class="section-note"><strong>Обновление 2 сезона (16 декабря):</strong> Экспедиции, Transcendence, Sanctuary и Ascension Trial перешли с уровня предметов на проверку <strong>Combat Power</strong> (Cradle of Nihility: 180K Normal / 220K Hard; Submerged Life Temple 1–2: 180K / 210K). Заряженная Odyle Energy и билеты подземелий перенесены из 1 сезона. <a href="/ru/aion-2/season-2-guide/">Полный гайд по 2 сезону →</a></p>
        <ul class="list" id="daily-list"></ul>
      </section>

      <section aria-labelledby="weekly-h">
        <div class="section-head">
          <h2 id="weekly-h">Еженедельные задания</h2>
          <span class="progress-text"><b id="weekly-done">0</b> из 8 выполнено</span>
        </div>
        <div class="progress-bar" role="progressbar" aria-label="Прогресс за неделю" aria-valuemin="0" aria-valuemax="8" aria-valuenow="0" id="weekly-bar-wrap"><div class="progress-fill" id="weekly-bar"></div></div>
        <p class="section-note">Всё здесь сбрасывается в среду в 10:00 МСК (07:00 UTC) — в тот же момент, что и ежедневный сброс этого дня. Недельные лимиты убийств боссов — это не лимит открытий кубов экспедиций и превосходства, о котором сказано выше.</p>
        <ul class="list" id="weekly-list"></ul>
      </section>

      <section aria-labelledby="events-h">
        <div class="section-head">
          <h2 id="events-h">Активные события</h2>
        </div>
        <p class="section-note">Актуальное расписание 2 сезона по официальному превью NCSoft от 11 декабря 2026. «Зимнее приветствие Атреи» и «Клятва рассвета» завершились с техработами 16 декабря; незабранные награды пропуска дэва придут почтой. День посещаемости и событий по-прежнему меняется в 11:00 МСК (08:00 UTC).</p>
        <ul class="events" id="event-list"></ul>
      </section>

      <footer>
        <div class="footnotes">
          <p><strong>Посещаемость меняется позже.</strong> NC никогда не публиковала единого времени сброса: счётчики подземелий и контента сбрасываются в 10:00 МСК (07:00 UTC), а внутриигровой день посещаемости и событий меняется на час позже — в <strong>11:00 МСК (08:00 UTC)</strong>.</p>
          <p><strong>В других регионах иначе.</strong> Серверы Кореи и Тайваня сбрасываются в другое время (05:00 по серверному времени). Эта страница отслеживает только глобальный сервис.</p>
          <p><strong>Нашли неверную цифру?</strong> Напишите на <a href="mailto:%s">%s</a>, указав страницу и цифру.</p>
        </div>
        <div class="sources">
          <p>Источники</p>
          <ul>
            <li><a href="https://aion2.plaync.com/en-us/board/update/view?articleId=6b0fd000aeebab965ff06ba5" target="_blank" rel="noopener">патчноуты NC от 2 декабря 2026</a> — текущие события</li>
            <li><a href="https://timesaver.gg" target="_blank" rel="noopener">timesaver.gg</a> — гайд по сбросам</li>
            <li><a href="https://metabot.gg" target="_blank" rel="noopener">metabot.gg</a> — эндгейм-гайд</li>
            <li><a href="https://www.ncsoft.com/en/games/aion2" target="_blank" rel="noopener">официальный сайт AION 2</a> — официальная страница игры</li>
            <li><a href="https://game8.co" target="_blank" rel="noopener">Game8</a> — гайд по сбросам</li>
          </ul>
        </div>
        <p class="disclaimer"><strong>Дисклеймер:</strong> счётчики — по данным трекеров из клиента, а не по заявлению NC. NC никогда не публиковала единого времени сброса — всегда сверяйтесь в игре. День посещаемости и событий меняется в 11:00 МСК (08:00 UTC), на час позже счётчиков контента.</p>
      </footer>
""" % (EMAIL, EMAIL)


def tracker_page(lang):
    home = "Home" if lang == "en" else "Главная"
    home_path = "/" if lang == "en" else "/ru/"
    hub_path = "/aion-2/" if lang == "en" else "/ru/aion-2/"
    if lang == "en":
        title = "AION 2 Daily & Weekly Tracker — BuffForge"
        desc = ("Live countdowns to the daily reset (07:00 UTC) and the Wednesday weekly "
                "reset for AION 2 global servers. Tick duties off — they clear themselves at reset.")
        name = "Daily & Weekly Tracker"
        body_inner = tracker_body_en()
        script = extract_script(read(TRACKER_SRC))
    else:
        title = "Трекер ежедневных и еженедельных заданий AION 2 — BuffForge"
        desc = ("Живой обратный отсчёт до ежедневного сброса (10:00 МСК) и еженедельного "
                "сброса в среду для глобальных серверов AION 2. Отмечайте задания — галочки сбрасываются сами.")
        name = "Трекер ежедневных и еженедельных заданий"
        body_inner = tracker_ru_body()
        script = tracker_ru_script()
    canon = "/aion-2/daily-tracker/" if lang == "en" else "/ru/aion-2/daily-tracker/"
    alt = {"en": "/aion-2/daily-tracker/", "ru": "/ru/aion-2/daily-tracker/"}
    jl = [breadcrumb_jsonld(lang, [(home, home_path), ("AION 2", hub_path), (name, canon)]),
          {"@context": "https://schema.org", "@type": "WebApplication",
           "name": name, "url": "https://buffforge.com" + canon, "inLanguage": lang,
           "applicationCategory": "GameApplication", "operatingSystem": "Any modern browser",
           "offers": {"@type": "Offer", "price": "0"}}]
    aion_fig = ('<section style="margin:28px 0 12px"><h2 style="font-size:20px;margin:0 0 10px">' + ('Как задания Duty и таймер сброса выглядят в игре' if lang == 'ru' else 'How Daily Duty Missions & Reset Timers Look In-Game') + '</h2><figure style="margin:0;background:#fff;border:1px solid var(--line,#e2e8f0);border-radius:14px;overflow:hidden;width:100%"><img src="/assets/aion-2/duty-daily-reset-ui.webp" alt="' + ('Окно ежедневных заданий Duty в AION 2: лимит 3/5 и таймер сброса 4 ч 30 мин' if lang == 'ru' else 'AION 2 Duty Mission screen showing 3/5 Per Server Daily Completion, Reset 4h 30min timer, and Daily Refresh button') + '" width="996" height="698" loading="lazy" style="display:block;width:100%;height:auto"><figcaption style="padding:12px 14px;font-size:13px;line-height:1.55;color:#475569"><strong style="display:block;color:#0f172a;margin-bottom:3px">' + ('Вкладка Duty → Mission: дневной лимит (3/5) и обратный отсчёт сброса' if lang == 'ru' else 'Duty → Mission Tab: Per-Server Daily Completion (3/5) & Reset Timer') + '</strong>'+ ('В нижней левой части окна Duty отображаются выполненные на сервере задания (3/5) и оставшееся время до ежедневного сброса (07:00 UTC / 10:00 МСК).' if lang == 'ru' else 'The bottom-left of the in-game Duty panel tracks per-server daily completions (3/5) and counts down directly to the 07:00 UTC daily reset shown in the tracker above.')+ '</figcaption></figure></section>')
    body = ('<main id="main" class="wrap">%s<div class="tracker">%s</div></main>'
            % (crumbs_html(lang, [("AION 2", hub_path), (name, None)]), body_inner))
    en_tracker_extra = ""
    if lang == "en":
        en_tracker_extra = (
            '<section class="hub-section" id="tracker-guide" style="margin:28px 0">'
            '<p class="sec-label">Static Reset Reference</p>'
            '<h2>AION 2 Daily &amp; Weekly Reset Schedule (Fallback Summary)</h2>'
            '<p>If JavaScript is disabled or still loading, use this static baseline for AION 2 global servers: '
            '<strong>Daily Reset: 07:00 UTC</strong> every day, and <strong>Weekly Reset: Wednesday 07:00 UTC</strong>. '
            'The tracker above groups tasks under <strong>Daily Tasks</strong> and <strong>Weekly Tasks</strong> so you can clear expiring duties before the next 07:00 UTC rollover.</p>'
            '<div style="overflow-x:auto;margin:14px 0">'
            '<table style="width:100%;border-collapse:collapse;background:#fff;border:1px solid #e2e8f0;border-radius:12px;font-size:14px">'
            '<thead><tr style="background:#f8fafc"><th style="padding:9px 12px;text-align:left;border-bottom:1px solid #e2e8f0">Group</th><th style="padding:9px 12px;text-align:left;border-bottom:1px solid #e2e8f0">Task</th><th style="padding:9px 12px;text-align:left;border-bottom:1px solid #e2e8f0">Tracked Limit / Cadence (Checked Dec 26, 2026)</th></tr></thead><tbody>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Daily (07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Duty Missions</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">5 paid/day (per server, no banking)</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Daily (07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Odyle Energy</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">+15 every 3h (120/day; cap 560 / 840 Membership)</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Daily (07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Nightmare</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">2 attempts/day (banks up to 14)</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Daily (07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Shugo Festival keys</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">+3 keys/day (per server; verify cap in-game)</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Daily (07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Dimensional Invasion</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">1 reward key/day (shared per server, banks to 7)</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Daily (07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Conquest / Transcendence reward count</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Regenerates daily (verify exact cap in-game)</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Daily (07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Gathering</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Daily allowance resets at 07:00 UTC</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Weekly (Wed 07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Abyssal Forge — Ludra</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">4 attempts, 1 rewarded kill/char (40 Odyle)</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Weekly (Wed 07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Ascension Trial</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">3 entries/week</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Weekly (Wed 07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Abyss time</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">7h Lower · 7h Middle · 3h Outer Reshanta</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Weekly (Wed 07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Conquest &amp; Transcendence final-boss kills</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">35 Conquest · 28 Transcendence / week</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Weekly (Wed 07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Daily Dungeon — Unknown Fissure</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">14 entries/week (shared per server)</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Weekly (Wed 07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Nightmare shop</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Soul Codex ×5 · Reset ×3 / week</td></tr>'
            '<tr><td style="padding:8px 12px;border-bottom:1px solid #eef2f6"><strong>Weekly (Wed 07:00 UTC)</strong></td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Weekly quests — Sync Stones</td><td style="padding:8px 12px;border-bottom:1px solid #eef2f6">Max 3 Sync Stones / week</td></tr>'
            '<tr><td style="padding:8px 12px"><strong>Weekly (Wed 07:00 UTC)</strong></td><td style="padding:8px 12px">Unclaimed dungeon runs</td><td style="padding:8px 12px">Clear before Wed 07:00 UTC reset</td></tr>'
            '</tbody></table></div>'
            '<p style="font-size:13px;color:#475569">Official references: <a href="https://aion2.plaync.com/en-us/board/update/view?articleId=6b0fd000aeebab965ff06ba5" target="_blank" rel="noopener noreferrer">NC Update Notice</a> · <a href="https://www.ncsoft.com/en/games/aion2" target="_blank" rel="noopener noreferrer">NCSOFT AION 2</a> (checked Dec 26, 2026).</p>'
            '<p><strong>Season 2</strong> went live on <strong>December 16, 2026</strong> with the new <strong>Brawler</strong> class. '
            'When you finish daily runs and plan to list gear or drops for Kinah, remember that the <strong>World Market</strong> opened on <strong>November 25, 2026</strong> for membership players with <strong>10 daily listing slots</strong> and a <strong>20% sales tax</strong>. '
            'Check exact net payout and break-even prices on the <a href="/aion-2/market-tax-calculator/">AION 2 World Market 20% Tax Calculator</a> before posting an item, or browse the full <a href="/aion-2/">AION 2 tools hub</a> for all active guides and utilities.</p>'
            '<p><strong>Local storage notice:</strong> Checkmarks are saved strictly inside your browser with no account required. Clearing browser cache, opening an incognito window, or switching to another device will reset your saved progress.</p>'
            '<p>Tracking another game on BuffForge? Remember that reset windows differ by title, so bookmark the <a href="/aion-2/daily-tracker/">AION 2 Daily &amp; Weekly Tracker</a> directly in your main browser profile rather than a private session so your daily and weekly checklist stays intact across visits.</p>'
            '</section>'
            '<section class="hub-section faq hub-faq" id="faq" style="margin:12px 0 28px">'
            '<p class="sec-label">Questions</p>'
            '<h2>AION 2 Daily &amp; Weekly Tracker FAQ</h2>'
            '<details open><summary><h3>What time are the daily and weekly resets on AION 2 global servers?</h3></summary>'
            '<p>Daily resets occur at <strong>07:00 UTC</strong> every day. Weekly resets occur every <strong>Wednesday at 07:00 UTC</strong>. The countdown cards at the top of this page automatically convert both times to your local device clock.</p></details>'
            '<details><summary><h3>Will my saved checkboxes disappear if I clear cache or switch devices?</h3></summary>'
            '<p>Yes. Progress is stored locally in your browser without an account system. Clearing browser cache, using incognito/private browsing, or opening the tracker on another device will reset your checkmarks.</p></details>'
            '<details><summary><h3>How does the World Market relate to my daily routine?</h3></summary>'
            '<p>Opened on November 25, 2026 for membership players with 10 daily listing slots, the World Market deducts a 20% sales tax. Before listing drops from your daily tasks, calculate net Kinah (<code>price × 0.8</code>) on the <a href="/aion-2/market-tax-calculator/">AION 2 World Market Tax Calculator</a>.</p></details>'
            '</section>'
        )
    body = body.replace('</div></main>', aion_fig + en_tracker_extra + '</div></main>', 1)
    return page(lang, title, desc, canon, alt, body, jsonld=jl,
                games=("aion-2",), tail="<script>%s</script>\n" % script)


def main():
    write("aion-2/daily-tracker/index.html", tracker_page("en"))
    write("ru/aion-2/daily-tracker/index.html", tracker_page("ru"))
    print("legacy transform done")


if __name__ == "__main__":
    main()
