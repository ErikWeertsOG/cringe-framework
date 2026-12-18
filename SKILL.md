---
name: cringe-thumbnail
description: Maakt van een afbeelding een over-the-top clickbait-thumbnail volgens het C.R.I.N.G.E.!-framework (rode cirkel, pijl, schreeuwtekst, glitters, explosie). Gebruik bij "maak dit cringe", "cringe thumbnail", "meer cringe", "maak hier een YouTube-thumbnail van" of "haal dit door het cringe-framework".
---

# Cringe thumbnail

Je maakt van een nette afbeelding een schreeuwende thumbnail. Het is satire op het genre: AI-headers, YouTube-thumbnails en LinkedIn-goeroes. De grap werkt alleen als de uitvoering serieus is, dus doe het zorgvuldig.

## Het framework

Zeven stappen, samen C.R.I.N.G.E.!

| | Stap | Wat er gebeurt |
|---|---|---|
| C | Contrast kapot | Verzadiging en contrast omhoog, door de frituur |
| R | Rode cirkel | Om iets willekeurigs dat geen aandacht verdient |
| I | Indringende pijl | Wijst naar de cirkel |
| N | Nietszeggende schreeuw | WTF?!, BIZAR!, schuin gezet |
| G | Glitters | Sterretjes en een label "100% AI-MADE" |
| E | Explosie | Stervorm met een getal en een X |
| ! | Rand en onderbalk | Driedubbele rand en een belofte linksonder |

## Werkwijze

1. **Bekijk de afbeelding.** Bepaal vier dingen:
   - Wat omcirkel je? Kies een voorwerp dat er niet toe doet: een koffiekop, een plant, een pen. Nooit een gezicht.
   - Waar zitten gezichten? Die blijven vrij van cirkel, explosie en glitters.
   - Waar is lege ruimte voor de explosie? Meestal een bovenhoek.
   - Waar gaat de afbeelding over? Daar haal je de teksten uit.

2. **Schrijf de teksten.** Ze moeten bij het onderwerp passen en toch niets zeggen. Alles in hoofdletters, kort.
   - Schreeuw (max 12 tekens): `WTF?!`, `BIZAR!`, `HUH?!`, `KIJK DAN`
   - Explosie: een getal met een belofte. `10X` + `MEER CRINGE`, `€0` + `INVESTERING`, `24U` + `RESULTAAT`
   - Onderbalk (max 30 tekens): iemand haat het, niemand weet het, of alles verandert. `RECRUITERS HATEN HEM`, `99% WEET DIT NIET`, `MIJN BAAS MAG DIT NIET ZIEN`
   - Tweede pijl: wijs naar een detail en beloof dat het bizar is. `NR. 3 IS BIZAR`

3. **Draai het script.** Posities zijn fracties van breedte en hoogte, linksboven is 0,0.

   ```bash
   python scripts/cringe.py foto.jpg -o foto-cringe.jpg \
     --niveau 9 \
     --focus 0.16,0.65 \
     --vermijd 0.62,0.20 \
     --schreeuw "WTF?!" \
     --badge "10X" --badge-sub "MEER CRINGE" --badge-op 0.86,0.20 \
     --balk "RECRUITERS HATEN HEM" \
     --tweede-pijl 0.66,0.82 --tweede-tekst "NR. 3 IS BIZAR"
   ```

   `--vermijd` mag je herhalen, één keer per gezicht. Alle opties: `python scripts/cringe.py --help`. Het script heeft alleen Pillow nodig (`pip install pillow`).

4. **Kijk naar het resultaat.** Open de uitvoer en controleer:
   - Is elk gezicht nog herkenbaar en vrij?
   - Is alle tekst leesbaar en valt er niets buiten beeld of over elkaar?
   - Is het erg genoeg? Bij twijfel: niveau omhoog.

   Klopt er iets niet, pas dan de posities aan en draai opnieuw. Lever pas op als het klopt.

5. **Lever op.** Geef het bestand en één droge zin erbij. Bied de reactie aan uit het blok hieronder als de gebruiker de afbeelding onder een post wil zetten.

## Niveaus

- 1 tot 4: herkenbaar als grap, nog te posten door een voorzichtig mens
- 5 tot 8: de standaard, volwaardige YouTube-thumbnail
- 9 en 10: tweede pijl erbij, kleuren slaan door
- 11: jpeg-artefacten en kreten door het hele beeld. Alleen op verzoek of als de gebruiker "over de top" zegt.

Standaard is 8. Vraagt iemand om "nog meer", ga dan twee niveaus omhoog.

## Grenzen

- Werk op de afbeelding die je krijgt. Genereer geen nieuw gezicht of nieuwe gelijkenis van een bestaand persoon.
- De grap gaat over het genre, niet over de persoon op de foto. Geen teksten over uiterlijk, afkomst of privéleven.
- Is het een foto van iemand anders dan de gebruiker, gebruik hem dan alleen als die persoon hem zelf openbaar heeft gepost en de toon vriendschappelijk is. Bij twijfel: vraag het.
- Zet geen echte merknamen of logo's in de teksten.

## De reactie

> Sterk begin, maar je laat 90% van de cringe op tafel liggen.
>
> Ik heb 'm even door mijn 7-staps thumbnail framework gehaald. Kostte 30 seconden. Resultaat: 10x meer cringe, 0 extra waarde.
>
> De meeste mensen gebruiken AI nog steeds verkeerd. Jij nu niet meer.
