# Het C.R.I.N.G.E.!-framework

**10x meer cringe in 30 seconden. 0 extra waarde.**

Een Claude-skill die van elke nette afbeelding een schreeuwende thumbnail maakt. Rode cirkel, pijl, WTF?!, glitters, explosie, driedubbele rand. Jij zegt "maak dit cringe", Claude doet de rest.

| Voor | Na |
|---|---|
| ![Een saaie header](voorbeelden/voor.png) | ![Dezelfde header na het framework](voorbeelden/na.jpg) |

Liever eerst spelen? De webversie draait in je browser: **[erikweertsog.github.io/cringe-framework](https://erikweertsog.github.io/cringe-framework/)**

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

| | Stap | Wat je doet | Waarom het werkt |
|---|---|---|---|
| **C** | Contrast kapot | Verzadiging op 190%, door de frituur | Een oranje huid wekt vertrouwen |
| **R** | Rode cirkel | Omcirkel iets, maakt niet uit wat | De kijker denkt dat er iets aan de hand is |
| **I** | Indringende pijl | Wijs naar de cirkel | Voor wie de cirkel heeft gemist |
| **N** | Nietszeggende schreeuw | WTF?! of BIZAR!, schuin | Hoe minder het zegt, hoe beter |
| **G** | Glitters | Sterretjes, overal | Het universele teken voor AI |
| **E** | Explosie | Stervorm met 10X erin | Waarvan precies vraagt niemand |
| **!** | Rand en onderbalk | Drie randen, plus iemand die je haat | Klaar. Posten. |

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
3. Geef Claude een afbeelding en zeg: "maak dit cringe".

**In Claude Code**
Zet de map `cringe-framework` in `~/.claude/skills/`.

**Zonder Claude**
```bash
pip install pillow
python scripts/cringe.py foto.jpg --niveau 11
```
Alle knoppen: `python scripts/cringe.py --help`. Of gebruik de [webversie](https://erikweertsog.github.io/cringe-framework/), daar blijft je foto in je eigen browser.

## Wat de skill beter doet dan het script

Het script strooit. De skill kijkt eerst. Claude zoekt een voorwerp dat geen aandacht verdient en omcirkelt dat, houdt gezichten vrij, verzint teksten die bij het onderwerp passen en controleert het resultaat voordat jij het ziet. Vraag je om "nog meer", dan gaat het niveau twee omhoog. Het gaat tot 11.

## Spelregels

Het is een grap over een genre, niet over mensen. Gebruik je eigen beeld, of dat van iemand die erom kan lachen. De skill maakt geen nieuwe gezichten en zet geen teksten over personen op de foto.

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
