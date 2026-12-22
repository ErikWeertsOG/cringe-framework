# Het C.R.I.N.G.E.!-framework

**10x meer cringe in 30 seconden. 0 extra waarde.**

Een Claude-skill die van alles een schreeuwende clickbait-versie maakt. Een foto, een slide, een losse titel of een nette LinkedIn-post: jij zegt "maak dit cringe", de cringifier doet de rest.

| Voor | Na |
|---|---|
| ![Een saaie header](voorbeelden/voor.png) | ![Dezelfde header na het framework](voorbeelden/na.jpg) |

Liever eerst spelen? De webversie draait in je browser: **[erikweertsog.github.io/cringe-framework](https://erikweertsog.github.io/cringe-framework/)**

## Wat je erin kunt gooien

| Jij geeft | Je krijgt |
|---|---|
| Een foto, screenshot, slide of grafiek | Dezelfde afbeelding met cirkel, pijl, WTF?! en explosie |
| Alleen een titel | Een getekende voor/na-thumbnail met één domme grap |
| Een nette tekst | De goeroe-versie, met "Agree?" eronder |

### Van titel naar tekening

Je geeft een zin. Claude zoekt het voorwerp erin, neemt dat veel te letterlijk en tekent het twee keer: zielig en in goud.

| "We draaien het kanon om" | "Onze printer is stuk" |
|---|---|
| ![Een grijs en een gouden kanon](voorbeelden/kanon.png) | ![Een kapotte printer en een printer die opstijgt](voorbeelden/printer.png) |

De paperclip is omcirkeld. Daar is geen reden voor.

### Of snel, in vijf genres

| YouTube-miljonair | LinkedIn-goeroe |
|---|---|
| ![Geldregen](voorbeelden/miljonair.jpg) | ![Grafiek omhoog](voorbeelden/goeroe.jpg) |
| **Crypto-neef (niveau 11)** | **Roddelblad** |
| ![Neon](voorbeelden/crypto.jpg) | ![Roze](voorbeelden/roddel.jpg) |

Deze vier maakt het script zelf, zonder tekening. Bijvoorbeeld:

```bash
python scripts/cringe.py --titel "Onze printer is stuk" --stijl crypto --niveau 11
```

## Waarom dit bestaat

Iemand postte zijn eerste AI-gegenereerde header op LinkedIn en vond hem zelf "next level cringe". Ik vond dat het erger kon. In mijn reactie beloofde ik een 7-staps framework en een prompt. Die bestonden niet.

Nu wel.

## De prompt

Beloofd is beloofd. Dit is hem:

```
maak dit cringe
```

Drie woorden. De rest zit in de skill. De meeste mensen gebruiken AI nog steeds verkeerd: ze typen lange prompts. Jij nu niet meer.

## Het framework

| | In beeld | In tekst | Waarom het werkt |
|---|---|---|---|
| **C** | Contrast kapot, door de frituur | Clickbait-opening | Een oranje huid wekt vertrouwen |
| **R** | Rode cirkel om iets onbelangrijks | Regeleinde na elke zin | De kijker denkt dat er iets aan de hand is |
| **I** | Indringende pijl | Ik-verhaal met een taxichauffeur | Voor wie de cirkel heeft gemist |
| **N** | Nietszeggende schreeuw | Nepbescheidenheid | Hoe minder het zegt, hoe beter |
| **G** | Glitters | Genummerde lessen | Het universele teken voor AI |
| **E** | Explosie met 10X erin | Emoji als opsommingsteken | Waarvan precies vraagt niemand |
| **!** | Rand en onderbalk | "Agree?" | Klaar. Posten. |

## Resultaten

- **10x** meer cringe dan je huidige header
- **30 seconden** van nette foto naar spijt
- **0** extra waarde, gegarandeerd
- **97%** van deze cijfers is uit de duim gezogen

## Installeren

Je hebt geen programmeerkennis nodig.

**In Claude (web, desktop of app)**
1. Download deze repo als zip via de groene knop **Code → Download ZIP**.
2. Upload de zip bij Skills in je Claude-instellingen.
3. Geef Claude een afbeelding, een titel of een tekst en zeg: "maak dit cringe".

**In Claude Code**
Zet de map `cringe-framework` in `~/.claude/skills/`.

**Zonder Claude**
```bash
pip install pillow
python scripts/cringe.py foto.jpg --niveau 11
python scripts/cringe.py slide.png --stijl goeroe
python scripts/render.py assets/voor-na.html -o thumb.png   # eerst de teksten in het bestand aanpassen
python scripts/cringe.py --titel "Ik at 30 dagen alleen kantinebroodjes" --stijl miljonair
```
Alle knoppen: `python scripts/cringe.py --help`. Of gebruik de [webversie](https://erikweertsog.github.io/cringe-framework/), daar blijft je foto in je eigen browser.

## Wat de skill beter doet dan het script

Het script strooit. De skill kijkt eerst. Claude kiest het genre dat bij je onderwerp past, zoekt een voorwerp dat geen aandacht verdient en omcirkelt dat, houdt gezichten vrij, verzint de teksten en controleert het resultaat voordat jij het ziet. Tekst cringificeren kan alleen de skill. Vraag je om "nog meer", dan gaat het niveau twee omhoog. Het gaat tot 11.

## Spelregels

Het is een grap over een genre, niet over mensen. Gebruik je eigen beeld, of dat van iemand die erom kan lachen. De skill maakt geen nieuwe gezichten, zet geen teksten over personen op de foto en doet genres na, geen bestaande makers.

## Veelgestelde vragen

**Is dit serieus?**
Nee. Het werkt wel echt.

**Komt er een cursus?**
Nee. Ook geen masterclass, wachtlijst of nieuwsbrief.

**Waarom gaat het tot 11?**
Omdat 10 de ondergrens is.

**Mag ik hier iets aan veranderen?**
Graag. Mis je een stap, een kreet of een nog lelijkere rand: een pull request is welkom.

---

Gemaakt door [Erik Weerts](https://github.com/ErikWeertsOG) · Lead Content Marketeer · MIT-licentie

Meer van hetzelfde, maar dan nuttig: [stop-ai-slop-nl](https://github.com/ErikWeertsOG/stop-ai-slop-nl)
