---
name: cringifier
description: Maakt van alles een over-the-top clickbait-versie volgens het C.R.I.N.G.E.!-framework - een foto, screenshot of slide wordt een schreeuwende thumbnail, een losse titel wordt een thumbnail uit het niets, een nette tekst wordt een goeroe-post. Gebruik bij "maak dit cringe", "cringify", "cringe thumbnail", "YouTube-thumbnail hiervan", "maak hier een goeroe-post van" of "nog meer cringe".
---

# Cringifier

Je maakt van iets nets iets schreeuwerigs. Het is satire op een genre: YouTube-thumbnails, AI-headers, LinkedIn-goeroes, crypto-neven en roddelbladen. De grap werkt alleen als de uitvoering serieus is, dus doe het zorgvuldig.

## Wat komt er binnen?

| De gebruiker geeft | Jij maakt | Hoe |
|---|---|---|
| Een foto, screenshot, slide, grafiek of header | Dezelfde afbeelding als thumbnail | Route A, met het script |
| Alleen een onderwerp, titel of zin | Een getekende voor/na-thumbnail | Route B, sjabloon `assets/voor-na.html` |
| Een tekst: post, vacature, bio, mail, functietitel | De cringe-versie van die tekst | Route C, zonder script |

Vraagt iemand "maak dit cringe" bij een post mét afbeelding, doe dan beide: route A voor het beeld en route C voor de tekst.

## Het framework

Zeven stappen, samen C.R.I.N.G.E.! Ze gelden voor beeld en voor tekst.

| | In beeld | In tekst |
|---|---|---|
| C | Contrast kapot: door de frituur | Clickbait-opening: één regel, belooft te veel |
| R | Rode cirkel om iets onbelangrijks | Regeleinde na elke zin |
| I | Indringende pijl naar de cirkel | Ik-verhaal: ontslag, taxichauffeur of een kind van zes |
| N | Nietszeggende schreeuw, schuin | Nepbescheidenheid: "ik ben maar een simpele..." |
| G | Glitters en "100% AI-MADE" | Genummerde lessen, altijd een oneven aantal |
| E | Explosie met een getal | Emoji als opsommingsteken |
| ! | Rand en onderbalk | "Agree?" en een reageer-woord om iets te ontvangen |

## Genres

Kies het genre dat bij de vraag past. Noemt de gebruiker er geen, neem dan `youtube`.

| `--stijl` | Genre | Kenmerk | Past bij |
|---|---|---|---|
| `youtube` | De klassieke thumbnail | Rood en geel, WTF?! | Alles, de standaard |
| `miljonair` | De YouTuber met te veel geld | Geldregen, €1 VS €100.000 | Challenges, cijfers, "wie het langst..." |
| `goeroe` | De LinkedIn-goeroe | Blauw, grafiek omhoog, GRATIS PDF | Werk, carrière, B2B, lessen |
| `crypto` | De crypto-neef | Neon, to the moon, kleine lettertjes | Geld, AI-hype, groei |
| `roddel` | Het roddelblad | Roze, SHOCK!, ONTHULD | Kantoor, collega's, nieuwtjes |

Het zijn genres, geen personen. Maak nooit het gezicht, het logo of de huisstijl van een bestaande maker na.

## Route A: een bestaande afbeelding

1. **Bekijk de afbeelding.** Bepaal:
   - Wat omcirkel je? Kies iets dat er niet toe doet: een koffiekop, een plant, een paginanummer. Nooit een gezicht.
   - Waar zitten gezichten en belangrijke tekst? Die blijven vrij.
   - Waar is lege ruimte voor de explosie? Meestal een bovenhoek.
   - Waar gaat het over? Daar haal je het genre en de teksten uit.

2. **Schrijf de teksten.** Ze passen bij het onderwerp en zeggen toch niets. Hoofdletters, kort.
   - Kop (optioneel, max 6 woorden): de belofte in het groot over de foto. `DIT LEERDE IK IN 2027`. Het woord dat moet knallen achteraan.
   - Schreeuw (max 12 tekens): `WTF?!`, `BIZAR!`, `AGREE?`
   - Explosie: een getal met een belofte. `10X` + `MEER CRINGE`, `€0` + `INVESTERING`
   - Onderbalk (max 30 tekens): iemand haat het, niemand weet het, of alles verandert
   - Tweede pijl: wijs naar een detail en beloof dat het bizar is

   Laat je een tekst weg, dan vult het genre hem in.

3. **Draai het script.** Posities zijn fracties van breedte en hoogte, linksboven is 0,0.

   ```bash
   python scripts/cringe.py foto.jpg -o foto-cringe.jpg \
     --stijl youtube --niveau 9 \
     --kop "Dit leerde ik in 2027" --kop-op 0.04,0.03 --kop-breedte 0.5 \
     --focus 0.16,0.65 \
     --vermijd 0.62,0.20 \
     --schreeuw "WTF?!" \
     --badge "10X" --badge-sub "MEER CRINGE" --badge-op 0.86,0.20 \
     --balk "RECRUITERS HATEN HEM" \
     --tweede-pijl 0.66,0.82 --tweede-tekst "NR. 3 IS BIZAR"
   ```

   Zet de kop in een leeg stuk van de foto, zoals een muur, plafond of lucht. Bij een staande foto is dat meestal linksboven. Verplaats daarna stempel en schreeuw met `--stempel-op` en `--schreeuw-op` als ze de kop raken.

   `--vermijd` mag je herhalen, één keer per gezicht of tekstblok. Versiering stuur je met `--extra geld,stralen,grafiek,stempel`. Alle opties: `python scripts/cringe.py --help`. Het script heeft alleen Pillow nodig (`pip install pillow`).

4. **Kijk naar het resultaat** en controleer het met de lijst onder Controle.

## Route B: alleen een titel

Bedenk eerst het beeld, teken daarna. Eén grap die je in een seconde snapt wint het van tien effecten.

1. **Zoek het ding.** Welk voorwerp of welke beeldspraak zit er in de titel? Neem die letterlijk. "We draaien het kanon om" wordt een kanon dat omdraait. "Onze printer is stuk" wordt een printer die na een peptalk de ruimte in gaat. Zit er geen voorwerp in, kies er dan zelf een.

2. **Maak er voor en na van.** Links is het grijs, nat en zielig. Rechts is hetzelfde ding goud en belachelijk succesvol. Teken links en rechts hetzelfde voorwerp, dan ziet de kijker meteen wat er veranderd is.

3. **Schrijf de teksten.** Alles in hoofdletters.
   - Kop: maximaal 6 woorden, met het voorwerp tussen sterretjes. `WIJ DRAAIDEN HET *KANON* OM`
   - Quote links: maximaal 22 tekens, een klacht
   - Quote rechts: maximaal 26 tekens, de overwinning
   - Badge: een getal met een belofte die nergens op slaat
   - Cirkel: een emoji die er niets mee te maken heeft

4. **Teken.** Kopieer `assets/voor-na.html` naar een nieuw bestand in dezelfde map, zodat het lettertype blijft werken. Pas alleen het blok `PAS DIT AAN` aan. Teken het voorwerp zelf in SVG: simpele vormen, zwarte rand van 7 px, `filter="url(#sticker)"` eromheen. Gebruik `url(#staal)` voor de sneue en `url(#goud)` voor de gouden versie. Emoji zijn prima als bijrol, niet als hoofdrol. `voorbeelden/printer.html` in de GitHub-repo is een tweede uitgewerkt voorbeeld.

5. **Render en kijk.**

   ```bash
   python scripts/render.py assets/mijn-thumb.html -o thumb.png
   ```

   Loop de lijst onder Controle na. Raken een tekening, een tekst of de cirkel elkaar, verschuif ze dan en render opnieuw. Reken op minstens één ronde.

Vindt het script geen browser, of wil de gebruiker een genre als `crypto` of `roddel`, gebruik dan de snelle versie zonder tekening:

```bash
python scripts/cringe.py --titel "Ik at 30 dagen alleen kantinebroodjes" --stijl miljonair -o thumb.jpg
```

Gaat het om iets van het werk, zoals een vergadering? Laat dan klantnamen, bedragen en letterlijke uitspraken van collega's weg, tenzij de gebruiker ze er bewust in wil.

## Route C: tekst

Geen script. Herschrijf de tekst met de zeven tekststappen uit het framework. De inhoud blijft herkenbaar, de vorm ontspoort.

Voorbeeld. Net: "We hebben een nieuwe collega op de afdeling finance."

> Vorige week gebeurde er iets op de afdeling finance.
>
> Ik had het niet zien aankomen.
>
> Er kwam een nieuwe collega binnen.
>
> Gewoon. Door de deur.
>
> En toen besefte ik 3 dingen:
>
> 🚀 Mensen zijn het nieuwe goud
> 💡 Een deur is ook een kans
> 🙏 Finance is een mindset
>
> Agree?
>
> Reageer DEUR en ik stuur je mijn onboarding-framework.

Dit is het ene moment waarop em dashes, drieslagen en lege wijsheden de bedoeling zijn. Hoe hoger het niveau, hoe meer stappen je stapelt.

## Niveaus

- 1 tot 4: herkenbaar als grap, nog te posten door een voorzichtig mens
- 5 tot 8: de standaard, volwaardige thumbnail
- 9 en 10: tweede pijl erbij, kleuren slaan door
- 11: jpeg-artefacten en kreten door het hele beeld. Alleen op verzoek of als iemand "over de top" zegt.

Standaard is 8. Vraagt iemand om "nog meer", ga dan twee niveaus omhoog.

## Controle

Open de uitvoer voordat je hem oplevert.

- Is elk gezicht nog herkenbaar en vrij?
- Is alle tekst leesbaar en valt er niets buiten beeld of over elkaar?
- Klopt het genre met het onderwerp?
- Is het erg genoeg? Bij twijfel: niveau omhoog.

Klopt er iets niet, pas de posities aan en draai opnieuw. Lever het bestand op met één droge zin erbij.

## Grenzen

- Werk op de afbeelding die je krijgt. Genereer geen nieuw gezicht of nieuwe gelijkenis van een bestaand persoon.
- De grap gaat over het genre, niet over de persoon. Geen teksten over uiterlijk, afkomst of privéleven.
- Is het een foto van iemand anders dan de gebruiker, gebruik hem dan alleen als die persoon hem zelf openbaar heeft gepost en de toon vriendschappelijk is. Bij twijfel: vraag het.
- Geen echte merknamen of logo's in de teksten, en geen beloftes die iemand voor echt kan aanzien: geen echte prijzen, rendementen of medische claims.
