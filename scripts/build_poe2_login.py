#!/usr/bin/env python3
"""RU-only Path of Exile 2 login troubleshooting guide.

URL: /ru/path-of-exile-2/ne-zahodit-v-igru/
No English article. hreflang is ru + x-default on this URL.
The language switch goes to the English hub, not a missing EN page.

Checked 12 Dec 2026, after 1.0 opened at 22:00 MSK (11:00 AM PST):
- Launch hour and the 12-hour realm close are the figures already on
  the countdown page (Steam FAQ, 7 Dec 2026). This guide does not
  restate patch-note contents.
- https://ru.pathofexile.com/forum/view-thread/3933774
  Natalia_GGG, 27 May 2026, 17:59:12 on the forum page: Moscow gateway
  returns at the Return of the Ancients launch. WinMTR is required for
  connection reports. The standalone client patch error points at the
  workaround thread below. The figure is that post only, not the replies.
- https://ru.pathofexile.com/forum/view-thread/3884288
  Natalia_GGG, 7 Dec 2025: shortcut to PathOfExile2.exe with a space and
  --patching-server ru-patch.poecdn.com. Same thread, 30 Nov 2026: try a
  normal update without that parameter first; write to her if it still
  fails. Standalone client only.
- https://www.pathofexile.com/forum/view-thread/3906020
  English report of "Disconnected from patching server before patching
  completed". The same parameter is repeated in the thread. Not a second
  official announcement.
- https://www.pathofexile.com/forum/view-thread/3933770
  Official WinMTR guide. PoE 2 patch host named there: patch-poe2.poecdn.com.
- Steam discussion screenshot is the opening post only (псих, 23 Aug 2025,
  11:15pm), not an in-game dialog and not the replies:
  https://steamcommunity.com/app/2694490/discussions/0/598535552010309116/
- Do not tell readers to edit gateway_list.txt.
- Paid routing is a category comparison. No product is named.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import BASE, breadcrumb_jsonld, crumbs_html, page  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CANON = "/ru/path-of-exile-2/ne-zahodit-v-igru/"
HUB = "/ru/path-of-exile-2/"
COUNTDOWN = "/ru/path-of-exile-2/launch-countdown/"
GUIDE = "/ru/path-of-exile-2/1-0-full-release-guide/"

GGG_MOSCOW = "https://ru.pathofexile.com/forum/view-thread/3933774"
GGG_PATCH = "https://ru.pathofexile.com/forum/view-thread/3884288"
EN_PATCH = "https://www.pathofexile.com/forum/view-thread/3906020"
WINMTR = "https://www.pathofexile.com/forum/view-thread/3933770"
SUPPORT = "https://pathofexile2.com/support"
LIVE = "https://pathofexile2.com/news/1758"
STEAM_NEWS = "https://steamcommunity.com/app/2694490/announcements"
X_OFFICIAL = "https://x.com/pathofexile"
STEAM_POST = "https://steamcommunity.com/app/2694490/discussions/0/598535552010309116/"

TITLE = "PoE 2 не заходит в игру: ошибки входа и что проверить — BuffForge"
DESC = ("PoE 2 не заходит в игру в России: сервер, очередь, обновление, шлюз и сеть. "
        "Бесплатные проверки сначала, платные маршруты — по замеру. Сверка 12 дек. 2026.")
H1 = "Path of Exile 2 не заходит в игру: ошибки входа и подключения в России"
CRUMB = "Не заходит в игру"

PATCH_RU = "«Соединение с сервером обновлений было прервано до завершения процесса обновления. Повторите попытку!»"
PATCH_EN = "Disconnected from patching server before patching completed"
AUTH_RU = "«Ошибка подключения к серверу авторизации»"
AUTH_EN = "Unable to connect to login server"


def _a(href, label):
    return '<a href="%s">%s</a>' % (href, label)


def _ext(href, label):
    return '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (href, label)


def _shot(src, width, height, alt, caption, lazy):
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return (
        '<figure class="shot"><img src="%s" width="%d" height="%d" alt="%s"%s>'
        '<figcaption>%s</figcaption></figure>'
        % (src, width, height, alt, extra, caption)
    )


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


def _plain(html):
    text = re.sub(r"<[^>]+>", "", html)
    return re.sub(r"\s+", " ", text).strip()


def render():
    steam = _ext(STEAM_NEWS, "объявления Steam")
    xacc = _ext(X_OFFICIAL, "официальный X")
    countdown = _a(COUNTDOWN, "дату выхода PoE 2")
    moscow = _ext(GGG_MOSCOW, "сообщении от 27 мая 2026")
    patch = _ext(GGG_PATCH, "временном решении GGG")
    winmtr = _ext(WINMTR, "инструкции WinMTR")
    support = _ext(SUPPORT, "поддержку Path of Exile 2")
    live = _ext(LIVE, "Live Updates")
    hub = _a(HUB, "хабе Path of Exile 2")
    full = _a(GUIDE, "гайде по релизу 1.0")

    flow = _shot(
        "/assets/path-of-exile-2/ru-login-flow.svg", 720, 900,
        "Схема диагностики входа в Path of Exile 2: шаги 0–7 бесплатно, платный маршрут только при потерях до шлюза в ЕС.",
        "Схема диагностики, не интерфейс игры. Сначала шаги 0–7. Платный маршрут — только если хотспот или WinMTR показывают потери до шлюза в ЕС.",
        False,
    )
    ggg_cap = (
        "Скриншот официального сообщения на форуме GGG, не внутриигровое окно. "
        "Natalia_GGG, 27 мая 2026, 17:59:12, © Grinding Gear Games. "
        + _ext(GGG_MOSCOW, "Открыть тему") + "."
    )
    ggg_shot = _shot(
        "/assets/path-of-exile-2/ggg-moscow-gateway-post.webp", 922, 328,
        "Сообщение Natalia_GGG от 27 мая 2026: московский шлюз снова появится на запуске Path of Exile 2.",
        ggg_cap, True,
    )
    steam_cap = (
        "Скриншот обсуждения в сообществе Steam, не диалог ошибки в игре. "
        "Пост от 23 августа 2025, 11:15pm. "
        + _ext(STEAM_POST, "Открыть обсуждение") + "."
    )
    steam_shot = _shot(
        "/assets/path-of-exile-2/steam-ru-auth-error-post.webp", 640, 202,
        "Пост в обсуждениях Steam: игрок пишет, что при входе появляется ошибка подключения к серверу авторизации.",
        steam_cap, True,
    )

    lookup = (
        '<div class="table-scroll"><table class="fact-table">'
        '<thead><tr><th>Симптом</th><th>Этап</th><th>Шаги</th></tr></thead><tbody>'
        '<tr><td>%s / %s</td><td>Обновление клиента</td>'
        '<td><a href="#step-1">Шаг 1</a> и <a href="#step-4">шаг 4</a></td></tr>'
        '<tr><td>%s / %s</td><td>Вход / авторизация</td>'
        '<td><a href="#step-0">Шаг 0</a>, <a href="#step-3">шаг 3</a> и <a href="#step-5">шаг 5</a></td></tr>'
        '<tr><td>Бесконечная загрузка и возврат в меню входа / вылет из очереди через 1–2 минуты</td>'
        '<td>Очередь и шлюз</td>'
        '<td><a href="#step-2">Шаг 2</a>, <a href="#step-3">шаг 3</a> и <a href="#step-7">шаг 7</a></td></tr>'
        '</tbody></table></div>'
        % (PATCH_RU, PATCH_EN, AUTH_RU, AUTH_EN)
    )

    paid = (
        '<div class="table-scroll"><table class="fact-table">'
        '<tr><th>Бесплатные шаги 0–7</th><td>Первый выбор. Закрывают окно запуска, обновление, шлюз, свою сеть и замер. Денег не стоят.</td></tr>'
        '<tr><th>Оптимизатор маршрута (GPN)</th><td>Платная подписка. Меняет путь трафика игры до официальных серверов. Имеет смысл только при потерях до шлюза в ЕС. Техработы и очередь не снимает. Начните с короткого периода или пробного доступа и сверьте правила площадки и игры.</td></tr>'
        '<tr><th>Платный VPN с узлом в ЕС</th><td>Платная подписка. Другой общий выход в интернет, если узел ближе к европейскому шлюзу. Тот же предел: не чинит обслуживание GGG и очередь входа. Сначала короткий срок, затем сравнение того же шлюза с сервисом и без него.</td></tr>'
        '</table></div>'
    )

    faq = [
        ("Что проверить первым, если Path of Exile 2 не заходит?",
         "Порядок такой: окно запуска и очередь, затем обновление клиента, затем шлюз, затем домашняя сеть и маршрут. Платный сервис — последний и необязательный шаг."),
        ("1.0 уже вышла. Почему всё ещё нет входа?",
         "Запуск был 11 декабря 2026 в 22:00 МСК. Плановое окно до запуска закончилось. Сначала список в шаге 0: там только то, что GGG написали в %s. Откройте %s и %s. Очередь и статус серверов эта страница не оценивает."
         % (live, countdown, steam)),
        ("Ярлык с параметром патча подходит для Steam?",
         "Нет. Параметр из шага 4 относится только к отдельному ПК-клиенту. В Steam проверяйте файлы и регион загрузки. Сначала обычное обновление: 30 ноября 2026 GGG просили не использовать строку, если патч уже проходит сам. Текст — в %s."
         % patch),
        ("Московский шлюз пропал. Править список шлюзов в файлах игры?",
         "Нет. Шлюз меняется на экране входа: Options → Game → Gateway. Файл gateway_list.txt не редактируйте. В августе 2025 игроки не видели Москву в списке, а 27 мая 2026 GGG написали, что на запуске 1.0 шлюз снова появится — см. %s. Если пункта нет или он рвётся, выберите Стокгольм, Франкфурт или Амстердам."
         % moscow),
        ("Поможет ли платный VPN или ускоритель маршрута?",
         "Только если хотспот или WinMTR показывают потери вашего провайдера до шлюза в ЕС. Очередь и техработы GGG так не обходятся. Сравните категории в разделе платных вариантов и начните с короткого пробного срока. Продукт на этой странице не выбирается."),
        ("Куда писать, если шаги не помогли?",
         "Снимите маршрут по %s и откройте %s. Контекст дня запуска — в %s и на %s."
         % (winmtr, support, full, hub)),
    ]

    sources = [
        (GGG_MOSCOW, "Форум GGG — московский шлюз на запуске, 27 мая 2026"),
        (GGG_PATCH, "Форум GGG — временное решение ошибки сервера обновлений"),
        (EN_PATCH, "Форум GGG — Disconnected from patching server before patching completed"),
        (WINMTR, "Форум GGG — WinMTR и замер маршрута"),
        (SUPPORT, "Поддержка Path of Exile 2"),
        (LIVE, "GGG — Path of Exile 2 Full Release, Live Updates"),
        (STEAM_NEWS, "Объявления Steam, Path of Exile 2"),
        (X_OFFICIAL, "Официальный X Path of Exile"),
        (STEAM_POST, "Steam — обсуждение ошибки авторизации, 23 августа 2025"),
    ]

    related = [
        (HUB, "Хаб Path of Exile 2", "Инструменты и гайды по игре, включая релиз 1.0."),
        (COUNTDOWN, "PoE 2: дата выхода", "1.0 уже вышла 11 декабря 2026, 22:00 МСК. Размер загрузки и время запуска."),
        (GUIDE, "Гайд по релизу 1.0", "Что меняется в день запуска. Не про ошибки входа."),
    ]

    body = (
        '<main id="main" class="wrap narrow">'
        + crumbs_html("ru", [("Path of Exile 2", HUB), (CRUMB, None)])
        + '<h1 class="page-h1">' + H1 + '</h1>'
        + '<p class="page-lede">Сначала отделите техработы и очередь от клиента, затем смените шлюз, и только потом проверяйте сеть и маршрут. Платный VPN или оптимизатор маршрута уместен лишь если хотспот или WinMTR показывают потери до европейского шлюза.</p>'
        + '<p class="intro-note">Проверено 20 декабря 2026. В шаге 0 — формулировки GGG из Live Updates; диванный кооп на PlayStation сверен с патчем 1.0.0c.</p>'
        + '<div class="prose">'
        + '<p class="guide-jump"><a href="#lookup">Симптом</a><a href="#free">Бесплатные шаги</a><a href="#paid">Платные варианты</a><a href="#faq">Вопросы</a></p>'
        + '<div class="note-box"><h2>Что сделать сразу</h2>'
        + '<ol><li>Статус серверов и окно запуска.</li>'
        + '<li>Обновление клиента.</li>'
        + '<li>Шлюз.</li>'
        + '<li>Локальная сеть и маршрут.</li></ol>'
        + '<p>Платные сервисы идут после этих четырёх проверок и не заменяют их.</p></div>'
        + flow
        + '<h2 class="sec" id="lookup">Симптом, этап, шаги</h2>'
        + '<p>Найдите строку, которую показывает клиент. Ссылки ведут к шагам ниже, от простых к платным.</p>'
        + lookup
        + steam_shot
        + '<h2 class="sec" id="free">Бесплатные способы</h2>'
        + '<p>Пройдите шаги по порядку. Не начинайте с платного сервиса и не отключайте защиту компьютера.</p>'

        + '<h3 id="step-0">Шаг 0. Запуск уже прошёл. Что GGG написали в день старта</h3>'
        + '<p>1.0 вышла 11 декабря 2026 в 22:00 МСК. Миры закрывали за 12 часов до этого. Если входа нет сейчас, это уже не плановое окно.</p>'
        + '<p>В ' + live + ' GGG написали, без времени в открытом тексте:</p>'
        + '<ul class="guide-list">'
        + '<li>Path of Exile 2 полностью выпущена.</li>'
        + '<li>О вылетах знают и разбираются. Отдельно — вылеты PS5 при механиках лиги Conquerors.</li>'
        + '<li>Есть проблемы с патчем отдельного клиента. Загрузку клиента на Mac тоже разбирают.</li>'
        + '<li>На старте совместная игра на одном PS5 была временно отключена. Патч 1.0.0c снова включил вход в несколько аккаунтов для диванного коопа на PlayStation.</li>'
        + '<li>Хотфикс 1.0.0: исправлены 2 вылета клиента и 4 вылета инстанса.</li>'
        + '<li>Разбирают сообщения про Orb of Storm и Earthquake.</li>'
        + '<li>Следующий хотфикс: уведомления новобранцев Conquerors больше не появляются в Standard и Early Access; блокировка оружия больше не показывает недоступный третий набор; исправлены 6 вылетов инстанса и 2 вылета клиента.</li>'
        + '</ul>'
        + '<p>Записи дня запуска не говорят, что загрузка на Mac, патч отдельного клиента или вылеты PS5 на Conquerors уже починены. Патч 1.0.0c позже вернул диванный кооп с несколькими аккаунтами на PlayStation. Очереди и статуса серверов в тех записях нет.</p>'
        + '<p>Дальше откройте ' + countdown + ', ' + steam + ' и аккаунт ' + xacc + ', прежде чем менять шлюз или сеть.</p>'

        + '<h3 id="step-1">Шаг 1. Проверьте обновление</h3>'
        + '<p>Steam и отдельный ПК-клиент обновляются раздельно. В Steam откройте свойства игры и проверьте целостность файлов. Если загрузка патча стоит, смените регион загрузки Steam и запустите обновление снова.</p>'
        + '<p>В отдельном клиенте перезапустите лаунчер и дождитесь конца патча. Не обрывайте его посередине. Если видите ' + PATCH_RU + ' (' + PATCH_EN + '), переходите к шагу 4.</p>'

        + '<h3 id="step-2">Шаг 2. Если вы в очереди — не перезапускайте клиент</h3>'
        + '<p>Пока номер в очереди уменьшается, не закрывайте игру: новый запуск отправляет вас в хвост. Подождите.</p>'
        + '<p>Если через 1–2 минуты вас возвращает в меню входа, очередь не держится. Смените шлюз (шаг 3) и, если это повторяется, снимите маршрут (шаг 7).</p>'

        + '<h3 id="step-3">Шаг 3. Смените шлюз</h3>'
        + '<p>На экране входа откройте Options → Game → Gateway и выберите другой шлюз. Файл gateway_list.txt не редактируйте: список смотрите только в клиенте.</p>'
        + '<p>Доступность Москвы менялась. В августе 2025 игроки не видели московский шлюз в списке. 27 мая 2026 Natalia_GGG написала, что на запуске 1.0 он снова появится. Проверьте, есть ли Москва в вашем клиенте. Если пункта нет или соединение на нём рвётся, попробуйте Стокгольм, Франкфурт или Амстердам.</p>'
        + ggg_shot

        + '<h3 id="step-4">Шаг 4. Ошибка сервера обновлений в отдельном ПК-клиенте</h3>'
        + '<p>Этот шаг только для отдельного ПК-клиента. В Steam параметр ниже не используется: там остаются проверка файлов и регион загрузки из шага 1.</p>'
        + '<p>30 ноября 2026 Natalia_GGG попросила сначала обновиться без дополнительной строки: возможное исправление уже стоит. Ярлык нужен, только если обычный патч по-прежнему обрывается с текстом ' + PATCH_RU + '.</p>'
        + '<p>Официальный обход от 7 декабря 2025, в ' + patch + ':</p>'
        + '<ol class="setup">'
        + '<li><span class="t">Создайте ярлык</span>Правой кнопкой по PathOfExile2.exe → «Создать ярлык».</li>'
        + '<li><span class="t">Откройте свойства ярлыка</span>Поле, где уже указан путь к exe, у GGG названо Target / «Ярлык».</li>'
        + '<li><span class="t">Допишите параметр</span>В конце пути поставьте пробел и вставьте параметр целиком: '
        + '<code style="white-space:nowrap">--patching-server</code> '
        + '<code style="white-space:nowrap">ru-patch.poecdn.com</code>.</li>'
        + '<li><span class="t">Запускайте ярлык</span>Дальше открывайте игру этим ярлыком, не старым значком.</li>'
        + '</ol>'

        + '<h3 id="step-5">Шаг 5. Проверьте локальную сеть</h3>'
        + '<p>Подключите компьютер кабелем вместо Wi-Fi и перезапустите роутер. Затем раздайте интернет с телефона и зайдите в игру с того же ПК.</p>'
        + '<p>Если через хотспот вход есть, а через домашний канал нет, причина в маршруте провайдера. Если не пускает и с телефона, дело не в домашнем провайдере — вернитесь к шагам 0 и 3.</p>'

        + '<h3 id="step-6">Шаг 6. Добавьте игру в исключения</h3>'
        + '<p>Разрешите Path of Exile 2 в брандмауэре Windows и в антивирусе, чтобы они не резали соединение. Антивирус и системный брандмауэр не отключайте: достаточно исключения для игры.</p>'

        + '<h3 id="step-7">Шаг 7. Замерьте маршрут и напишите в поддержку</h3>'
        + '<p>WinMTR бесплатен. В ' + winmtr + ' для сервера обновлений PoE 2 указан адрес patch-poe2.poecdn.com, а адрес игрового инстанса берут из лога клиента. Подождите несколько минут и сохраните результат.</p>'
        + '<p>Потери, которые не доходят до конца маршрута, часто значат, что узел молчит на ICMP, а не что игра недоступна. Если потери держатся до конца, приложите замер к обращению в ' + support + '.</p>'

        + '<h2 class="sec" id="paid">Платные варианты</h2>'
        + '<p>Имеют смысл только после шагов 0–7 и только если хотспот или WinMTR показывают потери или странный маршрут до шлюза в ЕС. Обслуживание серверов GGG и очередь входа они не исправляют.</p>'
        + paid
        + '<div class="note-box amber"><p>Подписка стоит денег. Возьмите короткий период или пробный доступ и сравните один и тот же шлюз с сервисом и без него. Перед оплатой проверьте правила площадки, где куплена игра, и условия самой игры.</p></div>'
        + '<p>Страница не выбирает сервис и не ставит одну платную категорию выше другой. Если замер чистый, оставьте маршрут как есть.</p>'

        + '<section class="faq" id="faq"><h2 class="sec">Короткие ответы</h2>'
        + _faq_html(faq)
        + '</section>'
        + '<h2 class="sec" id="sources">Источники</h2><ul>'
        + "".join("<li>%s</li>" % _ext(href, label) for href, label in sources)
        + '<li>' + _a(HUB, "BuffForge — инструменты и гайды Path of Exile 2") + '</li>'
        + '<li>' + _a(COUNTDOWN, "BuffForge — дата выхода PoE 2") + '</li>'
        + '<li>' + _a(GUIDE, "BuffForge — гайд по релизу 1.0") + '</li>'
        + '</ul></div>'
        + '<section class="related"><h2>Ещё по Path of Exile 2</h2><div class="related-grid">'
        + "".join('<a class="rel" href="%s"><b>%s</b><span>%s</span></a>' % item for item in related)
        + '</div></section>'
        + '<p class="data-line">Сверка 12 декабря 2026. BuffForge — независимый фанатский проект и не связан с Grinding Gear Games.</p>'
        + '</main>'
    )

    jl = [
        breadcrumb_jsonld("ru", [
            ("Главная", "/ru/"),
            ("Path of Exile 2", HUB),
            (CRUMB, CANON),
        ]),
        {"@context": "https://schema.org", "@type": "Article",
         "headline": H1, "description": DESC, "inLanguage": "ru",
         "datePublished": "2026-12-11", "dateModified": "2026-12-20",
         "author": {"@type": "Organization", "name": "BuffForge", "url": BASE},
         "publisher": {"@type": "Organization", "name": "BuffForge", "url": BASE},
         "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + CANON}},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [
             {"@type": "Question", "name": q,
              "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}}
             for q, a in faq]},
    ]
    return page("ru", TITLE, DESC, CANON, {"ru": CANON}, body, jsonld=jl,
                switch_path="/path-of-exile-2/", games=("path-of-exile-2",))


def main():
    if not (145 <= len(DESC) <= 158):
        raise SystemExit("meta description length %d is outside 145–158" % len(DESC))
    out = os.path.join(ROOT, "ru/path-of-exile-2/ne-zahodit-v-igru/index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(render())
    print("wrote", "ru/path-of-exile-2/ne-zahodit-v-igru/index.html")


if __name__ == "__main__":
    main()
