#!/usr/bin/env python3
"""Builds the AstroDiary landing page into ../site for cs (/), en (/en/) and es (/es/).

Run:  python3 landing/src/build.py
Edit copy in COPY below, store links in CONFIG. Output is plain static HTML.
"""
import json
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from funnel_copy import FUNNEL  # noqa: E402
from legal_copy import LEGAL, OTHER_LANG_LABEL  # noqa: E402

CONFIG = {
    "domain": "https://astro-diary.com",
    # TODO: replace with the real store URLs once the listings exist.
    "app_store": "#app-store",
    "google_play": "#google-play",
    # TODO: replace with the real legal pages.
    # Operator named in the privacy policy and terms (from build-and-build.com).
    "operator": {"company": "BuildAndBuild OÜ", "address": "Sepapaja tn 6, 11415 Tallinn, Estonia",
                 "regcode": "17378955", "email": "contact@build-and-build.com"},
    "legal_date": {"cs": "29. listopadu 2026", "en": "29 November 2026", "es": "29 de noviembre de 2026"},
    "year": "2026",
    # RevenueCat Web Billing. apiKey = the Web Billing app's PUBLIC key (dashboard → Apps → Web).
    # Empty key: the paywall shows the placeholder "prices" below and "buy" continues in the app.
    # With a key: live plans/prices/trial come from the offering (packages $rc_annual and $rc_monthly).
    "revenuecat": {"apiKey": "", "offering": "", "sdk": "1.74.0"},
    # Fallback prices, shown only when no RevenueCat key is set. PLACEHOLDERS to confirm.
    "prices": {
        "cs": {"locale": "cs-CZ", "currency": "CZK", "yearly": 1190, "monthly": 249},
        "en": {"locale": "en-US", "currency": "USD", "yearly": 49.99, "monthly": 9.99},
        "es": {"locale": "es-ES", "currency": "EUR", "yearly": 49.99, "monthly": 9.99},
    },
}
FUNNEL_DIR = {"cs": "mapa/", "en": "chart/", "es": "carta/"}
# The chart funnel + Plus web paywall is parked for now: the match result button goes to the stores instead.
# Set to True to publish /mapa/, /en/chart/, /es/carta/ again (and point the button back at them in match.js).
FUNNEL_ENABLED = False

LANGS = ["cs", "en", "es"]
PATHS = {"cs": "", "en": "en/", "es": "es/"}

COPY = {
"cs": dict(
    locale="cs_CZ", lang_name="CZ",
    title="AstroDiary – váš denní horoskop a hvězdný deník",
    desc="Denní horoskop z vaší vlastní hvězdné mapy, deník, který si pamatuje oblohu, a jak ladíte s lidmi, na kterých vám záleží. Pro iPhone a Android.",
    h1="Objevte, co o vás <em>prozrazují hvězdy.</em>",
    lead="Každé ráno váš den přečtený z vaší vlastní hvězdné mapy. A k tomu, jak ladíte s lidmi, na kterých vám záleží.",
    fine="Bez registrace. Váš deník zůstává zdarma, navždy.",
    as_small="Stáhnout v", gp_small="Nyní na",
    # hero phone
    ph_alt="Hlavní obrazovka aplikace AstroDiary: dnešní den, fáze Měsíce a doporučení na dnešek",
    ph_date="pondělí 7. prosince", ph_hello="Dobré ráno, Evo",
    ph_title="Den, kdy jdete vlastní cestou", ph_sub="Dnes vás vede Slunce ve Lvu",
    ph_l1="Zaměřte se na", ph_t1="Rozhovor, který dlouho odkládáte",
    ph_l2="Dejte si pozor na", ph_t2="Ukvapené zprávy pozdě večer",
    tabs=["Dnes", "Deník", "Lidé", "Vy"],
    sec_label="Co v aplikaci najdete", sec_h2="Všechno, k čemu se budete rádi vracet",
    # features
    f1_h="Váš den, přečtený z vaší hvězdné mapy",
    f1_p="Každé ráno dostanete horoskop jen pro sebe: na co se zaměřit, čemu dát prostor a kde zpomalit. Vychází z polohy planet ve chvíli vašeho narození a z dnešní oblohy.",
    f1_ticks=["Krátké shrnutí na celý den", "Fáze Měsíce a co se právě děje na obloze", "Večer se můžete ohlédnout, jak den dopadl"],
    f1_r=[("☽", "Měsíc dorůstá ve Štíru", "Dobrý čas dotáhnout rozdělanou věc"),
          ("♀", "Venuše vám přeje", "Laskavé slovo dnes otevře dveře"),
          ("☿", "Merkur zpomaluje", "Důležité zprávy si přečtěte dvakrát")],
    f2_h="Pár řádků každý večer",
    f2_p="Zapište si, jak se cítíte, co se povedlo a co se vám zdálo. Deník si ke každému dni pamatuje fázi Měsíce i dění na obloze, a časem v něm uvidíte svůj vlastní rytmus.",
    f2_ticks=["Váš deník zůstává zdarma, navždy", "Patří jen vám, nikdo jiný ho nečte"],
    f2_e=[("čtvrtek 3. 12.", "☽", "Dlouhá procházka po práci. Konečně jsem zavolala mámě a bylo to moc hezké.", ["klid", "vděčnost"]),
          ("středa 2. 12.", "☽", "Zdál se mi sen o moři. Ráno jsem měla spoustu energie.", ["radost"])],
    f3_h="Jak ladíte s lidmi, na kterých vám záleží",
    f3_p="Přidejte partnera, kamarádku, kolegu nebo maminku. Uvidíte, v čem si rozumíte a v čem se krásně doplňujete, v lásce, v práci i v přátelství.",
    f3_ticks=["Láska, přátelství, práce i rodina", "Párová karta, kterou můžete jedním klepnutím sdílet"],
    f3_names="Eva & Tomáš", f3_quote="Oheň a vzduch: jeden druhému dodáváte odvahu.",
    f3_bars=[("Láska", 88), ("Komunikace", 92), ("Každodennost", 76)], f3_share="Sdílet kartu",
    f4_h="Vaše hvězdná mapa, celá a srozumitelně",
    f4_p="Slunce, Měsíc, ascendent a všechny planety ve znameních a domech. Spočítané z přesných astronomických dat a vysvětlené obyčejnými slovy.",
    f4_ticks=["Výklad každé planety, znamení i domu", "Stačí datum, čas a místo narození"],
    f4_big3=[("Slunce", "♌", "Lev"), ("Měsíc", "♏", "Štír"), ("Ascendent", "♋", "Rak")],
    f5_label="Denní afirmace", f5_h="Jedna dobrá věta na každý den",
    f5_p="Každý den v roce má svou afirmaci, krátkou a laskavou. Vraťte se k ní večer, nebo ji pošlete někomu, komu by udělala radost.",
    f5_card="Moje afirmace dne", f5_quote="Každý den je pro mě nová příležitost.", f5_date="7. prosince", f5_share="Sdílet",
    v=[("Bez registrace", "Žádný účet ani heslo. Otevřete aplikaci a můžete začít."),
       ("Váš deník patří jen vám", "Žádný veřejný profil. Sdílíte jen to, co sami chcete."),
       ("Přesně spočítáno", "Polohy planet vychází z astronomických efemerid NASA JPL.")],
    plus_h="AstroDiary Plus",
    plus_p="Celý horoskop, všechny planety i lidé kolem vás. Základ aplikace můžete používat zdarma a Plus si vyzkoušet, až budete chtít.",
    cta_h="Začněte ještě dnes večer", cta_p="AstroDiary je zdarma ke stažení pro iPhone i Android.",
    privacy="Ochrana soukromí", terms="Podmínky použití", foot="Všechna práva vyhrazena.",
    lang_label="Jazyk",
    m_label="Rychlý test", m_h="Hodíte se k sobě?",
    m_p="Zadejte dvě data narození a podívejte se, co o vás dvou prozrazují hvězdy. Nic neukládáme, všechno se spočítá jen ve vašem prohlížeči.",
    m_n1="Vaše jméno", m_d1="Vaše datum narození", m_n2="Jméno druhého člověka", m_d2="Jeho nebo její datum narození", m_opt="nepovinné",
    m_btn="Ukázat, jak spolu ladíme", m_try="Vyzkoušet test, jak k sobě ladíte",
    m_js=dict(you="Vy", them="Ten druhý", need="Doplňte prosím obě data narození.", full="Zobrazit celou mapu",
        note="Rychlý pohled podle znamení Slunce. V aplikaci počítáme s celou hvězdnou mapou vás obou.",
        bars=["Láska", "Komunikace", "Každodennost"],
        signs=["Beran", "Býk", "Blíženci", "Rak", "Lev", "Panna", "Váhy", "Štír", "Střelec", "Kozoroh", "Vodnář", "Ryby"],
        pairs=dict(FF="Dva ohně: spolu máte energie na rozdávání.", EE="Dvě pevné země: spolu stavíte něco, co vydrží.",
            AA="Dva vzduchy: nikdy vám nedojdou témata k hovoru.", WW="Dvě vody: rozumíte si i beze slov.",
            AF="Oheň a vzduch: jeden druhému dodáváte odvahu.", EW="Země a voda: spolu necháváte věci krásně růst.",
            EF="Oheň a země: jeden přináší jiskru, druhý pevnou půdu.", FW="Oheň a voda: spolu se učíte vášni i něžnosti.",
            AE="Země a vzduch: nápady jednoho dostávají u druhého tvar.", AW="Vzduch a voda: hlava a srdce, které se krásně doplňují.")),
),
"en": dict(
    locale="en_US", lang_name="EN",
    title="AstroDiary – your daily horoscope and star diary",
    desc="A daily horoscope read from your own birth chart, a diary that remembers the sky, and how you fit with the people you care about. For iPhone and Android.",
    h1="Discover what <em>the stars reveal about you.</em>",
    lead="Every morning, your day read from your own birth chart. And how you fit with the people you care about.",
    fine="No account needed. Your diary stays free, forever.",
    as_small="Download on the", gp_small="Get it on",
    ph_alt="The AstroDiary main screen: today's headline, the Moon phase and today's recommendations",
    ph_date="Monday, December 7", ph_hello="Good morning, Eva",
    ph_title="A day to walk your own path", ph_sub="Today your Sun in Leo leads the way",
    ph_l1="Lean into", ph_t1="The conversation you have been putting off",
    ph_l2="Go easy on", ph_t2="Hasty messages late at night",
    tabs=["Today", "Diary", "People", "You"],
    sec_label="Inside the app", sec_h2="Everything you will love coming back to",
    f1_h="Your day, read from your own birth chart",
    f1_p="Each morning you get a horoscope that is yours alone: what to focus on, what to make room for and where to slow down. It comes from where the planets stood when you were born and from today's sky.",
    f1_ticks=["A short read for the whole day", "The Moon phase and what is happening in the sky", "In the evening, look back on how the day went"],
    f1_r=[("☽", "Waxing Moon in Scorpio", "A good time to finish what you started"),
          ("♀", "Venus is on your side", "A kind word opens doors today"),
          ("☿", "Mercury slows down", "Read important messages twice")],
    f2_h="A few lines every evening",
    f2_p="Write down how you feel, what went well and what you dreamed. For every day your diary remembers the Moon phase and the sky, and over time you will see your own rhythm.",
    f2_ticks=["Your diary stays free, forever", "It belongs to you alone, nobody else reads it"],
    f2_e=[("Thursday, Dec 3", "☽", "A long walk after work. I finally called my mum and it was lovely.", ["calm", "grateful"]),
          ("Wednesday, Dec 2", "☽", "I dreamed about the sea. Woke up full of energy.", ["joy"])],
    f3_h="How you fit with the people you care about",
    f3_p="Add your partner, a friend, a colleague or your mum. See where you understand each other and how you complete each other, in love, at work and in friendship.",
    f3_ticks=["Love, friendship, work and family", "A couple card you can share with one tap"],
    f3_names="Eva & Tom", f3_quote="Fire and air: you give each other courage.",
    f3_bars=[("Love", 88), ("Communication", 92), ("Everyday life", 76)], f3_share="Share card",
    f4_h="Your birth chart, complete and clear",
    f4_p="Sun, Moon, rising sign and every planet in its sign and house. Calculated from precise astronomical data and explained in plain words.",
    f4_ticks=["A reading for every planet, sign and house", "All you need is your birth date, time and place"],
    f4_big3=[("Sun", "♌", "Leo"), ("Moon", "♏", "Scorpio"), ("Rising", "♋", "Cancer")],
    f5_label="Daily affirmation", f5_h="One kind sentence for every day",
    f5_p="Every day of the year has its own affirmation, short and gentle. Come back to it in the evening, or send it to someone it would make smile.",
    f5_card="My affirmation today", f5_quote="Every day is a new chance for me.", f5_date="December 7", f5_share="Share",
    v=[("No sign-up", "No account, no password. Open the app and begin."),
       ("Your diary is yours alone", "No public profile. You share only what you choose to."),
       ("Precisely calculated", "Planet positions come from NASA JPL astronomical ephemerides.")],
    plus_h="AstroDiary Plus",
    plus_p="The full horoscope, every planet and all the people around you. Use the basics for free and try Plus whenever you like.",
    cta_h="Start tonight", cta_p="AstroDiary is free to download for iPhone and Android.",
    privacy="Privacy Policy", terms="Terms of Use", foot="All rights reserved.",
    lang_label="Language",
    m_label="Quick test", m_h="Are you a match?",
    m_p="Enter two birth dates and see what the stars reveal about the two of you. Nothing is saved, everything is worked out right in your browser.",
    m_n1="Your name", m_d1="Your birth date", m_n2="Their name", m_d2="Their birth date", m_opt="optional",
    m_btn="Show how we match", m_try="Try the match test",
    m_js=dict(you="You", them="Them", need="Please fill in both birth dates.", full="See the complete chart",
        note="A quick look based on your Sun signs. In the app we use both of your complete birth charts.",
        bars=["Love", "Communication", "Everyday life"],
        signs=["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"],
        pairs=dict(FF="Two fires: together you have energy to spare.", EE="Two earths: together you build things that last.",
            AA="Two airs: you will never run out of things to talk about.", WW="Two waters: you understand each other without words.",
            AF="Fire and air: you give each other courage.", EW="Earth and water: together you help things grow.",
            EF="Fire and earth: one brings the spark, the other steady ground.", FW="Fire and water: together you learn both passion and tenderness.",
            AE="Earth and air: one has the ideas, the other gives them shape.", AW="Air and water: head and heart that complete each other.")),
),
"es": dict(
    locale="es_ES", lang_name="ES",
    title="AstroDiary – tu horóscopo diario y diario de estrellas",
    desc="Un horóscopo diario leído desde tu propia carta natal, un diario que recuerda el cielo y cómo encajas con las personas que quieres. Para iPhone y Android.",
    h1="Descubre lo que <em>las estrellas dicen de ti.</em>",
    lead="Cada mañana, tu día leído desde tu propia carta natal. Y cómo encajas con las personas que quieres.",
    fine="Sin registro. Tu diario es gratis, para siempre.",
    as_small="Descárgalo en el", gp_small="Disponible en",
    ph_alt="La pantalla principal de AstroDiary: el titular del día, la fase de la Luna y las recomendaciones de hoy",
    ph_date="lunes, 7 de diciembre", ph_hello="Buenos días, Eva",
    ph_title="Un día para seguir tu propio camino", ph_sub="Hoy te guía tu Sol en Leo",
    ph_l1="Dale espacio a", ph_t1="Esa conversación que llevas tiempo aplazando",
    ph_l2="Con calma con", ph_t2="Los mensajes apresurados por la noche",
    tabs=["Hoy", "Diario", "Personas", "Tú"],
    sec_label="Dentro de la app", sec_h2="Todo lo que te gustará abrir cada día",
    f1_h="Tu día, leído desde tu carta natal",
    f1_p="Cada mañana recibes un horóscopo solo para ti: en qué centrarte, a qué dar espacio y dónde ir más despacio. Nace de la posición de los planetas el día que naciste y del cielo de hoy.",
    f1_ticks=["Un resumen breve para todo el día", "La fase de la Luna y lo que pasa en el cielo", "Por la noche, mira cómo te ha ido el día"],
    f1_r=[("☽", "Luna creciente en Escorpio", "Buen momento para terminar lo empezado"),
          ("♀", "Venus te acompaña", "Una palabra amable abre puertas hoy"),
          ("☿", "Mercurio va más lento", "Lee dos veces los mensajes importantes")],
    f2_h="Unas líneas cada noche",
    f2_p="Escribe cómo te sientes, qué salió bien y qué soñaste. Tu diario recuerda la fase de la Luna y el cielo de cada día, y con el tiempo verás tu propio ritmo.",
    f2_ticks=["Tu diario es gratis, para siempre", "Es solo tuyo, nadie más lo lee"],
    f2_e=[("jueves, 3 dic", "☽", "Un paseo largo después del trabajo. Por fin llamé a mamá y fue precioso.", ["calma", "gratitud"]),
          ("miércoles, 2 dic", "☽", "Soñé con el mar. Me desperté con mucha energía.", ["alegría"])],
    f3_h="Cómo encajas con las personas que quieres",
    f3_p="Añade a tu pareja, una amiga, un compañero o tu madre. Descubre en qué os entendéis y cómo os complementáis, en el amor, en el trabajo y en la amistad.",
    f3_ticks=["Amor, amistad, trabajo y familia", "Una tarjeta de pareja para compartir con un toque"],
    f3_names="Eva & Tomás", f3_quote="Fuego y aire: os dais valor el uno al otro.",
    f3_bars=[("Amor", 88), ("Comunicación", 92), ("Día a día", 76)], f3_share="Compartir tarjeta",
    f4_h="Tu carta natal, completa y clara",
    f4_p="Sol, Luna, ascendente y cada planeta en su signo y su casa. Calculados con datos astronómicos precisos y explicados con palabras sencillas.",
    f4_ticks=["Una lectura para cada planeta, signo y casa", "Solo necesitas tu fecha, hora y lugar de nacimiento"],
    f4_big3=[("Sol", "♌", "Leo"), ("Luna", "♏", "Escorpio"), ("Ascendente", "♋", "Cáncer")],
    f5_label="Afirmación diaria", f5_h="Una frase bonita para cada día",
    f5_p="Cada día del año tiene su propia afirmación, breve y amable. Vuelve a ella por la noche o envíasela a alguien a quien le alegraría.",
    f5_card="Mi afirmación de hoy", f5_quote="Cada día es una nueva oportunidad para mí.", f5_date="7 de diciembre", f5_share="Compartir",
    v=[("Sin registro", "Sin cuenta ni contraseña. Abre la app y empieza."),
       ("Tu diario es solo tuyo", "Sin perfil público. Compartes solo lo que tú quieres."),
       ("Calculado con precisión", "Las posiciones de los planetas vienen de las efemérides astronómicas de la NASA JPL.")],
    plus_h="AstroDiary Plus",
    plus_p="El horóscopo completo, todos los planetas y todas las personas de tu vida. Usa lo básico gratis y prueba Plus cuando quieras.",
    cta_h="Empieza esta misma noche", cta_p="AstroDiary se descarga gratis para iPhone y Android.",
    privacy="Privacidad", terms="Términos de uso", foot="Todos los derechos reservados.",
    lang_label="Idioma",
    m_label="Test rápido", m_h="¿Sois compatibles?",
    m_p="Escribe dos fechas de nacimiento y descubre lo que las estrellas dicen de vosotros. No guardamos nada, todo se calcula en tu navegador.",
    m_n1="Tu nombre", m_d1="Tu fecha de nacimiento", m_n2="Su nombre", m_d2="Su fecha de nacimiento", m_opt="opcional",
    m_btn="Ver cómo encajamos", m_try="Prueba el test de compatibilidad",
    m_js=dict(you="Tú", them="Tu persona", need="Completa las dos fechas de nacimiento.", full="Ver la carta completa",
        note="Una mirada rápida según vuestros signos solares. En la app usamos las cartas natales completas de los dos.",
        bars=["Amor", "Comunicación", "Día a día"],
        signs=["Aries", "Tauro", "Géminis", "Cáncer", "Leo", "Virgo", "Libra", "Escorpio", "Sagitario", "Capricornio", "Acuario", "Piscis"],
        pairs=dict(FF="Dos fuegos: juntos tenéis energía de sobra.", EE="Dos tierras: juntos construís cosas que duran.",
            AA="Dos aires: nunca os faltará de qué hablar.", WW="Dos aguas: os entendéis sin palabras.",
            AF="Fuego y aire: os dais valor el uno al otro.", EW="Tierra y agua: juntos hacéis que todo crezca.",
            EF="Fuego y tierra: uno pone la chispa, el otro el suelo firme.", FW="Fuego y agua: juntos aprendéis pasión y ternura.",
            AE="Tierra y aire: las ideas de uno toman forma con el otro.", AW="Aire y agua: cabeza y corazón que se complementan.")),
),
}

APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12.15 6.9c-.95 0-2.42-1.08-3.96-1.04-2.04.03-3.91 1.18-4.96 3.01-2.12 3.68-.55 9.1 1.52 12.09 1.01 1.45 2.2 3.09 3.79 3.04 1.52-.07 2.09-.99 3.94-.99 1.83 0 2.35.99 3.96.95 1.64-.03 2.68-1.48 3.68-2.95 1.16-1.69 1.63-3.33 1.66-3.42-.04-.01-3.18-1.22-3.22-4.86-.03-3.04 2.48-4.49 2.6-4.56-1.43-2.09-3.62-2.32-4.39-2.38-2-.16-3.68 1.09-4.61 1.09zM15.53 3.83c.84-1.01 1.4-2.43 1.25-3.83-1.21.05-2.66.8-3.53 1.82-.78.9-1.46 2.34-1.27 3.71 1.34.1 2.71-.69 3.56-1.7"/></svg>'
PLAY = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#00D7FE" d="M3.6 1.8 13.4 12 3.6 22.2c-.35-.2-.6-.6-.6-1.1V2.9c0-.5.25-.9.6-1.1z"/>'
        '<path fill="#00F076" d="M16.8 8.6 13.4 12 3.6 1.8c.3-.2.75-.2 1.2.05z"/>'
        '<path fill="#FF3A44" d="M16.8 15.4 4.8 22.15c-.45.25-.9.25-1.2.05L13.4 12z"/>'
        '<path fill="#FFD400" d="m16.8 8.6 3.6 2.05c1 .55 1 1.95 0 2.5l-3.6 2.25L13.4 12z"/></svg>')
SHARE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7.5 7.5 12 3l4.5 4.5M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/></svg>'
VAL_ICONS = [
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2"/></svg>',
]


def wheel_svg():
    """A simple natal-chart wheel: 12 sign glyphs, house spokes, planets and aspect lines."""
    import math
    signs = "♈♉♊♋♌♍♎♏♐♑♒♓"
    out = ['<svg class="wheel" viewBox="0 0 300 300" role="img" aria-label="Natal chart">',
           '<defs><radialGradient id="wg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#2C1D3E"/><stop offset="1" stop-color="#151120"/></radialGradient></defs>',
           '<circle cx="150" cy="150" r="146" fill="url(#wg)" stroke="#E9B860" stroke-opacity=".55"/>',
           '<circle cx="150" cy="150" r="118" fill="none" stroke="#E9B860" stroke-opacity=".35"/>',
           '<circle cx="150" cy="150" r="70" fill="none" stroke="#C9B6F2" stroke-opacity=".25"/>']
    for i in range(12):
        a = math.radians(i * 30 + 15)
        x1, y1 = 150 + 118 * math.cos(a), 150 + 118 * math.sin(a)
        x2, y2 = 150 + 146 * math.cos(a), 150 + 146 * math.sin(a)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#E9B860" stroke-opacity=".35"/>')
        h = math.radians(i * 30 + 15)
        out.append(f'<line x1="{150+70*math.cos(h):.1f}" y1="{150+70*math.sin(h):.1f}" x2="{150+118*math.cos(h):.1f}" y2="{150+118*math.sin(h):.1f}" stroke="#C9B6F2" stroke-opacity=".12"/>')
        g = math.radians(i * 30 + 30 - 180)
        out.append(f'<text x="{150+132*math.cos(g):.1f}" y="{150+132*math.sin(g):.1f}" class="g" font-size="15" fill="#E9B860" text-anchor="middle" dominant-baseline="central">{signs[i]}&#xFE0E;</text>')
    planets = [(140, "☽", "#C9B6F2"), (205, "♀", "#F1EADB"), (232, "☿", "#F1EADB"), (300, "♂", "#F1EADB"), (20, "♃", "#F1EADB"), (75, "♄", "#F1EADB")]
    pts = []
    for deg, glyph, col in planets:
        a = math.radians(deg)
        pts.append((150 + 66 * math.cos(a), 150 + 66 * math.sin(a)))
        out.append(f'<text x="{150+94*math.cos(a):.1f}" y="{150+94*math.sin(a):.1f}" class="g" font-size="16" fill="{col}" text-anchor="middle" dominant-baseline="central">{glyph}&#xFE0E;</text>')
    for (i, j, c) in [(0, 2, "#E9B860"), (1, 4, "#C9B6F2"), (3, 5, "#E9B860"), (0, 4, "#C9B6F2")]:
        out.append(f'<line x1="{pts[i][0]:.1f}" y1="{pts[i][1]:.1f}" x2="{pts[j][0]:.1f}" y2="{pts[j][1]:.1f}" stroke="{c}" stroke-opacity=".55" stroke-dasharray="3 3"/>')
    # Sun disc at the Leo position
    a = math.radians(170)
    sx, sy = 150 + 94 * math.cos(a), 150 + 94 * math.sin(a)
    out.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="9" fill="#F2C46E"/><circle cx="{sx:.1f}" cy="{sy:.1f}" r="5" fill="none" stroke="#3b2a0e" stroke-width="1.5"/><circle cx="{sx:.1f}" cy="{sy:.1f}" r="1.6" fill="#3b2a0e"/>')
    out.append('</svg>')
    return "".join(out)


CUR = ' aria-current="page"'
ON = ' class="on"'
LIL = " lilac"


def g(s):
    """Wrap astro glyphs so they render as text, not emoji."""
    return f'<span class="g">{s}&#xFE0E;</span>'


def stores(c, r):
    return (f'<div class="stores">'
            f'<a class="store" href="{CONFIG["app_store"]}" data-store="ios">{APPLE}<span><small>{c["as_small"]}</small><b>App Store</b></span></a>'
            f'<a class="store" href="{CONFIG["google_play"]}" data-store="android">{PLAY}<span><small>{c["gp_small"]}</small><b>Google Play</b></span></a>'
            f'</div>')


def ticks(items):
    return '<ul class="ticks">' + "".join(f"<li>{escape(t)}</li>" for t in items) + "</ul>"


def page(lang):
    c = COPY[lang]
    r = "../" if PATHS[lang] else ""   # relative root, so the site also works from file://
    url = CONFIG["domain"] + "/" + PATHS[lang]
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{CONFIG["domain"]}/{PATHS[l]}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{CONFIG["domain"]}/">'
    langs = "".join(
        f'<a href="{r}{PATHS[l]}index.html" hreflang="{l}" lang="{l}"{CUR if l == lang else ""}>{COPY[l]["lang_name"]}</a>'
        for l in LANGS)
    tabs = "".join(f'<span{ON if i == 0 else ""}>{t}</span>' for i, t in enumerate(c["tabs"]))
    f1_rows = "".join(f'<div class="today-row"><span class="dot{LIL if i else ""}">{g(s)}</span><div><b>{escape(t)}</b><small>{escape(d)}</small></div></div>'
                      for i, (s, t, d) in enumerate(c["f1_r"]))
    f2_rows = "".join(f'<div class="entry"><div class="entry-head"><span>{escape(d)}</span>{g(s)}</div><p>{escape(t)}</p><div class="moods">' +
                      "".join(f"<span>{escape(m)}</span>" for m in ms) + "</div></div>" for d, s, t, ms in c["f2_e"])
    bars = "".join(f'<div class="bar"><span>{escape(n)}</span><span class="muted">{v} %</span><i style="--v:{v}%"></i></div>' for n, v in c["f3_bars"])
    big3 = "".join(f'<div class="chip">{g(s)}<span><small>{escape(l)}</small>{escape(n)}</span></div>' for l, s, n in c["f4_big3"])
    vals = "".join(f"<li>{VAL_ICONS[i]}<b>{escape(t)}</b><p>{escape(d)}</p></li>" for i, (t, d) in enumerate(c["v"]))
    t = c["tabs"]

    return f"""<!doctype html>
<html lang="{lang}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(c["title"])}</title>
<meta name="description" content="{escape(c["desc"])}">
<meta name="theme-color" content="#0B0A12">
<link rel="canonical" href="{url}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="AstroDiary">
<meta property="og:title" content="{escape(c["title"])}">
<meta property="og:description" content="{escape(c["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{CONFIG["domain"]}/assets/img/og.png">
<meta property="og:locale" content="{c["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{r}assets/img/favicon-64.png">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="preload" href="{r}assets/fonts/figtree-600.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="{r}assets/fonts/figtree-400.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{r}assets/style.css">
<script>document.documentElement.className="js"</script>
</head>
<body>
<div class="sky" aria-hidden="true"></div>

<header class="top"><div class="wrap">
  <a class="brand" href="{r}{PATHS[lang]}index.html"><img src="{r}assets/img/logo.svg" alt="AstroDiary" width="166" height="30"></a>
  <nav class="langs" aria-label="{c["lang_label"]}">{langs}</nav>
</div></header>

<main>
<section class="hero"><div class="wrap">
  <div>
    <img class="app-icon" src="{r}assets/img/icon.webp" alt="" width="96" height="96">
    <h1>{c["h1"]}</h1>
    <p class="lead">{escape(c["lead"])}</p>
    {stores(c, r)}
    <p class="fine">{escape(c["fine"])}</p>
    <a class="try-link" href="#match">{escape(c["m_try"])} <span aria-hidden="true">&#8595;</span></a>
  </div>
  <div class="phone"><div class="screen shot">
    <img src="{r}assets/img/today-cs.webp" alt="{escape(c["ph_alt"])}" width="600" height="1304" fetchpriority="high">
  </div></div>
</div></section>

<section class="match" id="match"><div class="wrap">
  <div class="section-head reveal"><div class="label">{escape(c["m_label"])}</div><h2>{escape(c["m_h"])}</h2><p class="muted">{escape(c["m_p"])}</p></div>
  <form class="card match-form reveal" novalidate>
    <div class="person">
      <label><span>{escape(c["m_n1"])} <small>({escape(c["m_opt"])})</small></span><input name="n1" autocomplete="off" maxlength="24"></label>
      <label><span>{escape(c["m_d1"])}</span><input name="d1" type="date" min="1920-01-01" max="2026-12-31" required></label>
    </div>
    <div class="person">
      <label><span>{escape(c["m_n2"])} <small>({escape(c["m_opt"])})</small></span><input name="n2" autocomplete="off" maxlength="24"></label>
      <label><span>{escape(c["m_d2"])}</span><input name="d2" type="date" min="1920-01-01" max="2026-12-31" required></label>
    </div>
    <button class="btn-gold" type="submit">{escape(c["m_btn"])}</button>
  </form>
  <div class="match-result" aria-live="polite" hidden></div>
  <script type="application/json" id="match-copy">{json.dumps(dict(c["m_js"], ios=CONFIG["app_store"], android=CONFIG["google_play"]), ensure_ascii=False)}</script>
</div></section>

<section class="features" id="features"><div class="wrap">
  <div class="section-head reveal"><div class="label">{escape(c["sec_label"])}</div><h2>{escape(c["sec_h2"])}</h2></div>

  <article class="feature reveal">
    <div><div class="label tab-name">{t[0]}</div><h3>{escape(c["f1_h"])}</h3><p>{escape(c["f1_p"])}</p>{ticks(c["f1_ticks"])}</div>
    <div class="visual"><img class="photo-bg" src="{r}assets/img/star-trails.webp" alt="" loading="lazy" width="640" height="869"><div class="card">{f1_rows}</div></div>
  </article>

  <article class="feature reveal">
    <div><div class="label tab-name">{t[1]}</div><h3>{escape(c["f2_h"])}</h3><p>{escape(c["f2_p"])}</p>{ticks(c["f2_ticks"])}</div>
    <div class="visual"><img class="photo-bg left" src="{r}assets/img/journal-candle.webp" alt="" loading="lazy" width="640" height="869"><div class="card">{f2_rows}</div></div>
  </article>

  <article class="feature reveal">
    <div><div class="label tab-name">{t[2]}</div><h3>{escape(c["f3_h"])}</h3><p>{escape(c["f3_p"])}</p>{ticks(c["f3_ticks"])}</div>
    <div class="visual"><img class="photo-bg" src="{r}assets/img/couple-milkyway.webp" alt="" loading="lazy" width="640" height="869"><div class="card couple">
      <div class="label">AstroDiary</div>
      <div class="pair"><span class="orb">{g("♌")}</span><span class="amp">&amp;</span><span class="orb l">{g("♎")}</span></div>
      <div class="names">{escape(c["f3_names"])}</div>
      <p class="quote">{escape(c["f3_quote"])}</p>
      <div class="bars">{bars}</div>
      <span class="share">{SHARE}{escape(c["f3_share"])}</span>
    </div></div>
  </article>

  <article class="feature reveal">
    <div><div class="label tab-name">{t[3]}</div><h3>{escape(c["f4_h"])}</h3><p>{escape(c["f4_p"])}</p>{ticks(c["f4_ticks"])}</div>
    <div class="visual"><div class="card chart-card">{wheel_svg()}<div class="big3">{big3}</div></div></div>
  </article>

  <article class="feature reveal">
    <div><div class="label tab-name">{escape(c["f5_label"])}</div><h3>{escape(c["f5_h"])}</h3><p>{escape(c["f5_p"])}</p></div>
    <div class="visual"><div class="card affirm">
      <div class="label">{escape(c["f5_card"])}</div>
      <blockquote>{escape(c["f5_quote"])}</blockquote>
      <div class="affirm-foot"><span>{escape(c["f5_date"])}</span><span class="share">{SHARE}{escape(c["f5_share"])}</span></div>
    </div></div>
  </article>
</div></section>

<section class="values"><div class="wrap"><ul class="reveal">{vals}</ul></div></section>

<section class="plus"><div class="wrap"><div class="card reveal">
  <div class="label">Plus</div><h2>{escape(c["plus_h"])}</h2><p>{escape(c["plus_p"])}</p>
</div></div></section>

<section class="cta" id="download"><div class="wrap reveal">
  <img class="app-icon" src="{r}assets/img/icon.webp" alt="" width="84" height="84" loading="lazy" style="margin:0 auto 22px">
  <h2>{escape(c["cta_h"])}</h2>
  <p>{escape(c["cta_p"])}</p>
  {stores(c, r)}
</div></section>
</main>

<footer><div class="wrap">
  <div class="foot-brand"><img src="{r}assets/img/symbol.svg" alt="" width="26" height="26">AstroDiary</div>
  <nav aria-label="Footer">
    <a href="{r}{PATHS[lang]}{LEGAL[lang]["privacy"]["slug"]}">{escape(c["privacy"])}</a>
    <a href="{r}{PATHS[lang]}{LEGAL[lang]["terms"]["slug"]}">{escape(c["terms"])}</a>
    <span>© {CONFIG["year"]} {escape(CONFIG["operator"]["company"])} · astro-diary.com · {escape(c["foot"])}</span>
  </nav>
</div></footer>

<script src="{r}assets/match.js" defer></script>
<script>
(function(){{var els=document.querySelectorAll(".reveal");
if(!("IntersectionObserver" in window)){{els.forEach(function(e){{e.classList.add("in")}});return}}
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add("in");io.unobserve(e.target)}}}})}},{{rootMargin:"0px 0px -10% 0px"}});
els.forEach(function(e){{io.observe(e)}});}})();
</script>
</body>
</html>
"""


def legal_page(lang, kind):
    c, L = COPY[lang], LEGAL[lang][kind]
    r = "../" * (2 if PATHS[lang] else 1)
    v = dict(CONFIG["operator"], date=CONFIG["legal_date"][lang])
    def fill(t):
        out = escape(t.format(**{k: v[k] for k in v}))
        mail = escape(v["email"])
        return out.replace(mail, f'<a href="mailto:{mail}">{mail}</a>', 1)
    body = []
    for h, paras in L["sections"]:
        body.append(f"<h2>{escape(h)}</h2>")
        items = [p for p in paras if p.startswith("- ")]
        for p in paras:
            if not p.startswith("- "):
                body.append(f"<p>{fill(p)}</p>")
            elif p is items[0]:
                body.append("<ul>" + "".join(f"<li>{fill(x[2:])}</li>" for x in items) + "</ul>")
    others = " · ".join(f'<a href="{r}{PATHS[o]}{LEGAL[o][kind]["slug"]}" hreflang="{o}" lang="{o}">{OTHER_LANG_LABEL[o]}</a>' for o in LANGS if o != lang)
    url = f'{CONFIG["domain"]}/{PATHS[lang]}{L["slug"]}'
    alts = "".join(f'<link rel="alternate" hreflang="{o}" href="{CONFIG["domain"]}/{PATHS[o]}{LEGAL[o][kind]["slug"]}">' for o in LANGS)
    langs = "".join(f'<a href="{r}{PATHS[o]}{LEGAL[o][kind]["slug"]}" hreflang="{o}" lang="{o}"{CUR if o == lang else ""}>{COPY[o]["lang_name"]}</a>' for o in LANGS)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(L["title"])} – AstroDiary</title>
<meta name="description" content="{escape(L["title"])} – AstroDiary, {escape(v["company"])}">
<meta name="theme-color" content="#0B0A12">
<link rel="canonical" href="{url}">
{alts}
<link rel="icon" type="image/png" href="{r}assets/img/favicon-64.png">
<link rel="stylesheet" href="{r}assets/style.css">
</head>
<body>
<div class="sky" aria-hidden="true"></div>
<header class="top"><div class="wrap">
  <a class="brand" href="{r}{PATHS[lang]}index.html"><img src="{r}assets/img/logo.svg" alt="AstroDiary" width="166" height="30"></a>
  <nav class="langs" aria-label="{c["lang_label"]}">{langs}</nav>
</div></header>
<main class="legal"><div class="wrap">
  <a class="legal-back" href="{r}{PATHS[lang]}index.html">← AstroDiary</a>
  <h1>{escape(L["title"])}</h1>
  <p class="legal-date">{fill(L["updated"])}</p>
  <p class="legal-intro">{fill(L["intro"])}</p>
  {"".join(body)}
  <p class="legal-langs">{others}</p>
</div></main>
<footer><div class="wrap">
  <div class="foot-brand"><img src="{r}assets/img/symbol.svg" alt="" width="26" height="26">AstroDiary</div>
  <nav aria-label="Footer">
    <a href="{r}{PATHS[lang]}{LEGAL[lang]["privacy"]["slug"]}">{escape(c["privacy"])}</a>
    <a href="{r}{PATHS[lang]}{LEGAL[lang]["terms"]["slug"]}">{escape(c["terms"])}</a>
    <span>© {CONFIG["year"]} {escape(v["company"])} · astro-diary.com</span>
  </nav>
</div></footer>
</body>
</html>
"""


def funnel_page(lang):
    c, F = COPY[lang], FUNNEL[lang]
    r = "../" * (2 if PATHS[lang] else 1)
    cfg = dict(CONFIG["prices"][lang], rc=CONFIG["revenuecat"], terms=r + PATHS[lang] + LEGAL[lang]["terms"]["slug"], privacy=r + PATHS[lang] + LEGAL[lang]["privacy"]["slug"], icon=r + "assets/img/icon.webp")
    back_svg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(F["title"])}</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0B0A12">
<link rel="icon" type="image/png" href="{r}assets/img/favicon-64.png">
<link rel="preload" href="{r}assets/fonts/figtree-500.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{r}assets/style.css">
<link rel="stylesheet" href="{r}assets/funnel.css">
</head>
<body class="funnel">
<div class="sky" aria-hidden="true"></div>
<div class="f-app">
  <div class="f-top">
    <button class="f-back" type="button" aria-label="{escape(F["back"])}" hidden>{back_svg}</button>
    <div class="f-progress off" aria-hidden="true"><i></i><b></b></div>
    <a class="f-brand" href="{r}{PATHS[lang]}index.html" aria-label="AstroDiary"><img src="{r}assets/img/symbol.svg" alt=""></a>
  </div>
  <main class="f-stage"></main>
</div>
<template id="store-buttons">{stores(c, r)}</template>
<script type="application/json" id="funnel-copy">{json.dumps(F, ensure_ascii=False)}</script>
<script type="application/json" id="funnel-config">{json.dumps(cfg)}</script>
<script src="{r}assets/astro.js"></script>
<script src="{r}assets/funnel.js"></script>
</body>
</html>
"""


def main():
    site = Path(__file__).resolve().parent.parent / "site"
    for lang in LANGS:
        out = site / PATHS[lang] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang), encoding="utf-8")
        print("wrote", out.relative_to(site.parent))
        for kind in ("privacy", "terms"):
            lo = site / PATHS[lang] / LEGAL[lang][kind]["slug"] / "index.html"
            lo.parent.mkdir(parents=True, exist_ok=True)
            lo.write_text(legal_page(lang, kind), encoding="utf-8")
            print("wrote", lo.relative_to(site.parent))
        fo = site / PATHS[lang] / FUNNEL_DIR[lang] / "index.html"
        if FUNNEL_ENABLED:
            fo.parent.mkdir(parents=True, exist_ok=True)
            fo.write_text(funnel_page(lang), encoding="utf-8")
            print("wrote", fo.relative_to(site.parent))
        elif fo.exists():
            fo.unlink()
            fo.parent.rmdir()
    (site / "CNAME").write_text(CONFIG["domain"].split("//")[1] + "\n")  # GitHub Pages custom domain
    (site / ".nojekyll").write_text("")
    (site / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {CONFIG['domain']}/sitemap.xml\n")
    urls = "".join(f"<url><loc>{CONFIG['domain']}/{PATHS[l]}{x}</loc></url>" for l in LANGS
                   for x in ("", LEGAL[l]["privacy"]["slug"], LEGAL[l]["terms"]["slug"]))
    (site / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')


if __name__ == "__main__":
    main()
