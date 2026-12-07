"""Texte der Vermieter-Seite (vermieter.html) für Portale ohne eigene Webdesign-Seite."""
K = ["titel","sub","cta","pakete","p1","p1t","p2","p2t","p3","p3t","prov","gratis","anfrage_btn","test_btn","voll_t","voll_x","partner_t","partner_x","stand_t","stand_x",
     "bsp_t","bsp_x","bsp_link","zus_t","zus_x","z_anfrage","z_taxe","z_anz","z_gruss","z_ical","bald","form_t","f_name","f_mail","f_tel","f_anz","f_paket","f_msg","f_send","f_ok","agb","preis"]
V = {
"de":["Ihre Unterkunft auf {m} – mit eigener Website","Gäste fragen direkt bei Ihnen an. Keine Provision, keine Abhängigkeit von Großportalen – und ein Sprachassistent, der Ihren Gästen rund um die Uhr antwortet.","Jetzt anfragen","Wählen Sie, was zu Ihnen passt",
 "Portal-Eintrag","Fotos, Beschreibung, Preise und Ihr Punkt auf der Karte. Anfragen per E-Mail oder WhatsApp.",
 "Website + Portal","Eigene Website mit Galerie, Preisrechner, Belegungsplan und Sprachassistent – plus Portal-Eintrag.",
 "Website + Buchungsservice","Wir beantworten Anfragen, schicken Angebote, prüfen Zahlungen und kümmern uns um Kurkarte bzw. Gästetaxe, wo Ihr Ort es zulässt.",
 "0 % Provision","🎁 14 Tage gratis testen","Unverbindlich anfragen","14 Tage gratis testen",
 "Vollservice","Den Vollservice mit Reinigung, Wäsche und Schlüsselübergabe bieten wir selbst nur auf Mönchgut (Rügen) an.",
 "🤝 Kennen Sie jemanden vor Ort?","Wer übernimmt bei Ihnen die komplette Reinigung inklusive Bettwäscheservice? Nennen Sie uns die Person – wir binden sie in die Abläufe ein, mit Reinigungsplan aus den Buchungen.",
 "💡 Ein zweites Standbein","Reinigung, Bettwäsche und Schlüsselübergabe werden vielerorts gesucht. Wer das ohnehin organisiert, kann es auch für andere Vermieter übernehmen – als zusätzliche Einnahme.",
 "So sieht das aus – direkt hier","Eine echte, fertige Beispiel-Website aus unserem Bestand (auf Deutsch). Scrollen und wischen Sie ruhig darin.","Kompletten Beispiel-Eintrag mit Preisen, Belegung und Anfrage ansehen ↗",
 "Zusatzoptionen","Tippen Sie an, was Sie interessiert – es steht dann automatisch in Ihrer Anfrage.",
 "🤖 Anfragen automatisch bearbeiten","🎫 Kurkarte / Gästetaxe erfassen","💶 Anzahlung im Griff","👋 Begrüßung & Dankeschön an Gäste","🔄 Abgleich mit Booking.com & Airbnb","in Vorbereitung",
 "Anfrage","Ihr Name *","E-Mail *","Telefon / WhatsApp","Anzahl Unterkünfte","Paket","Ihre Nachricht","Anfrage senden","Ihre Nachricht ist vorbereitet – bitte im E-Mail-Programm noch auf Senden tippen.","AGB","Preis auf Anfrage"],
"en":["List your property on {m} – with your own website","Guests contact you directly. No commission, no dependence on the big portals – plus a voice assistant that answers your guests around the clock.","Get in touch","Choose what suits you",
 "Portal listing","Photos, description, prices and your pin on the map. Enquiries by e-mail or WhatsApp.",
 "Website + portal","Your own website with gallery, price calculator, availability calendar and voice assistant – plus the portal listing.",
 "Website + booking service","We answer enquiries, send offers, check payments and handle the local tourist tax where your town allows it.",
 "0 % commission","🎁 Try it free for 14 days","Enquire without obligation","Try free for 14 days",
 "Full service","We offer full service with cleaning, linen and key handover ourselves only on Mönchgut (Rügen, Germany).",
 "🤝 Do you know someone locally?","Who could take care of complete cleaning including a linen service where you are? Tell us – we will include them in the workflow, with a cleaning schedule generated from the bookings.",
 "💡 A second income","Cleaning, linen and key handover are in demand in many places. If you organise this anyway, you can offer it to other hosts too – as extra income.",
 "See it for yourself – right here","A real, finished example website from our own properties (in German). Feel free to scroll and swipe.","View the complete example listing with prices, calendar and enquiry ↗",
 "Add-ons","Tap what interests you – it will be included in your enquiry automatically.",
 "🤖 Process enquiries automatically","🎫 Handle tourist tax","💶 Deposits under control","👋 Welcome & thank-you messages","🔄 Sync with Booking.com & Airbnb","coming soon",
 "Enquiry","Your name *","E-mail *","Phone / WhatsApp","Number of properties","Package","Your message","Send enquiry","Your message is ready – please tap Send in your e-mail app.","Terms","Price on request"],
"it":["La vostra struttura su {m} – con un sito tutto vostro","Gli ospiti vi contattano direttamente. Nessuna commissione, nessuna dipendenza dai grandi portali – e un assistente vocale che risponde agli ospiti 24 ore su 24.","Contattateci","Scegliete la soluzione giusta",
 "Inserzione nel portale","Foto, descrizione, prezzi e il vostro punto sulla mappa. Richieste via e-mail o WhatsApp.",
 "Sito web + portale","Un sito proprio con galleria, calcolatore prezzi, calendario e assistente vocale – più l'inserzione nel portale.",
 "Sito web + servizio prenotazioni","Rispondiamo alle richieste, inviamo offerte, controlliamo i pagamenti e gestiamo l'imposta di soggiorno, dove il comune lo consente.",
 "0 % di commissione","🎁 14 giorni di prova gratuita","Richiesta senza impegno","Prova gratis 14 giorni",
 "Servizio completo","Il servizio completo con pulizie, biancheria e consegna chiavi lo offriamo direttamente solo a Mönchgut (Rügen, Germania).",
 "🤝 Conoscete qualcuno sul posto?","Chi potrebbe occuparsi delle pulizie complete, compreso il servizio biancheria? Indicatecelo – lo integriamo nei processi, con un piano pulizie generato dalle prenotazioni.",
 "💡 Un secondo reddito","Pulizie, biancheria e consegna chiavi sono richieste ovunque. Chi le organizza già può offrirle anche ad altri host – come entrata aggiuntiva.",
 "Guardate voi stessi – qui","Un vero sito d'esempio, già in funzione, delle nostre strutture (in tedesco). Scorrete pure.","Vedere l'inserzione d'esempio completa con prezzi, calendario e richiesta ↗",
 "Opzioni aggiuntive","Toccate ciò che vi interessa – verrà incluso automaticamente nella vostra richiesta.",
 "🤖 Gestione automatica delle richieste","🎫 Imposta di soggiorno","💶 Acconti sotto controllo","👋 Messaggi di benvenuto e ringraziamento","🔄 Sincronizzazione con Booking.com e Airbnb","in preparazione",
 "Richiesta","Nome *","E-mail *","Telefono / WhatsApp","Numero di alloggi","Pacchetto","Messaggio","Invia richiesta","Il messaggio è pronto – toccate Invia nella vostra app e-mail.","Condizioni","Prezzo su richiesta"],
"fr":["Votre logement sur {m} – avec votre propre site","Les voyageurs vous contactent directement. Sans commission, sans dépendre des grandes plateformes – avec un assistant vocal qui répond à vos hôtes jour et nuit.","Nous contacter","Choisissez la formule qui vous convient",
 "Annonce sur le portail","Photos, description, prix et votre point sur la carte. Demandes par e-mail ou WhatsApp.",
 "Site web + portail","Votre propre site avec galerie, calculateur de prix, calendrier et assistant vocal – plus l'annonce sur le portail.",
 "Site web + service de réservation","Nous répondons aux demandes, envoyons les offres, vérifions les paiements et gérons la taxe de séjour, lorsque votre commune le permet.",
 "0 % de commission","🎁 14 jours d'essai gratuit","Demande sans engagement","Essai gratuit 14 jours",
 "Service complet","Le service complet avec ménage, linge et remise des clés n'est assuré par nous-mêmes qu'à Mönchgut (Rügen, Allemagne).",
 "🤝 Vous connaissez quelqu'un sur place ?","Qui pourrait assurer le ménage complet, linge de lit compris ? Indiquez-le-nous – nous l'intégrons au déroulement, avec un planning de ménage issu des réservations.",
 "💡 Un revenu complémentaire","Ménage, linge et remise des clés sont recherchés partout. Si vous l'organisez déjà, vous pouvez le proposer à d'autres hôtes – comme revenu supplémentaire.",
 "Voyez par vous-même – ici","Un vrai site d'exemple en ligne, issu de nos propres logements (en allemand). Faites défiler librement.","Voir l'annonce d'exemple complète avec prix, calendrier et demande ↗",
 "Options","Touchez ce qui vous intéresse – ce sera ajouté automatiquement à votre demande.",
 "🤖 Traitement automatique des demandes","🎫 Taxe de séjour","💶 Acomptes sous contrôle","👋 Messages de bienvenue et de remerciement","🔄 Synchronisation Booking.com & Airbnb","en préparation",
 "Demande","Votre nom *","E-mail *","Téléphone / WhatsApp","Nombre de logements","Formule","Votre message","Envoyer la demande","Votre message est prêt – appuyez sur Envoyer dans votre messagerie.","CGV","Prix sur demande"],
"es":["Su alojamiento en {m} – con su propia web","Los huéspedes le contactan directamente. Sin comisión, sin depender de los grandes portales – y con un asistente de voz que responde a sus huéspedes día y noche.","Contactar","Elija lo que mejor le encaje",
 "Anuncio en el portal","Fotos, descripción, precios y su punto en el mapa. Consultas por e-mail o WhatsApp.",
 "Web + portal","Su propia web con galería, calculadora de precios, calendario y asistente de voz – más el anuncio en el portal.",
 "Web + servicio de reservas","Respondemos consultas, enviamos ofertas, comprobamos pagos y gestionamos la tasa turística, donde su municipio lo permita.",
 "0 % de comisión","🎁 14 días de prueba gratis","Consulta sin compromiso","Prueba gratis 14 días",
 "Servicio completo","El servicio completo con limpieza, ropa de cama y entrega de llaves solo lo ofrecemos directamente en Mönchgut (Rügen, Alemania).",
 "🤝 ¿Conoce a alguien en la zona?","¿Quién podría encargarse de la limpieza completa, incluido el servicio de ropa de cama? Díganoslo – lo integramos en el proceso, con un plan de limpieza generado a partir de las reservas.",
 "💡 Un segundo ingreso","Limpieza, ropa de cama y entrega de llaves se buscan en muchos sitios. Si ya lo organiza, puede ofrecerlo también a otros anfitriones – como ingreso adicional.",
 "Véalo usted mismo – aquí","Una web de ejemplo real y en funcionamiento de nuestros propios alojamientos (en alemán). Deslice sin problema.","Ver el anuncio de ejemplo completo con precios, calendario y consulta ↗",
 "Opciones adicionales","Toque lo que le interese – se incluirá automáticamente en su consulta.",
 "🤖 Gestión automática de consultas","🎫 Tasa turística","💶 Anticipos bajo control","👋 Mensajes de bienvenida y agradecimiento","🔄 Sincronización con Booking.com y Airbnb","en preparación",
 "Consulta","Su nombre *","E-mail *","Teléfono / WhatsApp","Número de alojamientos","Paquete","Su mensaje","Enviar consulta","Su mensaje está listo – pulse Enviar en su app de correo.","Condiciones","Precio a consultar"],
"da":["Din bolig på {m} – med din egen hjemmeside","Gæsterne skriver direkte til dig. Ingen provision, ingen afhængighed af de store portaler – og en stemmeassistent, der svarer dine gæster døgnet rundt.","Kontakt os","Vælg det, der passer dig",
 "Opslag på portalen","Billeder, beskrivelse, priser og dit punkt på kortet. Forespørgsler via e-mail eller WhatsApp.",
 "Hjemmeside + portal","Egen hjemmeside med galleri, prisberegner, belægningskalender og stemmeassistent – plus opslag på portalen.",
 "Hjemmeside + bookingservice","Vi besvarer forespørgsler, sender tilbud, tjekker betalinger og håndterer lokale turistafgifter, hvor de findes.",
 "0 % provision","🎁 Prøv gratis i 14 dage","Uforpligtende forespørgsel","Prøv gratis i 14 dage",
 "Fuld service","Fuld service med rengøring, linned og nøgleoverdragelse tilbyder vi selv kun på Mönchgut (Rügen, Tyskland).",
 "🤝 Kender du nogen lokalt?","Hvem kunne stå for den komplette rengøring inklusive linnedservice? Fortæl os det – vi inddrager personen i forløbet med en rengøringsplan ud fra bookingerne.",
 "💡 En ekstra indtægt","Rengøring, linned og nøgleoverdragelse efterspørges mange steder. Organiserer du det allerede, kan du også tilbyde det til andre udlejere – som ekstra indtægt.",
 "Se det selv – her","En rigtig, færdig eksempelside fra vores egne boliger (på tysk). Scroll gerne rundt.","Se det komplette eksempelopslag med priser, kalender og forespørgsel ↗",
 "Tilvalg","Tryk på det, der interesserer dig – det kommer automatisk med i din forespørgsel.",
 "🤖 Automatisk behandling af forespørgsler","🎫 Turistafgifter","💶 Styr på depositum","👋 Velkomst- og takkebeskeder","🔄 Synkronisering med Booking.com & Airbnb","under forberedelse",
 "Forespørgsel","Dit navn *","E-mail *","Telefon / WhatsApp","Antal boliger","Pakke","Din besked","Send forespørgsel","Din besked er klar – tryk på Send i din mailapp.","Vilkår","Pris efter aftale"],
"sv":["Ditt boende på {m} – med en egen webbplats","Gästerna kontaktar dig direkt. Ingen provision, inget beroende av de stora portalerna – och en röstassistent som svarar dina gäster dygnet runt.","Kontakta oss","Välj det som passar dig",
 "Annons på portalen","Bilder, beskrivning, priser och din punkt på kartan. Förfrågningar via e-post eller WhatsApp.",
 "Webbplats + portal","Egen webbplats med galleri, priskalkylator, beläggningskalender och röstassistent – plus annons på portalen.",
 "Webbplats + bokningsservice","Vi svarar på förfrågningar, skickar offerter, kontrollerar betalningar och hanterar eventuella lokala turistavgifter.",
 "0 % provision","🎁 Testa gratis i 14 dagar","Förfrågan utan förpliktelse","Testa gratis i 14 dagar",
 "Helservice","Helservice med städning, sänglinne och nyckelöverlämning erbjuder vi själva bara på Mönchgut (Rügen, Tyskland).",
 "🤝 Känner du någon på orten?","Vem skulle kunna sköta den kompletta städningen inklusive linneservice? Berätta för oss – vi tar med personen i flödet, med ett städschema utifrån bokningarna.",
 "💡 En extra inkomst","Städning, linne och nyckelöverlämning efterfrågas på många håll. Ordnar du det redan kan du erbjuda det till andra värdar också – som extra inkomst.",
 "Se själv – här","En riktig, färdig exempelwebbplats från våra egna boenden (på tyska). Scrolla gärna runt.","Se den kompletta exempelannonsen med priser, kalender och förfrågan ↗",
 "Tillval","Tryck på det som intresserar dig – det följer automatiskt med i din förfrågan.",
 "🤖 Automatisk hantering av förfrågningar","🎫 Turistavgifter","💶 Koll på depositioner","👋 Välkomst- och tackmeddelanden","🔄 Synkronisering med Booking.com & Airbnb","under förberedelse",
 "Förfrågan","Ditt namn *","E-post *","Telefon / WhatsApp","Antal boenden","Paket","Ditt meddelande","Skicka förfrågan","Ditt meddelande är klart – tryck på Skicka i din e-postapp.","Villkor","Pris på förfrågan"],
"nb":["Din bolig på {m} – med egen nettside","Gjestene tar kontakt direkte med deg. Ingen provisjon, ingen avhengighet av de store portalene – og en stemmeassistent som svarer gjestene dine døgnet rundt.","Ta kontakt","Velg det som passer deg",
 "Annonse på portalen","Bilder, beskrivelse, priser og ditt punkt på kartet. Forespørsler via e-post eller WhatsApp.",
 "Nettside + portal","Egen nettside med galleri, priskalkulator, beleggskalender og stemmeassistent – pluss annonse på portalen.",
 "Nettside + bookingservice","Vi svarer på forespørsler, sender tilbud, sjekker betalinger og håndterer eventuelle lokale turistavgifter.",
 "0 % provisjon","🎁 Prøv gratis i 14 dager","Uforpliktende forespørsel","Prøv gratis i 14 dager",
 "Full service","Full service med rengjøring, sengetøy og nøkkeloverlevering tilbyr vi selv bare på Mönchgut (Rügen, Tyskland).",
 "🤝 Kjenner du noen lokalt?","Hvem kunne tatt seg av komplett rengjøring inkludert sengetøyservice? Si fra – vi tar personen med i opplegget, med vaskeplan ut fra bookingene.",
 "💡 En ekstra inntekt","Rengjøring, sengetøy og nøkkeloverlevering etterspørres mange steder. Ordner du dette allerede, kan du også tilby det til andre utleiere – som ekstra inntekt.",
 "Se selv – her","En ekte, ferdig eksempelside fra våre egne boliger (på tysk). Bla gjerne rundt.","Se den komplette eksempelannonsen med priser, kalender og forespørsel ↗",
 "Tilleggsvalg","Trykk på det som interesserer deg – det kommer automatisk med i forespørselen.",
 "🤖 Automatisk behandling av forespørsler","🎫 Turistavgifter","💶 Kontroll på depositum","👋 Velkomst- og takkemeldinger","🔄 Synkronisering med Booking.com & Airbnb","under forberedelse",
 "Forespørsel","Ditt navn *","E-post *","Telefon / WhatsApp","Antall boliger","Pakke","Din melding","Send forespørsel","Meldingen er klar – trykk Send i e-postappen.","Vilkår","Pris etter avtale"],
"fi":["Kohteesi {m}-portaaliin – omalla verkkosivulla","Matkailijat ottavat yhteyttä suoraan sinuun. Ei välityspalkkioita, ei riippuvuutta suurista portaaleista – ja ääniavustaja vastaa vieraillesi ympäri vuorokauden.","Ota yhteyttä","Valitse sinulle sopiva",
 "Ilmoitus portaalissa","Kuvat, kuvaus, hinnat ja kohteesi kartalla. Tiedustelut sähköpostilla tai WhatsAppilla.",
 "Verkkosivu + portaali","Oma verkkosivu, jossa galleria, hintalaskuri, varauskalenteri ja ääniavustaja – sekä ilmoitus portaalissa.",
 "Verkkosivu + varauspalvelu","Vastaamme tiedusteluihin, lähetämme tarjoukset, tarkistamme maksut ja hoidamme mahdolliset paikalliset matkailumaksut.",
 "0 % välityspalkkio","🎁 Kokeile 14 päivää maksutta","Tiedustele sitoumuksetta","Kokeile 14 päivää maksutta",
 "Täyden palvelun paketti","Täyttä palvelua siivouksineen, liinavaatteineen ja avainten luovutuksineen tarjoamme itse vain Mönchgutissa (Rügen, Saksa).",
 "🤝 Tunnetko jonkun paikallisesti?","Kuka voisi hoitaa koko siivouksen liinavaatepalveluineen? Kerro meille – otamme hänet mukaan toimintaan, ja siivousaikataulu syntyy varauksista.",
 "💡 Lisätuloja","Siivousta, liinavaatteita ja avainten luovutusta tarvitaan monessa paikassa. Jos hoidat sen jo, voit tarjota sitä myös muille vuokranantajille – lisätulona.",
 "Katso itse – tässä","Aito, valmis esimerkkisivu omista kohteistamme (saksaksi). Selaa vapaasti.","Katso koko esimerkki-ilmoitus hintoineen, kalentereineen ja tiedustelulomakkeineen ↗",
 "Lisävalinnat","Napauta, mikä kiinnostaa – se lisätään automaattisesti tiedusteluusi.",
 "🤖 Tiedustelujen automaattinen käsittely","🎫 Matkailumaksut","💶 Ennakkomaksut hallinnassa","👋 Tervetulo- ja kiitosviestit","🔄 Synkronointi Booking.comin ja Airbnb:n kanssa","valmisteilla",
 "Tiedustelu","Nimesi *","Sähköposti *","Puhelin / WhatsApp","Kohteiden määrä","Paketti","Viestisi","Lähetä tiedustelu","Viestisi on valmis – napauta Lähetä sähköpostisovelluksessa.","Ehdot","Hinta pyynnöstä"],
}
T = {l: dict(zip(K, v)) for l, v in V.items()}
# Neue Länder: Vermieter-Infoseite vorerst auf Englisch (das Vermietungsportal eu-bnb.com/vermieten übersetzt vollständig)
for _l in ("pt", "hu", "el"):
    T.setdefault(_l, dict(T["en"]))
for l, d in T.items():
    assert len(d) == len(K), l

# Preise je Paket (p1 Portal-Eintrag, p2 Website + Portal, p3 Buchungsservice)
PREISE = {
"de":("9,99 € im Monat oder 99 € im Jahr · 14 Tage gratis","19,99 € im Monat oder 199 € im Jahr · 14 Tage gratis","Preis auf Anfrage"),
"en":("€9.99 per month or €99 per year · 14 days free","€19.99 per month or €199 per year · 14 days free","Price on request"),
"it":("9,99 € al mese o 99 € all'anno · 14 giorni gratis","19,99 € al mese o 199 € all'anno · 14 giorni gratis","Prezzo su richiesta"),
"fr":("9,99 € par mois ou 99 € par an · 14 jours gratuits","19,99 € par mois ou 199 € par an · 14 jours gratuits","Prix sur demande"),
"es":("9,99 € al mes o 99 € al año · 14 días gratis","19,99 € al mes o 199 € al año · 14 días gratis","Precio a consultar"),
"nl":("€ 9,99 per maand of € 99 per jaar · 14 dagen gratis","€ 19,99 per maand of € 199 per jaar · 14 dagen gratis","Prijs op aanvraag"),
"da":("9,99 € om måneden eller 99 € om året · 14 dage gratis","19,99 € om måneden eller 199 € om året · 14 dage gratis","Pris efter aftale"),
"sv":("9,99 € per månad eller 99 € per år · 14 dagar gratis","19,99 € per månad eller 199 € per år · 14 dagar gratis","Pris på förfrågan"),
"nb":("9,99 € per måned eller 99 € per år · 14 dager gratis","19,99 € per måned eller 199 € per år · 14 dager gratis","Pris etter avtale"),
"fi":("9,99 € kuukaudessa tai 99 € vuodessa · 14 päivää ilmaiseksi","19,99 € kuukaudessa tai 199 € vuodessa · 14 päivää ilmaiseksi","Hinta pyynnöstä"),
"pt":("9,99 € por mês ou 99 € por ano · 14 dias grátis","19,99 € por mês ou 199 € por ano · 14 dias grátis","Preço sob consulta"),
"hu":("havi 9,99 € vagy évi 99 € · 14 nap ingyen","havi 19,99 € vagy évi 199 € · 14 nap ingyen","Ár egyeztetés alapján"),
"el":("9,99 € τον μήνα ή 99 € τον χρόνο · 14 ημέρες δωρεάν","19,99 € τον μήνα ή 199 € τον χρόνο · 14 ημέρες δωρεάν","Τιμή κατόπιν αιτήματος"),
}
# Paketnamen und -texte (Dez 2026: KI-Website / Website + Belegungsplan)
NAMEN = {
"de": [
"KI-Website",
"In 10 Minuten mit der KI erstellt: Fotos oder Screenshots hochladen, Text erzählen oder eintippen – wir geben das Format vor. Mit Portal-Eintrag und Anfragen per E-Mail oder WhatsApp.",
"Website + Belegungsplan",
"Alles aus der KI-Website, dazu Belegungsplan, Sprachassistent für Ihre Gäste und alle Extras inklusive."
],
"en": [
"AI website",
"Created with AI in 10 minutes: upload photos or screenshots, speak or type your text – we provide the format. Includes portal listing and enquiries by e-mail or WhatsApp.",
"Website + booking calendar",
"Everything in the AI website, plus booking calendar, a voice assistant for your guests and all extras included."
],
"it": [
"Sito web con IA",
"Creato con l'IA in 10 minuti: caricate foto o screenshot, raccontate o scrivete il testo – il formato lo diamo noi. Con inserzione nel portale e richieste via e-mail o WhatsApp.",
"Sito web + calendario",
"Tutto del sito con IA, più calendario delle disponibilità, assistente vocale per gli ospiti e tutti gli extra inclusi."
],
"fr": [
"Site web IA",
"Créé avec l'IA en 10 minutes : téléversez photos ou captures d'écran, dictez ou tapez votre texte – nous fournissons le format. Avec annonce sur le portail et demandes par e-mail ou WhatsApp.",
"Site web + calendrier",
"Tout le site IA, plus calendrier des disponibilités, assistant vocal pour vos hôtes et tous les extras inclus."
],
"es": [
"Web con IA",
"Creada con IA en 10 minutos: suba fotos o capturas, dicte o escriba el texto – nosotros damos el formato. Con anuncio en el portal y consultas por e-mail o WhatsApp.",
"Web + calendario",
"Todo lo de la web con IA, más calendario de disponibilidad, asistente de voz para sus huéspedes y todos los extras incluidos."
],
"nl": [
"AI-website",
"In 10 minuten met AI gemaakt: foto's of screenshots uploaden, tekst inspreken of typen – wij leveren het format. Met portaalvermelding en aanvragen per e-mail of WhatsApp.",
"Website + kalender",
"Alles van de AI-website, plus beschikbaarheidskalender, spraakassistent voor uw gasten en alle extra's inbegrepen."
],
"da": [
"AI-hjemmeside",
"Lavet med AI på 10 minutter: upload fotos eller skærmbilleder, fortæl eller skriv teksten – vi leverer formatet. Med portalopslag og forespørgsler pr. e-mail eller WhatsApp.",
"Hjemmeside + kalender",
"Alt fra AI-hjemmesiden plus belægningskalender, stemmeassistent til dine gæster og alle ekstra funktioner inkluderet."
],
"sv": [
"AI-webbplats",
"Skapad med AI på 10 minuter: ladda upp foton eller skärmbilder, berätta eller skriv texten – vi står för formatet. Med portalannons och förfrågningar via e-post eller WhatsApp.",
"Webbplats + kalender",
"Allt i AI-webbplatsen plus beläggningskalender, röstassistent för dina gäster och alla extrafunktioner ingår."
],
"nb": [
"AI-nettside",
"Laget med AI på 10 minutter: last opp bilder eller skjermbilder, fortell eller skriv teksten – vi står for formatet. Med portaloppføring og forespørsler på e-post eller WhatsApp.",
"Nettside + kalender",
"Alt i AI-nettsiden, pluss beleggskalender, stemmeassistent for gjestene og alle ekstrafunksjoner inkludert."
],
"fi": [
"Tekoälysivu",
"Valmis tekoälyn avulla 10 minuutissa: lataa kuvia tai kuvakaappauksia, kerro tai kirjoita teksti – me annamme muodon. Sisältää portaali-ilmoituksen ja yhteydenotot sähköpostilla tai WhatsAppilla.",
"Sivu + varauskalenteri",
"Kaikki tekoälysivusta sekä varauskalenteri, ääniavustaja vieraille ja kaikki lisäominaisuudet."
],
"pt": [
"Site com IA",
"Criado com IA em 10 minutos: carregue fotos ou capturas de ecrã, fale ou escreva o texto – nós damos o formato. Com anúncio no portal e pedidos por e-mail ou WhatsApp.",
"Site + calendário",
"Tudo do site com IA, mais calendário de ocupação, assistente de voz para os hóspedes e todos os extras incluídos."
],
"hu": [
"MI-weboldal",
"10 perc alatt MI-vel: töltsön fel fotókat vagy képernyőképeket, mondja el vagy írja be a szöveget – a formátumot mi adjuk. Portálhirdetéssel, megkeresések e-mailben vagy WhatsAppon.",
"Weboldal + naptár",
"Minden az MI-weboldalból, plusz foglaltsági naptár, hangasszisztens a vendégeknek és minden extra benne."
],
"el": [
"Ιστοσελίδα με ΤΝ",
"Έτοιμη με ΤΝ σε 10 λεπτά: ανεβάστε φωτογραφίες ή στιγμιότυπα, πείτε ή γράψτε το κείμενο – τη μορφή τη δίνουμε εμείς. Με καταχώριση στην πύλη και αιτήματα μέσω e-mail ή WhatsApp.",
"Ιστοσελίδα + ημερολόγιο",
"Όλα της ιστοσελίδας με ΤΝ, συν ημερολόγιο διαθεσιμότητας, φωνητικό βοηθό για τους επισκέπτες και όλα τα επιπλέον."
]
}
for l, d in T.items():
    d["pr1"], d["pr2"], d["pr3"] = PREISE.get(l, PREISE["en"])
for l, d in T.items():
    d["p1"], d["p1t"], d["p2"], d["p2t"] = NAMEN.get(l, NAMEN["en"])
