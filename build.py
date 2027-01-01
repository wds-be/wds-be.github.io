"""
Maakt alle pagina's van de wds-be-website (5 talen) uit de teksten hieronder.

Gebruik:  python build.py
Daarna de map committen en pushen; GitHub Pages zet de site binnen een minuut online.

Nieuwe app toevoegen: voeg een item toe aan APPS (met teksten in alle talen) en zet het icoon in img/.
"""
import html
import os

SITE = 'https://apps.wdservices.be'
EMAIL = 'apps@wdservices.be'
# Bedrijfsgegevens (zoals in de KBO). Adres en telefoon bewust NIET op de site (staan in de KBO).
COMPANY = 'WD-Services BV'
VAT = 'BE 0694.667.478'
COUNTRY = {'nl': 'België', 'en': 'Belgium', 'fr': 'Belgique', 'de': 'Belgien', 'es': 'Bélgica'}
UPDATED = {'nl': '1 januari 2027', 'en': '1 January 2027', 'fr': '1 janvier 2027',
           'de': '1. Januar 2027', 'es': '1 de enero de 2027'}
GITHUB_PRIVACY = 'https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement'

LANGS = ['nl', 'en', 'fr', 'de', 'es']
LANG_NAMES = {'nl': 'Nederlands', 'en': 'English', 'fr': 'Français', 'de': 'Deutsch', 'es': 'Español'}
DPA = {  # gegevensbeschermingsautoriteit (België), per taal
    'nl': ('Gegevensbeschermingsautoriteit', 'https://www.gegevensbeschermingsautoriteit.be'),
    'en': ('Belgian Data Protection Authority', 'https://www.dataprotectionauthority.be'),
    'fr': ('Autorité de protection des données', 'https://www.autoriteprotectiondonnees.be'),
    'de': ('Datenschutzbehörde (Belgien)', 'https://www.datenschutzbehorde.be'),
    'es': ('Autoridad de Protección de Datos de Bélgica', 'https://www.dataprotectionauthority.be'),
}

# ---------------------------------------------------------------- algemene teksten
T = {
'nl': dict(
    nav_apps='Apps', nav_privacy='Privacy', nav_support='Support',
    home_title='wds-be · gratis, kwaliteit, lokaal',
    home_desc='wds-be maakt gratis apps van kwaliteit die volledig lokaal werken: geen reclame, geen tracking, alles blijft op je toestel.',
    hero='Gratis. Kwaliteit. Lokaal.',
    lead='Handige apps zonder reclame en zonder account. Wat je invult, blijft op je eigen toestel.',
    p=[('Gratis', 'Geen abonnement, geen aankopen in de app, geen reclame.'),
       ('Kwaliteit', 'Eenvoudig in gebruik, op gsm en tablet. Enkel de rechten die echt nodig zijn.'),
       ('Lokaal', 'Je gegevens staan op je eigen toestel. Een back-up maak en bewaar je zelf.'),
       ('Privé', 'Geen account en geen tracking. Wij zien niet wat je invult.')],
    ai='Gemaakt met hulp van AI, door ons getest en nagekeken op veiligheid en privacy.',
    our_apps='Onze apps', on_play='Nu op Google Play',
    contact_h='Fout in de app gevonden?',
    contact='Meld het via {email}, met de naam van de app en wat er misloopt. We lezen elke melding, maar kunnen niet altijd persoonlijk antwoorden.',
    soon_play='Google Play: binnenkort', soon_ios='App Store: binnenkort',
    priv_title='Privacybeleid', priv_desc='Privacybeleid voor alle apps van wds-be: geen gegevens verzameld, alles blijft op je toestel.',
    priv_applies='Geldt voor alle apps van wds-be · Laatst bijgewerkt: {date}',
    priv_short_b='Kort samengevat: onze apps verzamelen geen persoonsgegevens.',
    priv_short='Er is geen account, geen reclame, geen analytics en geen tracking. Alles wat je in een app invult, blijft op je eigen toestel. Wij ontvangen er niets van en kunnen het dus ook niet bekijken, delen of verkopen.',
    who_h='Wie zijn wij', who='De apps worden uitgegeven door <strong>wds-be</strong>, een merk van <strong>{company}</strong> ({country}). Ondernemingsnummer en btw: {vat}. Contact: {email}.<br>{company} is verantwoordelijk voor de verwerking van de beperkte gegevens die hieronder bij "Als je ons mailt" en "Deze website" staan.',
    data_h='Wat er met je gegevens gebeurt',
    data=[('Lokaal bewaard.', 'Wat je invult, wordt enkel op je toestel opgeslagen, in de opslag van de app.'),
          ('Geen servers van ons.', 'Onze apps sturen niets naar ons. Wij hebben geen database met gebruikers.'),
          ('Geen derde partijen voor reclame of statistieken.', 'Er zitten geen advertentie-, analytics- of trackingdiensten in onze apps.'),
          ('Openbare informatie ophalen.', 'Sommige apps halen openbare informatie op (bijvoorbeeld bij Wikipedia). Daarbij sturen ze geen persoonsgegevens mee. Zoals bij elke website ziet die dienst wel het IP-adres van je toestel. Welke diensten een app gebruikt, staat hieronder per app.'),
          ('Delen doe je zelf.', 'Als een app iets laat delen (bijvoorbeeld een bericht of een back-upbestand), kies jij met wie en via welke app. Dat valt onder het beleid van de app die je daarvoor kiest.')],
    backup_h='Back-up: jouw verantwoordelijkheid',
    backup='Omdat wij niets bewaren, kunnen wij je gegevens niet terugzetten als je toestel verloren gaat of als je de app verwijdert. Maak daarom zelf geregeld een back-up met de functie in de app, en bewaar dat bestand op een plek die jij kiest (bijvoorbeeld Google Drive, iCloud of je computer). Je toestel zelf kan app-gegevens ook meenemen in je eigen back-up bij Google (Android) of iCloud (iPhone en iPad). Dat regel je in de instellingen van je toestel; wij kunnen er niet aan.',
    perm_h='Rechten van het toestel',
    perm='Onze apps vragen enkel de rechten die nodig zijn om te werken. Ze vragen geen toegang tot je locatie, contacten, camera of microfoon, tenzij dat hieronder bij een app uitdrukkelijk staat en je er zelf toestemming voor geeft.',
    kids_h='Kinderen', kids='TimoTime en TimoWay zijn speciaal voor kinderen gemaakt; onze andere apps zijn dat niet. Geen enkele app verzamelt persoonsgegevens, ook niet van kinderen: er is geen account, geen reclame en geen tracking. In TimoTime en TimoWay volstaat een bijnaam. Links naar buiten, back-ups en het verwijderen van een kind zitten achter een vraag voor volwassenen.',
    del_h='Je gegevens verwijderen', dele='Verwijder de gegevens in de app zelf, of verwijder de app. Bij ons is er niets te verwijderen.',
    rights_h='Je rechten (AVG/GDPR)',
    rights='Onze apps verwerken geen persoonsgegevens van je, dus daar is niets in te zien, te verbeteren of te wissen. Voor je mails aan ons kan je inzage, verbetering of verwijdering vragen via het e-mailadres bovenaan deze pagina. Je kan ook altijd een klacht indienen bij de {dpa}.',
    mail_h='Als je ons mailt', mail='Mail je ons voor support of met een vraag, dan krijgen we je e-mailadres en wat je schrijft. Dat gebruiken we enkel om je te antwoorden, nooit voor reclame, en we geven het aan niemand door. We bewaren je mail tot je vraag afgehandeld is en daarna hoogstens 12 maanden. De grondslag is je eigen verzoek en ons gerechtvaardigd belang om je te helpen.',
    store_h='App-winkels en testers', store='Download je een app via Google Play of de App Store, dan verwerkt die winkel gegevens volgens zijn eigen privacybeleid. Wij krijgen van de winkels enkel algemene cijfers, zoals het aantal installaties, en technische foutmeldingen zonder je naam. Test je een app vóór de publicatie, dan gebruiken we je e-mailadres enkel om je toegang te geven. Vraag je om te stoppen, dan halen we het van de lijst.',
    site_h='Deze website', site='Deze website gebruikt geen cookies, geen analytics en laadt geen lettertypes of scripts van andere partijen. Ze wordt gehost via GitHub Pages (GitHub, Inc.), dat technische gegevens zoals je IP-adres kan registreren om de dienst veilig te laten werken. Zie het <a href="{github}">privacybeleid van GitHub</a>.',
    change_h='Wijzigingen', change='Passen we dit beleid aan, dan vind je de nieuwe versie altijd op deze pagina, met de datum bovenaan.',
    per_app='Per app',
    sup_title='Support', sup_desc='Snel zelf geholpen: antwoorden en tips voor de apps van wds-be.',
    sup_lead='De meeste vragen los je hier meteen zelf op.',
    faq_h='Veelgestelde vragen',
    faq=[('Hoe zet ik mijn gegevens over naar een nieuwe gsm?', 'Maak in de app een back-up (meestal via Instellingen), bewaar het bestand bijvoorbeeld in Google Drive of iCloud, installeer de app op je nieuwe toestel en zet daar de back-up terug.'),
         ('Kunnen jullie mijn gegevens terugzetten?', 'Nee. Onze apps sturen niets naar ons, dus wij hebben geen kopie. Maak daarom zelf geregeld een back-up.'),
         ('Waarom is de app gratis?', 'Omdat we eenvoudige, nuttige apps willen maken, zonder reclame en zonder je gegevens te gebruiken. Een helpdesk hoort daar niet bij; daarom vind je de antwoorden op deze pagina.'),
         ('De app doet raar. Wat nu?', 'Maak eerst een back-up. Installeer dan de laatste versie via de store en herstart je toestel. Dat lost de meeste problemen op.')],
),
'en': dict(
    nav_apps='Apps', nav_privacy='Privacy', nav_support='Support',
    home_title='wds-be · free, quality, local',
    home_desc='wds-be makes free, high-quality apps that run entirely on your device: no ads, no tracking.',
    hero='Free. Quality. Local.',
    lead='Handy apps with no ads and no account. What you enter stays on your own device.',
    p=[('Free', 'No subscription, no in-app purchases, no ads.'),
       ('Quality', 'Easy to use, on phone and tablet. Only the permissions that are really needed.'),
       ('Local', 'Your data stays on your own device. You make and keep your own backup.'),
       ('Private', 'No account and no tracking. We cannot see what you enter.')],
    ai='Built with the help of AI, then tested and checked by us for security and privacy.',
    our_apps='Our apps', on_play='Now on Google Play',
    contact_h='Found a bug?',
    contact='Report it to {email}, with the name of the app and what goes wrong. We read every report, but cannot always reply personally.',
    soon_play='Google Play: coming soon', soon_ios='App Store: coming soon',
    priv_title='Privacy policy', priv_desc='Privacy policy for all wds-be apps: no data collected, everything stays on your device.',
    priv_applies='Applies to all wds-be apps · Last updated: {date}',
    priv_short_b='In short: our apps collect no personal data.',
    priv_short='There is no account, no advertising, no analytics and no tracking. Everything you enter in an app stays on your own device. We receive none of it, so we cannot view, share or sell it.',
    who_h='Who we are', who='The apps are published by <strong>wds-be</strong>, a brand of <strong>{company}</strong> ({country}). Company and VAT number: {vat}. Contact: {email}.<br>{company} is the controller for the limited data described below under "If you email us" and "This website".',
    data_h='What happens to your data',
    data=[('Stored locally.', "What you enter is only saved on your device, in the app's storage."),
          ('No servers of ours.', 'Our apps send nothing to us. We have no user database.'),
          ('No third parties for ads or statistics.', 'Our apps contain no advertising, analytics or tracking services.'),
          ('Fetching public information.', "Some apps fetch public information (for example from Wikipedia). No personal data is sent. As with any website, that service does see your device's IP address. The services each app uses are listed below."),
          ('You decide what to share.', "When an app lets you share something (such as a message or a backup file), you choose who with and through which app. That app's policy then applies.")],
    backup_h='Backup: your responsibility',
    backup="Because we store nothing, we cannot restore your data if you lose your device or delete the app. Make a backup regularly with the app's backup feature and keep that file somewhere you choose (for example Google Drive, iCloud or your computer). Your device itself may also include app data in your own backup with Google (Android) or iCloud (iPhone and iPad). You control this in your device settings; we have no access to it.",
    perm_h='Device permissions',
    perm='Our apps only request the permissions they need to work. They do not request access to your location, contacts, camera or microphone unless explicitly stated for an app below and you give permission yourself.',
    kids_h='Children', kids='TimoTime and TimoWay are made specifically for children; our other apps are not. None of our apps collects personal data, including from children: there is no account, no advertising and no tracking. In TimoTime and TimoWay a nickname is enough. External links, backups and deleting a child are behind a question for grown-ups.',
    del_h='Deleting your data', dele='Delete the data in the app itself, or delete the app. There is nothing to delete on our side.',
    rights_h='Your rights (GDPR)',
    rights='Our apps do not process your personal data, so there is nothing there to access, correct or erase. For emails you sent us, you can ask for access, correction or deletion via the email address at the top of this page. You can always lodge a complaint with the {dpa}.',
    mail_h='If you email us', mail='If you email us for support or with a question, we receive your email address and what you write. We only use it to reply to you, never for marketing, and we do not pass it on to anyone. We keep your email until your question is handled and then for at most 12 months. The legal basis is your own request and our legitimate interest in helping you.',
    store_h='App stores and testers', store='If you download an app from Google Play or the App Store, that store processes data under its own privacy policy. From the stores we only receive general figures, such as the number of installs, and technical error reports without your name. If you test an app before it is published, we only use your email address to give you access. If you ask to stop, we remove it from the list.',
    site_h='This website', site='This website uses no cookies, no analytics and loads no fonts or scripts from other parties. It is hosted on GitHub Pages (GitHub, Inc.), which may log technical data such as your IP address to keep the service secure. See the <a href="{github}">GitHub privacy statement</a>.',
    change_h='Changes', change='If we change this policy, the new version will always be on this page, with the date at the top.',
    per_app='Per app',
    sup_title='Support', sup_desc='Quick self-help: answers and tips for the wds-be apps.',
    sup_lead='Most questions can be solved right here.',
    faq_h='Frequently asked questions',
    faq=[('How do I move my data to a new phone?', 'Make a backup in the app (usually under Settings), save the file in for example Google Drive or iCloud, install the app on your new device and restore the backup there.'),
         ('Can you restore my data?', 'No. Our apps send nothing to us, so we have no copy. Please make a backup regularly.'),
         ('Why is the app free?', 'Because we want to make simple, useful apps without ads and without using your data. That does not include a helpdesk, so you will find the answers on this page.'),
         ('The app is misbehaving. What now?', 'Make a backup first. Then install the latest version from the store and restart your device. That solves most problems.')],
),
'fr': dict(
    nav_apps='Apps', nav_privacy='Confidentialité', nav_support='Support',
    home_title='wds-be · gratuit, qualité, local',
    home_desc='wds-be crée des apps gratuites et de qualité qui fonctionnent entièrement sur votre appareil : sans publicité, sans pistage.',
    hero='Gratuit. Qualité. Local.',
    lead='Des apps pratiques, sans publicité et sans compte. Ce que vous saisissez reste sur votre appareil.',
    p=[('Gratuit', 'Pas d’abonnement, pas d’achats intégrés, pas de publicité.'),
       ('Qualité', 'Simples à utiliser, sur téléphone et tablette. Uniquement les autorisations vraiment nécessaires.'),
       ('Local', 'Vos données restent sur votre appareil. Vous faites et conservez vous-même votre sauvegarde.'),
       ('Privé', 'Pas de compte ni de pistage. Nous ne voyons pas ce que vous saisissez.')],
    ai='Créées avec l’aide de l’IA, puis testées et vérifiées par nous pour la sécurité et la confidentialité.',
    our_apps='Nos apps', on_play='Sur Google Play',
    contact_h='Vous avez trouvé un bug ?',
    contact='Signalez-le à {email}, avec le nom de l’app et ce qui ne va pas. Nous lisons chaque message, mais ne pouvons pas toujours répondre personnellement.',
    soon_play='Google Play : bientôt', soon_ios='App Store : bientôt',
    priv_title='Politique de confidentialité', priv_desc='Politique de confidentialité de toutes les apps wds-be : aucune donnée collectée, tout reste sur votre appareil.',
    priv_applies='S’applique à toutes les apps wds-be · Dernière mise à jour : {date}',
    priv_short_b='En bref : nos apps ne collectent aucune donnée personnelle.',
    priv_short='Pas de compte, pas de publicité, pas d’analytics et pas de pistage. Tout ce que vous saisissez reste sur votre appareil. Nous n’en recevons rien et ne pouvons donc ni le consulter, ni le partager, ni le vendre.',
    who_h='Qui sommes-nous', who='Les apps sont publiées par <strong>wds-be</strong>, une marque de <strong>{company}</strong> ({country}). Numéro d’entreprise et TVA : {vat}. Contact : {email}.<br>{company} est responsable du traitement des données limitées décrites ci-dessous sous « Si vous nous écrivez » et « Ce site web ».',
    data_h='Ce qu’il advient de vos données',
    data=[('Enregistrées localement.', 'Ce que vous saisissez est uniquement enregistré sur votre appareil, dans le stockage de l’app.'),
          ('Aucun serveur chez nous.', 'Nos apps ne nous envoient rien. Nous n’avons aucune base de données d’utilisateurs.'),
          ('Aucun tiers pour la publicité ou les statistiques.', 'Nos apps ne contiennent aucun service de publicité, d’analytics ou de pistage.'),
          ('Informations publiques.', 'Certaines apps récupèrent des informations publiques (par exemple sur Wikipédia), sans envoyer de données personnelles. Comme pour tout site web, ce service voit l’adresse IP de votre appareil. Les services utilisés par chaque app sont indiqués ci-dessous.'),
          ('Vous décidez de ce que vous partagez.', 'Quand une app permet de partager quelque chose (un message ou un fichier de sauvegarde), vous choisissez avec qui et via quelle app. La politique de cette app s’applique alors.')],
    backup_h='Sauvegarde : votre responsabilité',
    backup='Comme nous ne conservons rien, nous ne pouvons pas restaurer vos données si vous perdez votre appareil ou supprimez l’app. Faites donc régulièrement une sauvegarde avec la fonction de l’app et gardez ce fichier où vous le souhaitez (par exemple Google Drive, iCloud ou votre ordinateur). Votre appareil peut aussi inclure les données de l’app dans votre propre sauvegarde Google (Android) ou iCloud (iPhone et iPad). Vous le réglez dans les paramètres de votre appareil ; nous n’y avons pas accès.',
    perm_h='Autorisations de l’appareil',
    perm='Nos apps ne demandent que les autorisations nécessaires à leur fonctionnement. Elles ne demandent pas l’accès à votre position, vos contacts, votre caméra ou votre micro, sauf mention explicite ci-dessous et avec votre accord.',
    kids_h='Enfants', kids='TimoTime et TimoWay sont spécialement conçues pour les enfants ; nos autres apps ne le sont pas. Aucune de nos apps ne collecte de données personnelles, y compris celles des enfants : pas de compte, pas de publicité et pas de pistage. Dans TimoTime et TimoWay, un surnom suffit. Les liens externes, les sauvegardes et la suppression d’un enfant sont protégés par une question pour adultes.',
    del_h='Supprimer vos données', dele='Supprimez les données dans l’app elle-même, ou supprimez l’app. Il n’y a rien à supprimer chez nous.',
    rights_h='Vos droits (RGPD)',
    rights='Nos apps ne traitent pas vos données personnelles : il n’y a donc rien à consulter, corriger ou effacer. Pour vos e-mails, vous pouvez demander l’accès, la rectification ou la suppression via l’adresse e-mail en haut de cette page. Vous pouvez toujours introduire une plainte auprès de l’{dpa}.',
    mail_h='Si vous nous écrivez', mail='Si vous nous écrivez pour du support ou une question, nous recevons votre adresse e-mail et votre message. Nous les utilisons uniquement pour vous répondre, jamais à des fins publicitaires, et nous ne les transmettons à personne. Nous conservons votre e-mail jusqu’au traitement de votre question, puis au maximum 12 mois. La base légale est votre propre demande et notre intérêt légitime à vous aider.',
    store_h='Boutiques d’apps et testeurs', store='Si vous téléchargez une app sur Google Play ou l’App Store, cette boutique traite des données selon sa propre politique de confidentialité. Les boutiques ne nous transmettent que des chiffres généraux, comme le nombre d’installations, et des rapports d’erreur techniques sans votre nom. Si vous testez une app avant sa publication, nous utilisons votre adresse e-mail uniquement pour vous donner accès. Si vous demandez à arrêter, nous la retirons de la liste.',
    site_h='Ce site web', site='Ce site n’utilise pas de cookies ni d’analytics et ne charge aucune police ni aucun script de tiers. Il est hébergé via GitHub Pages (GitHub, Inc.), qui peut enregistrer des données techniques comme votre adresse IP pour la sécurité du service. Voir la <a href="{github}">déclaration de confidentialité de GitHub</a>.',
    change_h='Modifications', change='Si nous modifions cette politique, la nouvelle version se trouvera toujours sur cette page, avec la date en haut.',
    per_app='Par app',
    sup_title='Support', sup_desc='Trouvez vite la solution : réponses et conseils pour les apps wds-be.',
    sup_lead='La plupart des questions trouvent leur réponse ici.',
    faq_h='Questions fréquentes',
    faq=[('Comment transférer mes données vers un nouveau téléphone ?', 'Faites une sauvegarde dans l’app (généralement dans Réglages), enregistrez le fichier par exemple dans Google Drive ou iCloud, installez l’app sur votre nouvel appareil et restaurez-y la sauvegarde.'),
         ('Pouvez-vous restaurer mes données ?', 'Non. Nos apps ne nous envoient rien, nous n’en avons donc aucune copie. Faites régulièrement une sauvegarde.'),
         ('Pourquoi l’app est-elle gratuite ?', 'Parce que nous voulons créer des apps simples et utiles, sans publicité et sans utiliser vos données. Un service d’assistance n’est pas prévu ; vous trouverez donc les réponses sur cette page.'),
         ('L’app ne fonctionne pas bien. Que faire ?', 'Faites d’abord une sauvegarde. Installez ensuite la dernière version depuis le store et redémarrez votre appareil. Cela résout la plupart des problèmes.')],
),
'de': dict(
    nav_apps='Apps', nav_privacy='Datenschutz', nav_support='Support',
    home_title='wds-be · kostenlos, hochwertig, lokal',
    home_desc='wds-be entwickelt kostenlose, hochwertige Apps, die komplett auf deinem Gerät laufen: keine Werbung, kein Tracking.',
    hero='Kostenlos. Hochwertig. Lokal.',
    lead='Praktische Apps ohne Werbung und ohne Konto. Was du eingibst, bleibt auf deinem Gerät.',
    p=[('Kostenlos', 'Kein Abo, keine In-App-Käufe, keine Werbung.'),
       ('Qualität', 'Einfach zu bedienen, auf Handy und Tablet. Nur die Berechtigungen, die wirklich nötig sind.'),
       ('Lokal', 'Deine Daten bleiben auf deinem Gerät. Eine Sicherung erstellst und bewahrst du selbst.'),
       ('Privat', 'Kein Konto und kein Tracking. Wir sehen nicht, was du eingibst.')],
    ai='Mit Hilfe von KI entwickelt, von uns auf Sicherheit und Datenschutz getestet und geprüft.',
    our_apps='Unsere Apps', on_play='Jetzt bei Google Play',
    contact_h='Fehler in der App gefunden?',
    contact='Melde ihn an {email}, mit dem Namen der App und was schiefläuft. Wir lesen jede Meldung, können aber nicht immer persönlich antworten.',
    soon_play='Google Play: demnächst', soon_ios='App Store: demnächst',
    priv_title='Datenschutzerklärung', priv_desc='Datenschutzerklärung für alle Apps von wds-be: keine Daten gesammelt, alles bleibt auf deinem Gerät.',
    priv_applies='Gilt für alle Apps von wds-be · Zuletzt aktualisiert: {date}',
    priv_short_b='Kurz gesagt: Unsere Apps sammeln keine personenbezogenen Daten.',
    priv_short='Es gibt kein Konto, keine Werbung, keine Analyse und kein Tracking. Alles, was du in einer App eingibst, bleibt auf deinem Gerät. Wir erhalten davon nichts und können es daher weder einsehen noch weitergeben oder verkaufen.',
    who_h='Wer wir sind', who='Die Apps werden von <strong>wds-be</strong> herausgegeben, einer Marke der <strong>{company}</strong> ({country}). Unternehmens- und USt-Nummer: {vat}. Kontakt: {email}.<br>{company} ist verantwortlich für die Verarbeitung der wenigen Daten, die unten unter „Wenn du uns schreibst“ und „Diese Website“ beschrieben sind.',
    data_h='Was mit deinen Daten passiert',
    data=[('Lokal gespeichert.', 'Was du eingibst, wird nur auf deinem Gerät im Speicher der App gespeichert.'),
          ('Keine eigenen Server.', 'Unsere Apps senden uns nichts. Wir haben keine Benutzerdatenbank.'),
          ('Keine Dritten für Werbung oder Statistiken.', 'In unseren Apps gibt es keine Werbe-, Analyse- oder Tracking-Dienste.'),
          ('Öffentliche Informationen abrufen.', 'Manche Apps rufen öffentliche Informationen ab (zum Beispiel von Wikipedia). Dabei werden keine personenbezogenen Daten gesendet. Wie bei jeder Website sieht dieser Dienst die IP-Adresse deines Geräts. Welche Dienste eine App nutzt, steht unten bei der jeweiligen App.'),
          ('Teilen entscheidest du.', 'Wenn eine App etwas teilen lässt (etwa eine Nachricht oder eine Sicherungsdatei), wählst du, mit wem und über welche App. Dann gilt die Richtlinie dieser App.')],
    backup_h='Sicherung: deine Verantwortung',
    backup='Da wir nichts speichern, können wir deine Daten nicht wiederherstellen, wenn du dein Gerät verlierst oder die App löschst. Erstelle daher regelmäßig eine Sicherung mit der Funktion in der App und bewahre die Datei an einem Ort deiner Wahl auf (zum Beispiel Google Drive, iCloud oder dein Computer). Dein Gerät kann App-Daten auch in deine eigene Sicherung bei Google (Android) oder iCloud (iPhone und iPad) aufnehmen. Das stellst du in den Einstellungen deines Geräts ein; wir haben darauf keinen Zugriff.',
    perm_h='Geräteberechtigungen',
    perm='Unsere Apps fragen nur die Berechtigungen an, die sie zum Funktionieren brauchen. Sie fragen keinen Zugriff auf Standort, Kontakte, Kamera oder Mikrofon an, es sei denn, das steht unten ausdrücklich bei einer App und du stimmst selbst zu.',
    kids_h='Kinder', kids='TimoTime und TimoWay sind speziell für Kinder gemacht; unsere anderen Apps sind es nicht. Keine unserer Apps sammelt personenbezogene Daten, auch nicht von Kindern: kein Konto, keine Werbung und kein Tracking. In TimoTime und TimoWay genügt ein Spitzname. Externe Links, Sicherungen und das Löschen eines Kindes sind durch eine Frage für Erwachsene geschützt.',
    del_h='Deine Daten löschen', dele='Lösche die Daten in der App selbst oder lösche die App. Bei uns gibt es nichts zu löschen.',
    rights_h='Deine Rechte (DSGVO)',
    rights='Unsere Apps verarbeiten keine personenbezogenen Daten von dir, daher gibt es dort nichts einzusehen, zu berichtigen oder zu löschen. Für deine E-Mails an uns kannst du Auskunft, Berichtigung oder Löschung über die E-Mail-Adresse oben auf dieser Seite verlangen. Du kannst dich jederzeit bei der {dpa} beschweren.',
    mail_h='Wenn du uns schreibst', mail='Wenn du uns für Support oder mit einer Frage schreibst, erhalten wir deine E-Mail-Adresse und deine Nachricht. Wir nutzen sie nur, um dir zu antworten, nie für Werbung, und geben sie an niemanden weiter. Wir bewahren deine E-Mail auf, bis deine Frage erledigt ist, und danach höchstens 12 Monate. Rechtsgrundlage ist deine eigene Anfrage und unser berechtigtes Interesse, dir zu helfen.',
    store_h='App-Stores und Tester', store='Wenn du eine App über Google Play oder den App Store lädst, verarbeitet dieser Store Daten nach seiner eigenen Datenschutzerklärung. Wir erhalten von den Stores nur allgemeine Zahlen, etwa die Anzahl der Installationen, und technische Fehlerberichte ohne deinen Namen. Wenn du eine App vor der Veröffentlichung testest, nutzen wir deine E-Mail-Adresse nur, um dir Zugang zu geben. Möchtest du aufhören, nehmen wir sie von der Liste.',
    site_h='Diese Website', site='Diese Website verwendet keine Cookies und keine Analyse und lädt keine Schriften oder Skripte von Dritten. Sie wird über GitHub Pages (GitHub, Inc.) bereitgestellt, das technische Daten wie deine IP-Adresse protokollieren kann, um den Dienst sicher zu betreiben. Siehe die <a href="{github}">Datenschutzerklärung von GitHub</a>.',
    change_h='Änderungen', change='Ändern wir diese Erklärung, findest du die neue Version immer auf dieser Seite, mit dem Datum oben.',
    per_app='Pro App',
    sup_title='Support', sup_desc='Schnelle Selbsthilfe: Antworten und Tipps zu den Apps von wds-be.',
    sup_lead='Die meisten Fragen klärst du hier gleich selbst.',
    faq_h='Häufige Fragen',
    faq=[('Wie übertrage ich meine Daten auf ein neues Handy?', 'Erstelle in der App eine Sicherung (meist unter Einstellungen), speichere die Datei zum Beispiel in Google Drive oder iCloud, installiere die App auf dem neuen Gerät und stelle dort die Sicherung wieder her.'),
         ('Könnt ihr meine Daten wiederherstellen?', 'Nein. Unsere Apps senden uns nichts, daher haben wir keine Kopie. Erstelle bitte regelmäßig eine Sicherung.'),
         ('Warum ist die App kostenlos?', 'Weil wir einfache, nützliche Apps ohne Werbung und ohne Nutzung deiner Daten machen wollen. Ein Helpdesk gehört nicht dazu, deshalb findest du die Antworten auf dieser Seite.'),
         ('Die App spinnt. Was nun?', 'Erstelle zuerst eine Sicherung. Installiere dann die neueste Version aus dem Store und starte dein Gerät neu. Das löst die meisten Probleme.')],
),
'es': dict(
    nav_apps='Apps', nav_privacy='Privacidad', nav_support='Soporte',
    home_title='wds-be · gratis, calidad, local',
    home_desc='wds-be crea apps gratuitas y de calidad que funcionan totalmente en tu dispositivo: sin anuncios ni rastreo.',
    hero='Gratis. Calidad. Local.',
    lead='Apps prácticas, sin anuncios y sin cuenta. Lo que introduces se queda en tu dispositivo.',
    p=[('Gratis', 'Sin suscripción, sin compras en la app, sin anuncios.'),
       ('Calidad', 'Fáciles de usar, en móvil y tableta. Solo los permisos realmente necesarios.'),
       ('Local', 'Tus datos se quedan en tu dispositivo. La copia de seguridad la haces y guardas tú.'),
       ('Privado', 'Sin cuenta ni rastreo. No vemos lo que introduces.')],
    ai='Creadas con ayuda de IA; las probamos y revisamos nosotros en seguridad y privacidad.',
    our_apps='Nuestras apps', on_play='Ya en Google Play',
    contact_h='¿Has encontrado un error?',
    contact='Comunícalo a {email}, con el nombre de la app y qué falla. Leemos todos los mensajes, pero no siempre podemos responder personalmente.',
    soon_play='Google Play: próximamente', soon_ios='App Store: próximamente',
    priv_title='Política de privacidad', priv_desc='Política de privacidad de todas las apps de wds-be: no se recopilan datos, todo se queda en tu dispositivo.',
    priv_applies='Se aplica a todas las apps de wds-be · Última actualización: {date}',
    priv_short_b='En resumen: nuestras apps no recopilan datos personales.',
    priv_short='No hay cuenta, ni publicidad, ni analíticas, ni rastreo. Todo lo que introduces en una app se queda en tu dispositivo. No recibimos nada, así que no podemos verlo, compartirlo ni venderlo.',
    who_h='Quiénes somos', who='Las apps las publica <strong>wds-be</strong>, una marca de <strong>{company}</strong> ({country}). Número de empresa e IVA: {vat}. Contacto: {email}.<br>{company} es responsable del tratamiento de los pocos datos descritos abajo en «Si nos escribes» y «Este sitio web».',
    data_h='Qué pasa con tus datos',
    data=[('Guardados localmente.', 'Lo que introduces solo se guarda en tu dispositivo, en el almacenamiento de la app.'),
          ('Sin servidores propios.', 'Nuestras apps no nos envían nada. No tenemos base de datos de usuarios.'),
          ('Sin terceros para publicidad o estadísticas.', 'Nuestras apps no contienen servicios de publicidad, analíticas ni rastreo.'),
          ('Información pública.', 'Algunas apps obtienen información pública (por ejemplo de Wikipedia) sin enviar datos personales. Como en cualquier sitio web, ese servicio ve la dirección IP de tu dispositivo. Los servicios que usa cada app se indican más abajo.'),
          ('Tú decides qué compartir.', 'Cuando una app permite compartir algo (un mensaje o un archivo de copia de seguridad), eliges con quién y con qué app. Entonces se aplica la política de esa app.')],
    backup_h='Copia de seguridad: tu responsabilidad',
    backup='Como no guardamos nada, no podemos recuperar tus datos si pierdes el dispositivo o borras la app. Haz una copia de seguridad con regularidad con la función de la app y guarda ese archivo donde quieras (por ejemplo Google Drive, iCloud o tu ordenador). Tu dispositivo también puede incluir los datos de la app en tu propia copia de Google (Android) o iCloud (iPhone y iPad). Lo controlas en los ajustes del dispositivo; nosotros no tenemos acceso.',
    perm_h='Permisos del dispositivo',
    perm='Nuestras apps solo piden los permisos que necesitan para funcionar. No piden acceso a tu ubicación, contactos, cámara o micrófono, salvo que se indique expresamente abajo para una app y tú lo autorices.',
    kids_h='Niños', kids='TimoTime y TimoWay están hechas especialmente para niños; nuestras otras apps no. Ninguna de nuestras apps recopila datos personales, tampoco de niños: no hay cuenta, ni publicidad, ni rastreo. En TimoTime y TimoWay basta con un apodo. Los enlaces externos, las copias de seguridad y la eliminación de un niño están protegidos por una pregunta para adultos.',
    del_h='Borrar tus datos', dele='Borra los datos en la propia app o elimina la app. No hay nada que borrar por nuestra parte.',
    rights_h='Tus derechos (RGPD)',
    rights='Nuestras apps no tratan tus datos personales, así que ahí no hay nada que consultar, corregir o borrar. Para los correos que nos envíes, puedes pedir acceso, rectificación o supresión en la dirección de correo que figura al principio de esta página. Siempre puedes presentar una reclamación ante la {dpa}.',
    mail_h='Si nos escribes', mail='Si nos escribes para pedir ayuda o con una pregunta, recibimos tu dirección de correo y lo que escribes. Solo lo usamos para responderte, nunca para publicidad, y no lo cedemos a nadie. Guardamos tu correo hasta resolver tu pregunta y después como máximo 12 meses. La base legal es tu propia solicitud y nuestro interés legítimo en ayudarte.',
    store_h='Tiendas de apps y probadores', store='Si descargas una app en Google Play o en la App Store, esa tienda trata datos según su propia política de privacidad. De las tiendas solo recibimos cifras generales, como el número de instalaciones, e informes técnicos de errores sin tu nombre. Si pruebas una app antes de su publicación, solo usamos tu correo electrónico para darte acceso. Si pides dejarlo, lo quitamos de la lista.',
    site_h='Este sitio web', site='Este sitio no usa cookies ni analíticas y no carga fuentes ni scripts de terceros. Está alojado en GitHub Pages (GitHub, Inc.), que puede registrar datos técnicos como tu dirección IP para mantener el servicio seguro. Consulta la <a href="{github}">declaración de privacidad de GitHub</a>.',
    change_h='Cambios', change='Si cambiamos esta política, la nueva versión estará siempre en esta página, con la fecha arriba.',
    per_app='Por app',
    sup_title='Soporte', sup_desc='Ayuda rápida: respuestas y consejos para las apps de wds-be.',
    sup_lead='La mayoría de las dudas se resuelven aquí mismo.',
    faq_h='Preguntas frecuentes',
    faq=[('¿Cómo paso mis datos a un móvil nuevo?', 'Haz una copia de seguridad en la app (normalmente en Ajustes), guarda el archivo por ejemplo en Google Drive o iCloud, instala la app en el nuevo dispositivo y restaura allí la copia.'),
         ('¿Podéis recuperar mis datos?', 'No. Nuestras apps no nos envían nada, así que no tenemos ninguna copia. Haz copias de seguridad con regularidad.'),
         ('¿Por qué es gratis la app?', 'Porque queremos crear apps sencillas y útiles, sin anuncios y sin usar tus datos. No incluye un servicio de asistencia; por eso encontrarás las respuestas en esta página.'),
         ('La app no funciona bien. ¿Qué hago?', 'Haz primero una copia de seguridad. Después instala la última versión desde la tienda y reinicia el dispositivo. Eso resuelve la mayoría de los problemas.')],
),
}

# ---------------------------------------------------------------- apps
APPS = [
    dict(
        id='travelpin', name='TravelPin', icon='img/travelpin.png',
        play='https://play.google.com/store/apps/details?id=com.travelpin.app',
        ios=None,  # App Store-link zodra de app daar staat
        desc={
            'nl': 'Hou bij welke landen, hoofdsteden, wereldwonderen en gebieden je al bezocht, en zie al je reizen op één kaart.',
            'en': "Track the countries, capitals, world wonders and territories you've visited, and see all your travels on one map.",
            'fr': 'Gardez la trace des pays, capitales, merveilles du monde et territoires visités, et voyez tous vos voyages sur une carte.',
            'de': 'Halte fest, welche Länder, Hauptstädte, Weltwunder und Gebiete du besucht hast, und sieh alle Reisen auf einer Karte.',
            'es': 'Registra los países, capitales, maravillas del mundo y territorios que has visitado y ve todos tus viajes en un mapa.',
        },
        privacy={
            'nl': ['<strong>Wat je invult</strong> (namen van personen, bezochte plaatsen, datums, notities, wenslijst, vrienden) blijft op je toestel.',
                   '<strong>Wikipedia en Wikimedia Commons</strong> (Wikimedia Foundation): voor uitleg en foto\'s bij plaatsen. Er gaan geen persoonsgegevens mee. Zie het <a href="https://foundation.wikimedia.org/wiki/Policy:Privacy_policy">privacybeleid van Wikimedia</a>.',
                   '<strong>Google Maps</strong>: enkel als je zelf op "Open in Google Maps" tikt. Dan geldt het privacybeleid van Google.',
                   '<strong>Deel mijn reizen</strong>: maakt een bericht met de naam van de persoon en de bezochte plaatsen (geen datums of notities). Jij kiest met wie je het deelt.',
                   '<strong>Rechten</strong>: internet en trillen (voor een korte tik als je iets aanduidt).'],
            'en': ['<strong>What you enter</strong> (names of people, visited places, dates, notes, wish list, friends) stays on your device.',
                   '<strong>Wikipedia and Wikimedia Commons</strong> (Wikimedia Foundation): for descriptions and photos of places. No personal data is sent. See the <a href="https://foundation.wikimedia.org/wiki/Policy:Privacy_policy">Wikimedia privacy policy</a>.',
                   '<strong>Google Maps</strong>: only when you tap "Open in Google Maps" yourself. Google\'s privacy policy then applies.',
                   '<strong>Share my travels</strong>: creates a message with the person\'s name and visited places (no dates or notes). You choose who to share it with.',
                   '<strong>Permissions</strong>: internet and vibration (for a short tap when you mark something).'],
            'fr': ['<strong>Ce que vous saisissez</strong> (noms des personnes, lieux visités, dates, notes, liste d\'envies, amis) reste sur votre appareil.',
                   '<strong>Wikipédia et Wikimedia Commons</strong> (Wikimedia Foundation) : pour les descriptions et photos des lieux. Aucune donnée personnelle n\'est envoyée. Voir la <a href="https://foundation.wikimedia.org/wiki/Policy:Privacy_policy">politique de confidentialité de Wikimedia</a>.',
                   '<strong>Google Maps</strong> : uniquement si vous touchez vous-même « Ouvrir dans Google Maps ». La politique de Google s\'applique alors.',
                   '<strong>Partager mes voyages</strong> : crée un message avec le nom de la personne et les lieux visités (sans dates ni notes). Vous choisissez avec qui le partager.',
                   '<strong>Autorisations</strong> : internet et vibration (pour un léger retour quand vous cochez quelque chose).'],
            'de': ['<strong>Was du eingibst</strong> (Namen von Personen, besuchte Orte, Daten, Notizen, Wunschliste, Freunde) bleibt auf deinem Gerät.',
                   '<strong>Wikipedia und Wikimedia Commons</strong> (Wikimedia Foundation): für Beschreibungen und Fotos von Orten. Es werden keine personenbezogenen Daten gesendet. Siehe die <a href="https://foundation.wikimedia.org/wiki/Policy:Privacy_policy">Datenschutzrichtlinie von Wikimedia</a>.',
                   '<strong>Google Maps</strong>: nur wenn du selbst auf „In Google Maps öffnen" tippst. Dann gilt die Datenschutzerklärung von Google.',
                   '<strong>Meine Reisen teilen</strong>: erstellt eine Nachricht mit dem Namen der Person und den besuchten Orten (keine Daten oder Notizen). Du wählst, mit wem du sie teilst.',
                   '<strong>Berechtigungen</strong>: Internet und Vibration (für ein kurzes Feedback beim Markieren).'],
            'es': ['<strong>Lo que introduces</strong> (nombres de personas, lugares visitados, fechas, notas, lista de deseos, amigos) se queda en tu dispositivo.',
                   '<strong>Wikipedia y Wikimedia Commons</strong> (Wikimedia Foundation): para descripciones y fotos de lugares. No se envían datos personales. Consulta la <a href="https://foundation.wikimedia.org/wiki/Policy:Privacy_policy">política de privacidad de Wikimedia</a>.',
                   '<strong>Google Maps</strong>: solo si tocas tú «Abrir en Google Maps». Entonces se aplica la política de Google.',
                   '<strong>Compartir mis viajes</strong>: crea un mensaje con el nombre de la persona y los lugares visitados (sin fechas ni notas). Tú eliges con quién compartirlo.',
                   '<strong>Permisos</strong>: internet y vibración (para una breve respuesta al marcar algo).'],
        },
        support={
            'nl': ['<strong>Back-up:</strong> Instellingen → Back-up maken / Back-up terugzetten.',
                   '<strong>Uitleg of foto ontbreekt:</strong> die komt van Wikipedia en heeft internet nodig.',
                   '<strong>Reizen vergelijken:</strong> Instellingen → Deel mijn reizen. Je vriend plakt het bericht in zijn of haar app.'],
            'en': ['<strong>Backup:</strong> Settings → Make backup / Restore backup.',
                   '<strong>Description or photo missing:</strong> these come from Wikipedia and need an internet connection.',
                   '<strong>Compare travels:</strong> Settings → Share my travels. Your friend pastes the message into their app.'],
            'fr': ['<strong>Sauvegarde :</strong> Réglages → Créer une sauvegarde / Restaurer une sauvegarde.',
                   '<strong>Description ou photo manquante :</strong> elles viennent de Wikipédia et nécessitent internet.',
                   '<strong>Comparer des voyages :</strong> Réglages → Partager mes voyages. Votre ami colle le message dans son app.'],
            'de': ['<strong>Sicherung:</strong> Einstellungen → Sicherung erstellen / Sicherung wiederherstellen.',
                   '<strong>Beschreibung oder Foto fehlt:</strong> diese kommen von Wikipedia und brauchen Internet.',
                   '<strong>Reisen vergleichen:</strong> Einstellungen → Meine Reisen teilen. Dein Freund fügt die Nachricht in seine App ein.'],
            'es': ['<strong>Copia de seguridad:</strong> Ajustes → Crear copia / Restaurar copia.',
                   '<strong>Falta la descripción o la foto:</strong> vienen de Wikipedia y necesitan internet.',
                   '<strong>Comparar viajes:</strong> Ajustes → Compartir mis viajes. Tu amigo pega el mensaje en su app.'],
        },
    ),
    dict(
        id='dartmetrics', name='DartMetrics', icon='img/dartmetrics.png',
        play='https://play.google.com/store/apps/details?id=com.dartmetrics.app',
        ios=None,  # App Store-link zodra de app daar staat
        desc={
            'nl': 'Scorebord voor darts: X01, Cricket, Killer en Around the Clock. Tik op het dartbord, volg je statistieken en deel de uitslag.',
            'en': 'Darts scoreboard: X01, Cricket, Killer and Around the Clock. Tap the dartboard, follow your statistics and share the result.',
            'fr': 'Tableau de score pour fléchettes : X01, Cricket, Killer et Around the Clock. Touchez la cible, suivez vos statistiques et partagez le résultat.',
            'de': 'Darts-Scoreboard: X01, Cricket, Killer und Around the Clock. Tippe auf die Dartscheibe, verfolge deine Statistiken und teile das Ergebnis.',
            'es': 'Marcador de dardos: X01, Cricket, Killer y Around the Clock. Toca la diana, sigue tus estadísticas y comparte el resultado.',
        },
        privacy={
            'nl': ['<strong>Geen internet.</strong> DartMetrics maakt geen enkele internetverbinding; de app heeft daar zelfs geen toestemming voor.',
                   '<strong>Wat je invult</strong> (namen van spelers, spellen, worpen, historiek en statistieken) blijft op je toestel.',
                   '<strong>Uitslag delen</strong>: maakt een bericht met de uitslag en statistieken. Jij kiest met wie en via welke app je het deelt.',
                   '<strong>Rechten</strong>: enkel trillen (voor een korte tik bij het ingeven).'],
            'en': ['<strong>No internet.</strong> DartMetrics makes no internet connection at all; the app does not even have permission to.',
                   '<strong>What you enter</strong> (player names, games, throws, history and statistics) stays on your device.',
                   '<strong>Share result</strong>: creates a message with the result and statistics. You choose who with and through which app.',
                   '<strong>Permissions</strong>: vibration only (for a short tap when entering throws).'],
            'fr': ['<strong>Pas d\'internet.</strong> DartMetrics n\'établit aucune connexion internet ; l\'app n\'en a même pas l\'autorisation.',
                   '<strong>Ce que vous saisissez</strong> (noms des joueurs, parties, lancers, historique et statistiques) reste sur votre appareil.',
                   '<strong>Partager le résultat</strong> : crée un message avec le résultat et les statistiques. Vous choisissez avec qui et via quelle app.',
                   '<strong>Autorisations</strong> : uniquement la vibration (pour un léger retour lors de la saisie).'],
            'de': ['<strong>Kein Internet.</strong> DartMetrics baut keinerlei Internetverbindung auf; die App hat dafür nicht einmal die Berechtigung.',
                   '<strong>Was du eingibst</strong> (Spielernamen, Spiele, Würfe, Verlauf und Statistiken) bleibt auf deinem Gerät.',
                   '<strong>Ergebnis teilen</strong>: erstellt eine Nachricht mit Ergebnis und Statistiken. Du wählst, mit wem und über welche App.',
                   '<strong>Berechtigungen</strong>: nur Vibration (für ein kurzes Feedback bei der Eingabe).'],
            'es': ['<strong>Sin internet.</strong> DartMetrics no realiza ninguna conexión a internet; la app ni siquiera tiene permiso para ello.',
                   '<strong>Lo que introduces</strong> (nombres de jugadores, partidas, lanzamientos, historial y estadísticas) se queda en tu dispositivo.',
                   '<strong>Compartir resultado</strong>: crea un mensaje con el resultado y las estadísticas. Tú eliges con quién y con qué app.',
                   '<strong>Permisos</strong>: solo vibración (para una breve respuesta al introducir lanzamientos).'],
        },
        support={
            'nl': ['<strong>Back-up:</strong> Instellingen → Back-up maken / Back-up terugzetten.',
                   '<strong>Fout ingegeven?</strong> Tik op "ongedaan maken"; de stand wordt opnieuw berekend.',
                   '<strong>Uitslag delen:</strong> na een spel of via de historiek, bijvoorbeeld naar WhatsApp.'],
            'en': ['<strong>Backup:</strong> Settings → Make backup / Restore backup.',
                   '<strong>Entered something wrong?</strong> Tap "undo"; the score is recalculated.',
                   '<strong>Share result:</strong> after a game or from the history, for example to WhatsApp.'],
            'fr': ['<strong>Sauvegarde :</strong> Réglages → Créer une sauvegarde / Restaurer une sauvegarde.',
                   '<strong>Erreur de saisie ?</strong> Touchez « annuler » ; le score est recalculé.',
                   '<strong>Partager le résultat :</strong> après une partie ou depuis l\'historique, par exemple vers WhatsApp.'],
            'de': ['<strong>Sicherung:</strong> Einstellungen → Sicherung erstellen / Sicherung wiederherstellen.',
                   '<strong>Falsch eingegeben?</strong> Tippe auf „Rückgängig"; der Spielstand wird neu berechnet.',
                   '<strong>Ergebnis teilen:</strong> nach einem Spiel oder über den Verlauf, zum Beispiel per WhatsApp.'],
            'es': ['<strong>Copia de seguridad:</strong> Ajustes → Crear copia / Restaurar copia.',
                   '<strong>¿Te equivocaste?</strong> Toca «deshacer»; el marcador se recalcula.',
                   '<strong>Compartir resultado:</strong> tras una partida o desde el historial, por ejemplo por WhatsApp.'],
        },
    ),
    dict(
        id='timotime', name='TimoTime', icon='img/timotime.png',
        play=None,  # Google Play-link zodra de app daar staat
        ios=None,
        desc={
            'nl': 'Samen met uilprofessor Timo leren kinderen de klok lezen, digitaal en met wijzers, en ontdekken ze dagen, maanden, seizoenen en jaren. De hulp verdwijnt naarmate ze beter worden.',
            'en': 'With Timo, the owl professor, children learn to tell the time, digital and analogue, and discover days, months, seasons and years. The help fades as they improve.',
            'fr': 'Avec Timo, le hibou professeur, les enfants apprennent à lire l’heure, digitale et à aiguilles, et découvrent les jours, les mois, les saisons et les années. L’aide disparaît à mesure qu’ils progressent.',
            'de': 'Mit Timo, dem Eulen-Professor, lernen Kinder die Uhr lesen, digital und mit Zeigern, und entdecken Tage, Monate, Jahreszeiten und Jahre. Die Hilfe verschwindet, je besser sie werden.',
            'es': 'Con Timo, el búho profesor, los niños aprenden a leer el reloj, digital y de agujas, y descubren los días, los meses, las estaciones y los años. La ayuda desaparece a medida que mejoran.',
        },
        privacy={
            'nl': ['<strong>Voor kinderen.</strong> Geen account, geen reclame, geen aankopen en geen tracking.',
                   '<strong>Geen internet.</strong> TimoTime maakt geen enkele internetverbinding; op Android heeft de app daar zelfs geen toestemming voor.',
                   '<strong>Wat je invult</strong> (bijnaam, voortgang en "Mijn agenda": dagindeling, schooldagen, hobby’s, feesten, gebeurtenissen en verjaardag zonder geboortejaar, en het record en de hoed van Timo) blijft enkel op je toestel. We vragen het enkel om de app en de oefeningen persoonlijk te maken. Een bijnaam volstaat; vul liever geen volledige naam in.',
                   '<strong>Inkijken en verwijderen</strong>: als ouder zie je alles in de app zelf. Verwijder een kind via Instellingen, of verwijder de app; dan zijn de gegevens van je toestel weg.',
                   '<strong>Back-upbestand</strong>: dat bevat de bijnaam, de voortgang en de agenda. Jij kiest waar je het bewaart of met wie je het deelt.',
                   '<strong>Vraag voor volwassenen</strong>: de link naar dit privacybeleid, back-ups en het verwijderen van een kind openen pas na een rekensom.',
                   '<strong>Rechten</strong>: enkel trillen (voor een korte tik bij het draaien van de wijzers).'],
            'en': ['<strong>For children.</strong> No account, no advertising, no purchases and no tracking.',
                   '<strong>No internet.</strong> TimoTime makes no internet connection at all; on Android the app does not even have permission to.',
                   '<strong>What you enter</strong> (nickname, progress and "My diary": daily times, school days, hobbies, feasts, events and birthday without the year of birth, and the record and Timo’s hat) stays only on your device. We only ask for it to make the app and the exercises personal. A nickname is enough; please do not enter a full name.',
                   '<strong>Viewing and deleting</strong>: as a parent you can see everything in the app itself. Delete a child in Settings, or delete the app, and the data is gone from your device.',
                   '<strong>Backup file</strong>: it contains the nickname, the progress and the diary. You choose where to keep it or who to share it with.',
                   '<strong>Question for grown-ups</strong>: the link to this privacy policy, backups and deleting a child only open after a sum.',
                   '<strong>Permissions</strong>: vibration only (for a short tap when turning the hands).'],
            'fr': ['<strong>Pour les enfants.</strong> Pas de compte, pas de publicité, pas d’achats et pas de pistage.',
                   '<strong>Pas d’internet.</strong> TimoTime n’établit aucune connexion internet ; sur Android, l’app n’en a même pas l’autorisation.',
                   '<strong>Ce que vous saisissez</strong> (surnom, progression et « Mon agenda » : horaires, jours d’école, loisirs, fêtes, événements et anniversaire sans l’année de naissance, ainsi que le record et le chapeau de Timo) reste uniquement sur votre appareil. Nous le demandons uniquement pour personnaliser l’app et les exercices. Un surnom suffit ; évitez le nom complet.',
                   '<strong>Consulter et supprimer</strong> : en tant que parent, vous voyez tout dans l’app même. Supprimez un enfant dans Réglages, ou supprimez l’app, et les données disparaissent de votre appareil.',
                   '<strong>Fichier de sauvegarde</strong> : il contient le surnom, la progression et l’agenda. Vous choisissez où le garder et avec qui le partager.',
                   '<strong>Question pour adultes</strong> : le lien vers cette politique, les sauvegardes et la suppression d’un enfant ne s’ouvrent qu’après un calcul.',
                   '<strong>Autorisations</strong> : uniquement la vibration (pour un léger retour en tournant les aiguilles).'],
            'de': ['<strong>Für Kinder.</strong> Kein Konto, keine Werbung, keine Käufe und kein Tracking.',
                   '<strong>Kein Internet.</strong> TimoTime baut keinerlei Internetverbindung auf; auf Android hat die App dafür nicht einmal die Berechtigung.',
                   '<strong>Was du eingibst</strong> (Spitzname, Fortschritt und „Mein Planer“: Tageszeiten, Schultage, Hobbys, Feste, Ereignisse und Geburtstag ohne Geburtsjahr, sowie der Rekord und Timos Hut) bleibt nur auf deinem Gerät. Wir fragen nur danach, um die App und die Übungen persönlich zu machen. Ein Spitzname genügt; gib lieber keinen vollständigen Namen ein.',
                   '<strong>Ansehen und löschen</strong>: Als Elternteil siehst du alles in der App selbst. Lösche ein Kind in den Einstellungen oder lösche die App, dann sind die Daten von deinem Gerät verschwunden.',
                   '<strong>Sicherungsdatei</strong>: Sie enthält den Spitznamen, den Fortschritt und den Planer. Du entscheidest, wo du sie aufbewahrst und mit wem du sie teilst.',
                   '<strong>Frage für Erwachsene</strong>: Der Link zu dieser Datenschutzerklärung, Sicherungen und das Löschen eines Kindes öffnen sich erst nach einer Rechenaufgabe.',
                   '<strong>Berechtigungen</strong>: nur Vibration (für ein kurzes Feedback beim Drehen der Zeiger).'],
            'es': ['<strong>Para niños.</strong> Sin cuenta, sin publicidad, sin compras y sin rastreo.',
                   '<strong>Sin internet.</strong> TimoTime no realiza ninguna conexión a internet; en Android la app ni siquiera tiene permiso para ello.',
                   '<strong>Lo que introduces</strong> (apodo, progreso y «Mi agenda»: horarios, días de colegio, aficiones, fiestas, eventos y cumpleaños sin el año de nacimiento, además del récord y el sombrero de Timo) se queda solo en tu dispositivo. Solo lo pedimos para personalizar la app y los ejercicios. Basta con un apodo; mejor no pongas el nombre completo.',
                   '<strong>Consultar y borrar</strong>: como padre o madre lo ves todo en la propia app. Elimina a un niño en Ajustes, o borra la app, y los datos desaparecen de tu dispositivo.',
                   '<strong>Archivo de copia</strong>: contiene el apodo, el progreso y la agenda. Tú eliges dónde guardarlo y con quién compartirlo.',
                   '<strong>Pregunta para adultos</strong>: el enlace a esta política, las copias de seguridad y la eliminación de un niño solo se abren tras resolver una cuenta.',
                   '<strong>Permisos</strong>: solo vibración (para una breve respuesta al girar las agujas).'],
        },
        support={
            'nl': ['<strong>Back-up:</strong> Instellingen → Back-up maken / Back-up terugzetten.',
                   '<strong>Meerdere kinderen:</strong> voeg ze toe bij Instellingen en tik op een naam om te wisselen.',
                   '<strong>De hulp is weg:</strong> dat hoort zo bij een hoger niveau. Zet de schuiver Hulp aan, of maak twee fouten, en ze komt even terug.'],
            'en': ['<strong>Backup:</strong> Settings → Create backup / Restore backup.',
                   '<strong>Several children:</strong> add them in Settings and tap a name to switch.',
                   '<strong>The help is gone:</strong> that is part of a higher level. Turn on the Help switch, or make two mistakes, and it comes back for a moment.'],
            'fr': ['<strong>Sauvegarde :</strong> Réglages → Créer une sauvegarde / Restaurer une sauvegarde.',
                   '<strong>Plusieurs enfants :</strong> ajoutez-les dans Réglages et touchez un nom pour changer.',
                   '<strong>L’aide a disparu :</strong> c’est normal à un niveau plus élevé. Activez Aide, ou faites deux erreurs, et elle revient un moment.'],
            'de': ['<strong>Sicherung:</strong> Einstellungen → Sicherung erstellen / Sicherung wiederherstellen.',
                   '<strong>Mehrere Kinder:</strong> Füge sie in den Einstellungen hinzu und tippe auf einen Namen, um zu wechseln.',
                   '<strong>Die Hilfe ist weg:</strong> Das gehört zu einer höheren Stufe. Schalte Hilfe ein oder mache zwei Fehler, dann kommt sie kurz zurück.'],
            'es': ['<strong>Copia de seguridad:</strong> Ajustes → Crear copia / Restaurar copia.',
                   '<strong>Varios niños:</strong> añádelos en Ajustes y toca un nombre para cambiar.',
                   '<strong>La ayuda ha desaparecido:</strong> es normal en un nivel más alto. Activa Ayuda, o comete dos errores, y vuelve un momento.'],
        },
    ),
    dict(
        id='timoway', name='TimoWay', icon='img/timoway.png',
        play=None,  # Google Play-link zodra de app daar staat
        ios=None,
        desc={
            'nl': 'Samen met uilprofessor Timo leren kinderen links, rechts en rechtdoor, en hoe je de weg volgt en uitlegt. Ze wandelen, plannen routes met kaartjes en maken hun eigen kaart.',
            'en': 'With Timo, the owl professor, children learn left, right and straight on, and how to follow and explain the way. They take walks, plan routes with cards and make their own map.',
            'fr': 'Avec Timo, le hibou professeur, les enfants apprennent la gauche, la droite et tout droit, et comment suivre et expliquer le chemin. Ils se baladent, préparent des trajets avec des cartes et créent leur propre carte.',
            'de': 'Mit Timo, dem Eulen-Professor, lernen Kinder links, rechts und geradeaus und wie man dem Weg folgt und ihn erklärt. Sie spazieren, planen Routen mit Karten und malen ihren eigenen Plan.',
            'es': 'Con Timo, el búho profesor, los niños aprenden izquierda, derecha y todo recto, y cómo seguir y explicar el camino. Pasean, planean rutas con tarjetas y hacen su propio mapa.',
        },
        privacy={
            'nl': ['<strong>Voor kinderen.</strong> Geen account, geen reclame, geen aankopen en geen tracking.',
                   '<strong>Geen internet.</strong> TimoWay maakt geen enkele internetverbinding; op Android heeft de app daar zelfs geen toestemming voor.',
                   '<strong>Wat de app bewaart</strong> (bijnaam, voortgang, de zelfgemaakte kaart, de hoed van Timo en de instellingen) blijft enkel op je toestel. De kaart is een tekening met verzonnen straten; de app vraagt nooit waar je bent of woont. Een bijnaam volstaat; vul liever geen volledige naam in.',
                   '<strong>De stem van Timo</strong>: Timo spreekt met de spraakfunctie van je toestel zelf. De app geeft die functie de zin die Timo zegt, soms met de bijnaam erin, en kiest enkel stemmen die zonder internet werken. De app neemt niets op en gebruikt de microfoon niet. Je kan de stem uitzetten bij Instellingen.',
                   '<strong>Inkijken en verwijderen</strong>: als ouder zie je alles in de app zelf. Verwijder een kind via Instellingen, of verwijder de app; dan zijn de gegevens van je toestel weg.',
                   '<strong>Back-upbestand</strong>: dat bevat de bijnaam, de voortgang en de zelfgemaakte kaart. Jij kiest waar je het bewaart of met wie je het deelt.',
                   '<strong>Vraag voor volwassenen</strong>: de link naar dit privacybeleid, back-ups en het verwijderen van een kind openen pas na een rekensom.',
                   '<strong>Rechten</strong>: enkel trillen (voor een korte tik bij het spelen).'],
            'en': ['<strong>For children.</strong> No account, no advertising, no purchases and no tracking.',
                   '<strong>No internet.</strong> TimoWay makes no internet connection at all; on Android the app does not even have permission to.',
                   '<strong>What the app stores</strong> (nickname, progress, the home-made map, Timo’s hat and the settings) stays only on your device. The map is a drawing with made-up streets; the app never asks where you are or live. A nickname is enough; please do not enter a full name.',
                   '<strong>Timo’s voice</strong>: Timo speaks using your device’s own speech feature. The app gives it the sentence Timo says, sometimes including the nickname, and only chooses voices that work without internet. The app records nothing and does not use the microphone. You can turn the voice off in Settings.',
                   '<strong>Viewing and deleting</strong>: as a parent you can see everything in the app itself. Delete a child in Settings, or delete the app, and the data is gone from your device.',
                   '<strong>Backup file</strong>: it contains the nickname, the progress and the home-made map. You choose where to keep it or who to share it with.',
                   '<strong>Question for grown-ups</strong>: the link to this privacy policy, backups and deleting a child only open after a sum.',
                   '<strong>Permissions</strong>: vibration only (for a short tap while playing).'],
            'fr': ['<strong>Pour les enfants.</strong> Pas de compte, pas de publicité, pas d’achats et pas de pistage.',
                   '<strong>Pas d’internet.</strong> TimoWay n’établit aucune connexion internet ; sur Android, l’app n’en a même pas l’autorisation.',
                   '<strong>Ce que l’app conserve</strong> (surnom, progression, carte créée par l’enfant, chapeau de Timo et réglages) reste uniquement sur votre appareil. La carte est un dessin avec des rues inventées ; l’app ne demande jamais où vous êtes ni où vous habitez. Un surnom suffit ; évitez le nom complet.',
                   '<strong>La voix de Timo</strong> : Timo parle avec la synthèse vocale de votre appareil. L’app lui transmet la phrase que dit Timo, parfois avec le surnom, et choisit uniquement des voix qui fonctionnent sans internet. L’app n’enregistre rien et n’utilise pas le micro. Vous pouvez couper la voix dans Réglages.',
                   '<strong>Consulter et supprimer</strong> : en tant que parent, vous voyez tout dans l’app même. Supprimez un enfant dans Réglages, ou supprimez l’app, et les données disparaissent de votre appareil.',
                   '<strong>Fichier de sauvegarde</strong> : il contient le surnom, la progression et la carte créée. Vous choisissez où le garder et avec qui le partager.',
                   '<strong>Question pour adultes</strong> : le lien vers cette politique, les sauvegardes et la suppression d’un enfant ne s’ouvrent qu’après un calcul.',
                   '<strong>Autorisations</strong> : uniquement la vibration (pour un léger retour pendant le jeu).'],
            'de': ['<strong>Für Kinder.</strong> Kein Konto, keine Werbung, keine Käufe und kein Tracking.',
                   '<strong>Kein Internet.</strong> TimoWay baut keinerlei Internetverbindung auf; auf Android hat die App dafür nicht einmal die Berechtigung.',
                   '<strong>Was die App speichert</strong> (Spitzname, Fortschritt, der selbst gemalte Plan, Timos Hut und die Einstellungen) bleibt nur auf deinem Gerät. Der Plan ist eine Zeichnung mit erfundenen Straßen; die App fragt nie, wo du bist oder wohnst. Ein Spitzname genügt; gib lieber keinen vollständigen Namen ein.',
                   '<strong>Timos Stimme</strong>: Timo spricht mit der Sprachausgabe deines Geräts. Die App übergibt ihr den Satz, den Timo sagt, manchmal mit dem Spitznamen, und wählt nur Stimmen, die ohne Internet funktionieren. Die App nimmt nichts auf und nutzt das Mikrofon nicht. Du kannst die Stimme in den Einstellungen ausschalten.',
                   '<strong>Ansehen und löschen</strong>: Als Elternteil siehst du alles in der App selbst. Lösche ein Kind in den Einstellungen oder lösche die App, dann sind die Daten von deinem Gerät verschwunden.',
                   '<strong>Sicherungsdatei</strong>: Sie enthält den Spitznamen, den Fortschritt und den selbst gemalten Plan. Du entscheidest, wo du sie aufbewahrst und mit wem du sie teilst.',
                   '<strong>Frage für Erwachsene</strong>: Der Link zu dieser Datenschutzerklärung, Sicherungen und das Löschen eines Kindes öffnen sich erst nach einer Rechenaufgabe.',
                   '<strong>Berechtigungen</strong>: nur Vibration (für ein kurzes Feedback beim Spielen).'],
            'es': ['<strong>Para niños.</strong> Sin cuenta, sin publicidad, sin compras y sin rastreo.',
                   '<strong>Sin internet.</strong> TimoWay no realiza ninguna conexión a internet; en Android la app ni siquiera tiene permiso para ello.',
                   '<strong>Lo que guarda la app</strong> (apodo, progreso, el mapa creado por el niño, el sombrero de Timo y los ajustes) se queda solo en tu dispositivo. El mapa es un dibujo con calles inventadas; la app nunca pregunta dónde estás ni dónde vives. Basta con un apodo; mejor no pongas el nombre completo.',
                   '<strong>La voz de Timo</strong>: Timo habla con la función de voz de tu dispositivo. La app le pasa la frase que dice Timo, a veces con el apodo, y solo elige voces que funcionan sin internet. La app no graba nada ni usa el micrófono. Puedes desactivar la voz en Ajustes.',
                   '<strong>Consultar y borrar</strong>: como padre o madre lo ves todo en la propia app. Elimina a un niño en Ajustes, o borra la app, y los datos desaparecen de tu dispositivo.',
                   '<strong>Archivo de copia</strong>: contiene el apodo, el progreso y el mapa creado. Tú eliges dónde guardarlo y con quién compartirlo.',
                   '<strong>Pregunta para adultos</strong>: el enlace a esta política, las copias de seguridad y la eliminación de un niño solo se abren tras resolver una cuenta.',
                   '<strong>Permisos</strong>: solo vibración (para una breve respuesta al jugar).'],
        },
        support={
            'nl': ['<strong>Timo praat niet:</strong> kijk of "Timo praat" aanstaat bij Instellingen en of het geluid van je toestel aanstaat. Heeft je toestel nog geen offline stem in jouw taal, voeg die dan toe in de instellingen van je toestel, bij tekst-naar-spraak.',
                   '<strong>Mijn kaart heeft een slotje:</strong> die gaat open na de eerste ster bij Route plannen.',
                   '<strong>Back-up:</strong> Instellingen → Back-up maken / Back-up terugzetten.',
                   '<strong>Meerdere kinderen:</strong> voeg ze toe bij Instellingen en tik op een naam om te wisselen.'],
            'en': ['<strong>Timo does not talk:</strong> check that "Timo talks" is on in Settings and that your device’s sound is on. If your device has no offline voice in your language yet, add one in the device settings, under text-to-speech.',
                   '<strong>My map has a lock:</strong> it opens after the first star in Plan a route.',
                   '<strong>Backup:</strong> Settings → Create backup / Restore backup.',
                   '<strong>Several children:</strong> add them in Settings and tap a name to switch.'],
            'fr': ['<strong>Timo ne parle pas :</strong> vérifiez que « Timo parle » est activé dans Réglages et que le son de l’appareil est activé. Si votre appareil n’a pas encore de voix hors ligne dans votre langue, ajoutez-en une dans ses réglages, sous synthèse vocale.',
                   '<strong>Ma carte est verrouillée :</strong> elle s’ouvre après la première étoile de Préparer un trajet.',
                   '<strong>Sauvegarde :</strong> Réglages → Créer une sauvegarde / Restaurer une sauvegarde.',
                   '<strong>Plusieurs enfants :</strong> ajoutez-les dans Réglages et touchez un nom pour changer.'],
            'de': ['<strong>Timo spricht nicht:</strong> Prüfe, ob „Timo spricht“ in den Einstellungen an ist und der Ton deines Geräts eingeschaltet ist. Hat dein Gerät noch keine Offline-Stimme in deiner Sprache, füge sie in den Geräteeinstellungen unter Sprachausgabe hinzu.',
                   '<strong>Mein Plan hat ein Schloss:</strong> Er öffnet sich nach dem ersten Stern bei Route planen.',
                   '<strong>Sicherung:</strong> Einstellungen → Sicherung erstellen / Sicherung wiederherstellen.',
                   '<strong>Mehrere Kinder:</strong> Füge sie in den Einstellungen hinzu und tippe auf einen Namen, um zu wechseln.'],
            'es': ['<strong>Timo no habla:</strong> comprueba que «Timo habla» esté activado en Ajustes y que el sonido del dispositivo esté encendido. Si tu dispositivo aún no tiene una voz sin conexión en tu idioma, añádela en sus ajustes, en texto a voz.',
                   '<strong>Mi mapa tiene un candado:</strong> se abre tras la primera estrella en Planear una ruta.',
                   '<strong>Copia de seguridad:</strong> Ajustes → Crear copia / Restaurar copia.',
                   '<strong>Varios niños:</strong> añádelos en Ajustes y toca un nombre para cambiar.'],
        },
    ),
]

# ---------------------------------------------------------------- opbouw
PRINCIPLE_ICONS = [  # eenvoudige lijniconen (geen emoji)
    '<path d="M20 12v10H4V12M2 7h20v5H2zM12 22V7M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z"/>',
    '<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="M22 4 12 14.01l-3-3"/>',
    '<rect x="5" y="2" width="14" height="20" rx="2.5"/><path d="M11 18h2"/>',
    '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
]


def base(lang: str) -> str:
    return '/' if lang == 'nl' else f'/{lang}/'


def page(lang, section, title, desc, body):
    t = T[lang]
    sub = {'home': '', 'privacy': 'privacy/', 'support': 'support/'}[section]
    nav = ''.join(
        f'<a href="{base(lang)}{s}"{" aria-current=\"page\"" if section == k else ""}>{t[n]}</a>'
        for k, s, n in [('home', '', 'nav_apps'), ('privacy', 'privacy/', 'nav_privacy'), ('support', 'support/', 'nav_support')])
    langs = ''.join(
        f'<option value="{base(l)}{sub}"{" selected" if l == lang else ""}>{LANG_NAMES[l]}</option>' for l in LANGS)
    alternates = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{base(l)}{sub}">' for l in LANGS)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{base(lang)}{sub}">
{alternates}
<link rel="stylesheet" href="/style.css">
<link rel="icon" href="/img/wds-be.svg" type="image/svg+xml">
<link rel="icon" href="/img/wds-be-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/img/wds-be-180.png">
</head>
<body>
<header><div class="wrap">
  <a class="brand" href="{base(lang)}"><img class="logo" src="/img/wds-be.svg" alt="" width="28" height="28"><b>wds<span>-be</span></b></a>
  <nav>{nav}
    <select class="lang" aria-label="Language" onchange="location.href=this.value">{langs}</select>
  </nav>
</div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap">wds-be · {COMPANY} · {VAT} · <a href="{base(lang)}support/#contact">Contact</a></div></footer>
</body>
</html>
'''


def mail():
    return f'<a href="mailto:{EMAIL}">{EMAIL}</a>'


def store(url, label, soon):
    """Knop naar de store, of "binnenkort" zolang de app er nog niet staat"""
    return f'<a class="pill store" href="{html.escape(url)}">{label}</a>' if url else f'<span class="pill soon">{soon}</span>'


def home(lang):
    t = T[lang]
    cards = ''.join(
        f'<div class="card"><svg class="pi" viewBox="0 0 24 24" aria-hidden="true">{PRINCIPLE_ICONS[i]}</svg>'
        f'<strong>{h}</strong><p>{p}</p></div>' for i, (h, p) in enumerate(t['p']))
    apps = ''.join(f'''
  <div class="card app" id="{a['id']}">
    <img src="/{a['icon']}" alt="">
    <div>
      <h3>{a['name']}</h3>
      <p>{a['desc'][lang]}</p>
      <div class="links">
        {store(a.get('play'), t['on_play'], t['soon_play'])}
        {store(a.get('ios'), 'App Store', t['soon_ios'])}
        <a class="pill" href="{base(lang)}privacy/#{a['id']}">{t['nav_privacy']}</a>
        <a class="pill" href="{base(lang)}support/#{a['id']}">{t['nav_support']}</a>
      </div>
    </div>
  </div>''' for a in APPS)
    body = f'''  <h1>{t['hero']}</h1>
  <p class="lead">{t['lead']}</p>
  <h2>{t['our_apps']}</h2>{apps}
  <div class="principles">{cards}</div>
  <p class="small">{t['ai']}</p>'''
    return page(lang, 'home', t['home_title'], t['home_desc'], body)


def privacy(lang):
    t = T[lang]
    dpa = f'<a href="{DPA[lang][1]}">{DPA[lang][0]}</a>'
    data = ''.join(f'<li><strong>{b}</strong> {x}</li>' for b, x in t['data'])
    per_app = ''.join(
        f'<div class="card" id="{a["id"]}"><h3>{a["name"]}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in a['privacy'][lang]) + '</ul></div>'
        for a in APPS)
    body = f'''  <h1>{t['priv_title']}</h1>
  <p class="small">{t['priv_applies'].format(date=UPDATED[lang])}</p>
  <div class="card"><strong>{t['priv_short_b']}</strong> {t['priv_short']}</div>
  <h2>{t['who_h']}</h2><p>{t['who'].format(email=mail(), company=COMPANY, country=COUNTRY[lang], vat=VAT)}</p>
  <h2>{t['data_h']}</h2><ul>{data}</ul>
  <h2>{t['backup_h']}</h2><p>{t['backup']}</p>
  <h2>{t['perm_h']}</h2><p>{t['perm']}</p>
  <h2>{t['mail_h']}</h2><p>{t['mail']}</p>
  <h2>{t['store_h']}</h2><p>{t['store']}</p>
  <h2>{t['site_h']}</h2><p>{t['site'].format(github=GITHUB_PRIVACY)}</p>
  <h2>{t['kids_h']}</h2><p>{t['kids']}</p>
  <h2>{t['del_h']}</h2><p>{t['dele']}</p>
  <h2>{t['rights_h']}</h2><p>{t['rights'].format(email=mail(), dpa=dpa)}</p>
  <h2>{t['change_h']}</h2><p>{t['change']}</p>
  <h2>{t['per_app']}</h2>
  {per_app}'''
    return page(lang, 'privacy', f"{t['priv_title']} · wds-be", t['priv_desc'], body)


def support(lang):
    t = T[lang]
    faq = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in t['faq'])
    per_app = ''.join(
        f'<div class="card" id="{a["id"]}"><h3>{a["name"]}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in a['support'][lang]) + '</ul></div>'
        for a in APPS)
    body = f'''  <h1>{t['sup_title']}</h1>
  <p class="lead">{t['sup_lead']}</p>
  <h2>{t['faq_h']}</h2>
  {faq}
  {per_app}
  <div id="contact"><h3>{t['contact_h']}</h3><p class="small">{t['contact'].format(email=mail())}</p></div>'''
    return page(lang, 'support', f"{t['sup_title']} · wds-be", t['sup_desc'], body)


def write(path, text):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w', encoding='utf8', newline='\n') as f:
        f.write(text)


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    for lang in LANGS:
        root = '' if lang == 'nl' else f'{lang}/'
        write(f'{root}index.html', home(lang))
        write(f'{root}privacy/index.html', privacy(lang))
        write(f'{root}support/index.html', support(lang))
    print('Klaar:', len(LANGS) * 3, "pagina's")
