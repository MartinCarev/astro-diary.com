# Privacy policy and terms of use for AstroDiary (app + astro-diary.com), cs / en / es.
# Facts mirror the app's own "What we keep" screen (app-astrodiary lib/l10n, keys youKeep*, castingHowAi*).
# Each document: title, updated line, intro, then sections (heading, [paragraphs]); a paragraph starting
# with "- " is a bullet. {company}, {address}, {regcode}, {email}, {date} are filled from CONFIG["operator"].
# The English text is the reference version; see the "Language" section of each document.

LEGAL = {
"cs": {
"privacy": dict(
    slug="soukromi/", title="Zásady ochrany soukromí", nav="Ochrana soukromí",
    updated="Platné od {date}",
    intro="AstroDiary je postavené tak, aby o vás vědělo co nejméně. Nemáte účet, nechceme e-mail ani telefonní číslo. Tady najdete, co uchováváme, proč, kde a jak to můžete kdykoli smazat.",
    sections=[
        ("Kdo vaše údaje spravuje", [
            "Správcem osobních údajů je {company}, registrační kód {regcode}, {address}.",
            "S čímkoli ohledně soukromí nám napište na {email}."]),
        ("Co uchováváme a proč", [
            "- Datum, čas a místo narození: abychom spočítali vaše hvězdy. Ukládáme je na našem serveru pod náhodným klíčem zařízení.",
            "- Jméno, kterým vás aplikace oslovuje: zobrazuje se jen vám.",
            "- Lidé, které přidáte (jméno a údaje o narození): vidíte je jen vy. Ten člověk se nic nedozví.",
            "- Váš deník: v telefonu a na našem serveru pod stejným klíčem, aby se neztratil. Čtete ho jen vy.",
            "- Jak aplikaci používáte (otevřené obrazovky, klepnutí, vaše cíle, vztahový stav, úroveň znalostí astrologie, hodnocení textů a texty, které nahlásíte): abychom aplikaci zlepšovali. Nikdy k tomu nepoužíváme údaje o narození, místa, jména ani text deníku.",
            "- Token pro upozornění, aplikace a platforma: abychom vám mohli posílat ranní oblohu a další upozornění. Doručují je Apple nebo Google.",
            "Nechceme e-mail, telefonní číslo, kontakty ani vaši polohu. Místo narození napíšete sami, GPS nečteme."]),
        ("Osobní texty", [
            "Osobní texty (denní výklad, rozbory vztahů a horoskopu) může psát Claude od společnosti Anthropic, za obchodních podmínek společnosti Anthropic. Posíláme jen spočítané polohy planet, dnešní oblohu, vaše cíle a vztahový stav, úroveň znalostí, jazyk a oslovení, denní dobu a nadpisy posledních 7 stránek.",
            "Nikdy neposíláme datum, čas ani místo narození, žádné jméno ani nic z vašeho deníku.",
            "V Nastavení → Soukromí to můžete vypnout. Pak všechny texty pocházejí z naší připravené knihovny výkladů."]),
        ("Kdo další údaje vidí", [
            "- Apple nebo Google a RevenueCat (ověřuje nákupy): vidí nákup a náhodné ID aplikace. Nikdy údaje o narození, lidi ani deník.",
            "- Meta a TikTok, jen pokud povolíte měření reklam: dostanou pouze události instalace a zkušební doby. Nikdy údaje o narození, znamení, lidi ani poznámky. Ve výchozím stavu je měření vypnuté.",
            "- Open-Meteo: když hledáte místo narození, vidí jen hledaný text, ne to, kdo ho napsal.",
            "- Anthropic: viz výše, jen pokud jsou osobní texty zapnuté.",
            "- Poskytovatel hostingu našeho serveru, který údaje zpracovává jen podle našich pokynů.",
            "Vaše údaje neprodáváme a nepoužíváme je k reklamě."]),
        ("Právní základ", [
            "Údaje zpracováváme, abychom vám mohli poskytovat aplikaci (plnění smlouvy, čl. 6 odst. 1 písm. b GDPR). Zlepšování aplikace stojí na našem oprávněném zájmu (písm. f). Měření reklam a osobní texty používáme jen s vaším souhlasem (písm. a), který můžete kdykoli odvolat v Nastavení."]),
        ("Jak dlouho údaje uchováváme", [
            "Dokud aplikaci používáte. V Nastavení → Soukromí → Smazat moje data smažete údaje o narození, lidi, výklady a deník v telefonu i na našem serveru najednou. Smazání nelze vrátit. Údaje o nákupech uchovávají Apple, Google a RevenueCat podle svých pravidel a zákonů o účetnictví."]),
        ("Přenos mimo EU", [
            "Někteří poskytovatelé (například Anthropic, RevenueCat, Meta a TikTok) mohou údaje zpracovávat mimo Evropský hospodářský prostor. V takovém případě se opíráme o standardní smluvní doložky Evropské komise nebo o rámec EU–USA pro ochranu osobních údajů."]),
        ("Vaše práva", [
            "Máte právo na přístup ke svým údajům, jejich opravu, výmaz, omezení zpracování, přenositelnost a právo vznést námitku. Většinu z toho zvládnete přímo v aplikaci: údaje upravíte v Nastavení, deník exportujete a vše smažete jedním klepnutím. S ostatním nám napište na {email}.",
            "Můžete také podat stížnost u dozorového úřadu. Naším hlavním úřadem je estonský Andmekaitse Inspektsioon (www.aki.ee); obrátit se můžete i na úřad ve své zemi, v Česku na Úřad pro ochranu osobních údajů (www.uoou.cz)."]),
        ("Věk", [
            "AstroDiary je pro lidi od 16 let. Vědomě nesbíráme údaje mladších dětí."]),
        ("Tento web", [
            "Web astro-diary.com nepoužívá cookies ani analytiku. Hostuje ho GitHub Pages, který kvůli bezpečnosti a provozu zaznamenává IP adresy návštěvníků. Rychlý test „Hodíte se k sobě?“ běží jen ve vašem prohlížeči a nic nikam neposílá."]),
        ("Změny", [
            "Když tyto zásady změníme, aktualizujeme datum nahoře a o podstatných změnách vám dáme vědět v aplikaci."]),
        ("Jazyk", [
            "Tyto zásady jsou přeloženy z angličtiny. Pokud by se verze lišily, platí anglická verze."]),
    ]),
"terms": dict(
    slug="podminky/", title="Podmínky použití", nav="Podmínky použití",
    updated="Platné od {date}",
    intro="Tyto podmínky platí pro aplikaci AstroDiary a web astro-diary.com. Používáním aplikace s nimi souhlasíte.",
    sections=[
        ("Kdo aplikaci provozuje", [
            "AstroDiary provozuje {company}, registrační kód {regcode}, {address}. Kontakt: {email}."]),
        ("K čemu AstroDiary slouží", [
            "AstroDiary počítá polohy planet z astronomických dat a nabízí výklady pro sebepoznání, inspiraci a zábavu. Astrologie není věda a naše texty nejsou předpověď budoucnosti ani odborná rada: lékařská, psychologická, právní ani finanční. Důležitá rozhodnutí prosím nedělejte jen podle aplikace."]),
        ("Věk", [
            "Aplikaci můžete používat od 16 let."]),
        ("Bez účtu", [
            "AstroDiary nemá účty. Vaše údaje jsou spojené s náhodným klíčem v telefonu. Kdo má váš telefon, má přístup k vaší aplikaci, proto ho chraňte. Na nový telefon údaje přenesete přes Nastavení → Přesun na nový telefon."]),
        ("AstroDiary Plus", [
            "- Základ aplikace je zdarma. AstroDiary Plus odemyká další obsah jako předplatné.",
            "- Předplatné kupujete přes App Store nebo Google Play a platí pro něj i jejich podmínky. Cena a délka období se zobrazí před nákupem.",
            "- Předplatné se samo obnovuje, dokud ho nezrušíte. Zrušit ho můžete kdykoli v nastavení předplatného ve svém telefonu, nejpozději 24 hodin před koncem období.",
            "- Pokud je k předplatnému zkušební doba zdarma a nezrušíte ho aspoň den před jejím koncem, začne placené období.",
            "- Smazáním aplikace ani smazáním dat se předplatné nezruší.",
            "- O vrácení peněz rozhoduje Apple nebo Google podle svých pravidel.",
            "- Váš deník zůstává zdarma, i když Plus nemáte."]),
        ("Pravidla používání", [
            "Aplikaci prosím nezneužívejte: neobcházejte placení, nenarušujte její provoz, nekopírujte její obsah ve velkém a nezadávejte údaje cizích lidí bez dobrého důvodu. Údaje o člověku, kterého přidáte, používejte s respektem k němu."]),
        ("Obsah a duševní vlastnictví", [
            "Aplikace, její texty, grafika a značka AstroDiary patří společnosti {company}. Dostáváte osobní, nepřenosnou licenci aplikaci používat. Co napíšete do deníku, patří vám a můžete to kdykoli exportovat."]),
        ("Odpovědnost", [
            "Aplikaci poskytujeme tak, jak je. Snažíme se, aby fungovala spolehlivě, ale nezaručujeme, že bude vždy dostupná nebo bez chyb. V rozsahu, který zákon dovoluje, neodpovídáme za nepřímé škody ani za rozhodnutí učiněná na základě výkladů. Vaše zákonná práva spotřebitele tím nejsou dotčena."]),
        ("Ukončení", [
            "Aplikaci můžete kdykoli přestat používat a smazat svá data v Nastavení. Pokud podmínky vážně porušíte, můžeme vám přístup omezit."]),
        ("Změny podmínek", [
            "Podmínky můžeme upravit. O podstatných změnách vás předem informujeme v aplikaci."]),
        ("Rozhodné právo", [
            "Podmínky se řídí právem Estonska. Pokud jste spotřebitel v EU, máte i ochranu, kterou vám dává právo vaší země. Spory můžete řešit i přes platformu EU pro řešení sporů online (ec.europa.eu/consumers/odr)."]),
        ("Jazyk", [
            "Tyto podmínky jsou přeloženy z angličtiny. Pokud by se verze lišily, platí anglická verze."]),
    ]),
},
"en": {
"privacy": dict(
    slug="privacy/", title="Privacy Policy", nav="Privacy Policy",
    updated="Effective {date}",
    intro="AstroDiary is built to know as little about you as possible. There is no account, and we don't ask for an email or a phone number. Here is what we keep, why, where it lives, and how to delete it at any time.",
    sections=[
        ("Who is responsible", [
            "The controller of your personal data is {company}, registry code {regcode}, {address}.",
            "For anything about privacy, write to {email}."]),
        ("What we keep and why", [
            "- Your birth date, time and place: to compute your stars. Stored on our server under a random device key.",
            "- The name the app calls you: only shown to you.",
            "- People you add (name and birth data): only you can see them. They are not notified.",
            "- Your diary: on your phone and on our server under the same key, so it isn't lost. Only you read it.",
            "- How you use the app (screens opened, buttons tapped, your goals, relationship status and astrology level, your thumbs up or down, and texts you report): to make the app better. Never your birth data, places, names or diary text.",
            "- Your notification token, the app and the platform: to send you the morning sky and other notifications. Apple or Google deliver them.",
            "We don't ask for an email, a phone number, your contacts or your location. You type your birthplace; we don't read your GPS."]),
        ("Personal texts", [
            "Personal texts (your daily reading, relationship and chart readings) may be written by Claude, by Anthropic, under Anthropic's commercial terms. We send only computed planet positions, today's sky, your goals and relationship status, your astrology level, language and form of address, the time of day, and the headlines of your last 7 pages.",
            "We never send your birth date, time or place, any name, or anything from your diary.",
            "You can turn this off in Settings → Privacy. Every text then comes from our prepared library of meanings."]),
        ("Who else sees data", [
            "- Apple or Google, and RevenueCat (which checks purchases): they see the purchase and a random app ID. Never your birth data, your people or your diary.",
            "- Meta and TikTok, only if you allow ad measurement: install and trial events only. Never birth data, signs, people or notes. It is off by default.",
            "- Open-Meteo: when you search for your birthplace, it sees the search text only, not who typed it.",
            "- Anthropic: as described above, only while personal texts are on.",
            "- The hosting provider of our server, which processes data only on our instructions.",
            "We don't sell your data or use it for advertising."]),
        ("Legal basis", [
            "We process data to provide the app to you (performance of a contract, Art. 6(1)(b) GDPR). Improving the app relies on our legitimate interest (Art. 6(1)(f)). Ad measurement and personal texts are used only with your consent (Art. 6(1)(a)), which you can withdraw in Settings at any time."]),
        ("How long we keep it", [
            "For as long as you use the app. Settings → Privacy → Delete my data deletes your birth data, people, readings and diary on your phone and on our server at once. This can't be undone. Purchase records are kept by Apple, Google and RevenueCat under their own rules and accounting law."]),
        ("Transfers outside the EU", [
            "Some providers (for example Anthropic, RevenueCat, Meta and TikTok) may process data outside the European Economic Area. Where they do, we rely on the European Commission's Standard Contractual Clauses or the EU–US Data Privacy Framework."]),
        ("Your rights", [
            "You have the right to access, correct and delete your data, to restrict or object to processing, and to data portability. Most of this works right in the app: edit your details in Settings, export your diary, and delete everything with one tap. For anything else, write to {email}.",
            "You can also complain to a supervisory authority. Our lead authority is the Estonian Data Protection Inspectorate (www.aki.ee); you may also contact the authority in your own country."]),
        ("Age", [
            "AstroDiary is for people aged 16 and over. We don't knowingly collect data from younger children."]),
        ("This website", [
            "astro-diary.com uses no cookies and no analytics. It is hosted on GitHub Pages, which logs visitors' IP addresses for security and operations. The quick match test runs only in your browser and sends nothing anywhere."]),
        ("Changes", [
            "If we change this policy, we update the date at the top and tell you in the app about important changes."]),
        ("Language", [
            "This policy is also available in Czech and Spanish. If the versions differ, the English version applies."]),
    ]),
"terms": dict(
    slug="terms/", title="Terms of Use", nav="Terms of Use",
    updated="Effective {date}",
    intro="These terms apply to the AstroDiary app and to astro-diary.com. By using the app you agree to them.",
    sections=[
        ("Who runs the app", [
            "AstroDiary is operated by {company}, registry code {regcode}, {address}. Contact: {email}."]),
        ("What AstroDiary is for", [
            "AstroDiary computes planet positions from astronomical data and offers readings for self-reflection, inspiration and entertainment. Astrology is not a science, and our texts are not predictions or professional advice: medical, psychological, legal or financial. Please don't make important decisions based on the app alone."]),
        ("Age", [
            "You must be 16 or older to use the app."]),
        ("No account", [
            "AstroDiary has no accounts. Your data is linked to a random key on your phone, so anyone with your phone can open your app: keep it safe. To move to a new phone, use Settings → Move to a new phone."]),
        ("AstroDiary Plus", [
            "- The basics are free. AstroDiary Plus unlocks more as a subscription.",
            "- You buy it through the App Store or Google Play, and their terms apply too. The price and billing period are shown before you buy.",
            "- The subscription renews automatically until you cancel. Cancel any time in your phone's subscription settings, at least 24 hours before the period ends.",
            "- If it starts with a free trial and you don't cancel at least a day before the trial ends, the paid period begins.",
            "- Deleting the app or your data doesn't cancel the subscription.",
            "- Refunds are handled by Apple or Google under their rules.",
            "- Your diary stays free, even without Plus."]),
        ("Fair use", [
            "Please don't misuse the app: don't get around payments, disrupt the service, copy its content at scale, or add other people's details without good reason. Treat the data of anyone you add with respect."]),
        ("Content and intellectual property", [
            "The app, its texts, design and the AstroDiary brand belong to {company}. You get a personal, non-transferable licence to use the app. What you write in your diary is yours, and you can export it any time."]),
        ("Liability", [
            "The app is provided as is. We work to keep it reliable, but we can't guarantee it will always be available or error-free. To the extent the law allows, we aren't liable for indirect damages or for decisions made based on readings. This doesn't affect your statutory consumer rights."]),
        ("Ending", [
            "You can stop using the app and delete your data in Settings at any time. If you seriously break these terms, we may restrict your access."]),
        ("Changes", [
            "We may update these terms. We'll tell you about important changes in the app in advance."]),
        ("Governing law", [
            "These terms are governed by the laws of Estonia. If you are a consumer in the EU, you also keep the protection of the law of your country. You can also use the EU Online Dispute Resolution platform (ec.europa.eu/consumers/odr)."]),
        ("Language", [
            "These terms are also available in Czech and Spanish. If the versions differ, the English version applies."]),
    ]),
},
"es": {
"privacy": dict(
    slug="privacidad/", title="Política de privacidad", nav="Privacidad",
    updated="Vigente desde el {date}",
    intro="AstroDiary está hecho para saber de ti lo menos posible. No hay cuenta y no te pedimos correo ni teléfono. Aquí tienes qué guardamos, por qué, dónde y cómo borrarlo cuando quieras.",
    sections=[
        ("Quién es responsable", [
            "El responsable del tratamiento de tus datos es {company}, código de registro {regcode}, {address}.",
            "Para cualquier cuestión de privacidad, escríbenos a {email}."]),
        ("Qué guardamos y por qué", [
            "- Tu fecha, hora y lugar de nacimiento: para calcular tus estrellas. Se guardan en nuestro servidor bajo una clave aleatoria del dispositivo.",
            "- El nombre con el que te llama la app: solo lo ves tú.",
            "- Las personas que añades (nombre y datos de nacimiento): solo las ves tú. No reciben ningún aviso.",
            "- Tu diario: en tu teléfono y en nuestro servidor bajo la misma clave, para que no se pierda. Solo lo lees tú.",
            "- Cómo usas la app (pantallas abiertas, botones pulsados, tus objetivos, situación sentimental y nivel de astrología, tus valoraciones y los textos que reportas): para mejorar la app. Nunca tus datos de nacimiento, lugares, nombres ni el texto del diario.",
            "- El token de notificaciones, la app y la plataforma: para enviarte el cielo de la mañana y otras notificaciones. Las entregan Apple o Google.",
            "No pedimos correo, teléfono, contactos ni tu ubicación. Escribes tu lugar de nacimiento; no leemos tu GPS."]),
        ("Textos personales", [
            "Los textos personales (tu lectura diaria y las lecturas de relaciones y de tu carta) puede escribirlos Claude, de Anthropic, según las condiciones comerciales de Anthropic. Solo enviamos posiciones planetarias calculadas, el cielo de hoy, tus objetivos y situación sentimental, tu nivel de astrología, idioma y forma de trato, la hora del día y los titulares de tus últimas 7 páginas.",
            "Nunca enviamos tu fecha, hora ni lugar de nacimiento, ningún nombre ni nada de tu diario.",
            "Puedes desactivarlo en Ajustes → Privacidad. Entonces todos los textos vienen de nuestra biblioteca de significados."]),
        ("Quién más ve datos", [
            "- Apple o Google, y RevenueCat (que verifica las compras): ven la compra y un ID aleatorio de la app. Nunca tus datos de nacimiento, tus personas ni tu diario.",
            "- Meta y TikTok, solo si permites la medición de anuncios: únicamente eventos de instalación y de prueba. Nunca datos de nacimiento, signos, personas ni notas. Está desactivada por defecto.",
            "- Open-Meteo: cuando buscas tu lugar de nacimiento, solo ve el texto buscado, no quién lo escribió.",
            "- Anthropic: como se describe arriba, solo mientras los textos personales estén activados.",
            "- El proveedor de alojamiento de nuestro servidor, que trata los datos solo siguiendo nuestras instrucciones.",
            "No vendemos tus datos ni los usamos para publicidad."]),
        ("Base jurídica", [
            "Tratamos los datos para prestarte la app (ejecución de un contrato, art. 6.1.b RGPD). La mejora de la app se basa en nuestro interés legítimo (art. 6.1.f). La medición de anuncios y los textos personales solo se usan con tu consentimiento (art. 6.1.a), que puedes retirar en Ajustes cuando quieras."]),
        ("Cuánto tiempo los guardamos", [
            "Mientras uses la app. Ajustes → Privacidad → Borrar mis datos elimina a la vez tus datos de nacimiento, personas, lecturas y diario en el teléfono y en nuestro servidor. No se puede deshacer. Los registros de compra los conservan Apple, Google y RevenueCat según sus normas y la ley contable."]),
        ("Transferencias fuera de la UE", [
            "Algunos proveedores (por ejemplo Anthropic, RevenueCat, Meta y TikTok) pueden tratar datos fuera del Espacio Económico Europeo. En ese caso nos basamos en las Cláusulas Contractuales Tipo de la Comisión Europea o en el Marco de Privacidad de Datos UE–EE. UU."]),
        ("Tus derechos", [
            "Tienes derecho a acceder a tus datos, rectificarlos y suprimirlos, a limitar u oponerte al tratamiento y a la portabilidad. Casi todo puedes hacerlo en la app: edita tus datos en Ajustes, exporta tu diario y bórralo todo con un toque. Para lo demás, escríbenos a {email}.",
            "También puedes reclamar ante una autoridad de control. Nuestra autoridad principal es la Inspección de Protección de Datos de Estonia (www.aki.ee); también puedes acudir a la de tu país, en España la Agencia Española de Protección de Datos (www.aepd.es)."]),
        ("Edad", [
            "AstroDiary es para personas de 16 años o más. No recopilamos a sabiendas datos de menores de esa edad."]),
        ("Este sitio web", [
            "astro-diary.com no usa cookies ni analítica. Está alojado en GitHub Pages, que registra las direcciones IP de los visitantes por seguridad y funcionamiento. El test rápido de compatibilidad funciona solo en tu navegador y no envía nada."]),
        ("Cambios", [
            "Si cambiamos esta política, actualizaremos la fecha de arriba y te avisaremos en la app de los cambios importantes."]),
        ("Idioma", [
            "Esta política es una traducción del inglés. Si las versiones no coinciden, prevalece la versión en inglés."]),
    ]),
"terms": dict(
    slug="terminos/", title="Términos de uso", nav="Términos de uso",
    updated="Vigentes desde el {date}",
    intro="Estos términos se aplican a la app AstroDiary y a astro-diary.com. Al usar la app los aceptas.",
    sections=[
        ("Quién gestiona la app", [
            "AstroDiary la gestiona {company}, código de registro {regcode}, {address}. Contacto: {email}."]),
        ("Para qué sirve AstroDiary", [
            "AstroDiary calcula las posiciones de los planetas a partir de datos astronómicos y ofrece lecturas para el autoconocimiento, la inspiración y el entretenimiento. La astrología no es una ciencia y nuestros textos no son predicciones ni consejo profesional: médico, psicológico, legal ni financiero. Por favor, no tomes decisiones importantes basándote solo en la app."]),
        ("Edad", [
            "Debes tener 16 años o más para usar la app."]),
        ("Sin cuenta", [
            "AstroDiary no tiene cuentas. Tus datos están vinculados a una clave aleatoria de tu teléfono, así que quien tenga tu teléfono puede abrir tu app: protégelo. Para cambiar de teléfono, usa Ajustes → Pasar a un teléfono nuevo."]),
        ("AstroDiary Plus", [
            "- Lo básico es gratis. AstroDiary Plus desbloquea más contenido como suscripción.",
            "- La compras a través de App Store o Google Play, y también se aplican sus condiciones. El precio y el periodo se muestran antes de comprar.",
            "- La suscripción se renueva sola hasta que la canceles. Puedes cancelarla cuando quieras en los ajustes de suscripciones de tu teléfono, al menos 24 horas antes de que termine el periodo.",
            "- Si empieza con una prueba gratis y no la cancelas al menos un día antes de que termine, comienza el periodo de pago.",
            "- Borrar la app o tus datos no cancela la suscripción.",
            "- Los reembolsos los gestionan Apple o Google según sus normas.",
            "- Tu diario sigue siendo gratis, aunque no tengas Plus."]),
        ("Uso adecuado", [
            "Por favor, no hagas un mal uso de la app: no eludas los pagos, no perturbes el servicio, no copies su contenido a gran escala ni añadas datos de otras personas sin un buen motivo. Trata con respeto los datos de las personas que añadas."]),
        ("Contenido y propiedad intelectual", [
            "La app, sus textos, su diseño y la marca AstroDiary pertenecen a {company}. Recibes una licencia personal e intransferible para usar la app. Lo que escribes en tu diario es tuyo y puedes exportarlo cuando quieras."]),
        ("Responsabilidad", [
            "La app se ofrece tal cual. Trabajamos para que sea fiable, pero no podemos garantizar que esté siempre disponible o sin errores. En la medida en que lo permita la ley, no respondemos de daños indirectos ni de decisiones tomadas a partir de las lecturas. Esto no afecta a tus derechos legales como consumidor."]),
        ("Fin del uso", [
            "Puedes dejar de usar la app y borrar tus datos en Ajustes cuando quieras. Si incumples gravemente estos términos, podemos limitar tu acceso."]),
        ("Cambios", [
            "Podemos actualizar estos términos. Te avisaremos con antelación en la app de los cambios importantes."]),
        ("Ley aplicable", [
            "Estos términos se rigen por las leyes de Estonia. Si eres consumidor en la UE, conservas también la protección de la ley de tu país. También puedes usar la plataforma europea de resolución de litigios en línea (ec.europa.eu/consumers/odr)."]),
        ("Idioma", [
            "Estos términos son una traducción del inglés. Si las versiones no coinciden, prevalece la versión en inglés."]),
    ]),
},
}

# Shown at the bottom of each legal page: link to the same document in the other languages.
OTHER_LANG_LABEL = {"cs": "Česky", "en": "English", "es": "Español"}
