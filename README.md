# Website wds-be (GitHub Pages)

Eén gratis website voor al je apps, met **één privacybeleid** en **één supportpagina** die voor elke app gelden.
Per app staat er een kort blok met wat specifiek is voor die app.

| Pagina | Adres (na publicatie) | Gebruik |
|---|---|---|
| Startpagina | `https://apps.wdservices.be/` | overzicht van je apps |
| Privacybeleid | `https://apps.wdservices.be/privacy/` | **privacybeleid-URL** in Google Play en App Store |
| Support | `https://apps.wdservices.be/support/` | **ondersteunings-URL** in de App Store |
| Engels | `https://apps.wdservices.be/en/…` | dezelfde pagina's in het Engels |

## 1. Gegevens

Contactadres: wdsbe.apps@gmail.com. Wil je later de naam en rechtsvorm van je zaak, het adres of het
ondernemingsnummer toevoegen, zet die dan in `privacy/index.html` en `en/privacy/index.html` bij "Wie zijn wij".
Pas bij elke wijziging van het privacybeleid de datum bovenaan aan.

## 2. Publiceren op GitHub (eenmalig, ±10 minuten)

1. Maak een gratis account op **github.com** met als gebruikersnaam **wds-be**.
2. Maak een nieuwe **public** repository met als naam exact **`wds-be.github.io`**.
3. Klik op *uploading an existing file* en sleep de **inhoud** van deze map erin (`index.html`, `style.css`,
   en de mappen `privacy`, `support`, `en`, `img`). Klik op *Commit changes*.
4. Na een minuutje staat de site op `https://apps.wdservices.be/`.
   (Controleer zo nodig bij *Settings → Pages* dat de bron *Deploy from a branch* / `main` is.)

## 3. Teksten aanpassen of een app toevoegen

Alle pagina's (5 talen: nl, en, fr, de, es) worden gemaakt door `build.py`. Pas de teksten daar aan
(of voeg een app toe aan `APPS`, met het icoon in `img/`) en voer uit:

```powershell
python build.py
```

Commit en push daarna; de site staat binnen een minuut online.
## Later: eigen domein

Wil je later een eigen adres (bv. `wds.be`), dan kan dat gratis via *Settings → Pages → Custom domain*. Doe dat
liefst vóór je de apps indient, of zorg dat het oude adres blijft werken: de URL's staan in de stores en in de apps.
