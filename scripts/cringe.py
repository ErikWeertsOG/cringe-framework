#!/usr/bin/env python3
"""De cringifier: het C.R.I.N.G.E.!-framework als script.

Maakt van een foto, screenshot of slide een schreeuwende thumbnail. Heb je geen
beeld, geef dan alleen --titel mee en je krijgt er een uit het niets.

Zeven stappen, elk los uit te zetten:
  C  Contrast kapot        R  Rode cirkel          I  Indringende pijl
  N  Nietszeggende schreeuw G  Glitters            E  Explosie
  !  Rand en onderbalk

Voorbeelden:
  python cringe.py foto.jpg --niveau 9 --focus 0.16,0.65 --schreeuw "WTF?!"
  python cringe.py slide.png --stijl goeroe
  python cringe.py --titel "Ik at 30 dagen alleen kantinebroodjes" --stijl miljonair -o thumb.jpg

Stijlen: youtube, miljonair, goeroe, crypto, roddel (zie --help).

Alle posities zijn fracties van breedte en hoogte (0-1), linksboven is 0,0.
Alleen Pillow is nodig: pip install pillow
"""
import argparse
import math
import os
import random
import sys

try:
    from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
except ImportError:
    sys.exit("Pillow ontbreekt. Installeer met: pip install pillow")

ROOD, GEEL, ZWART, WIT, PAARS = (255, 0, 0, 255), (255, 230, 0, 255), (0, 0, 0, 255), (255, 255, 255, 255), (140, 60, 255, 255)
GROEN = (30, 170, 80, 255)
# a = hoofdkleur, b = steunkleur, extra = versiering die bij het genre hoort
STIJLEN = {
    "youtube":   dict(a=ROOD, b=GEEL, extra="", schreeuw="WTF?!", badge=("10X", "MEER CRINGE"),
                      balk="RECRUITERS HATEN HEM", tweede="NR. 3 IS BIZAR", stempel="NIET CLICKBAIT"),
    "miljonair": dict(a=(255, 40, 40, 255), b=GEEL, extra="geld,stralen", schreeuw="€10.000?!", badge=("€1", "VS €100.000"),
                      balk="LAATSTE DIE STOPT WINT", tweede="DIT GING MIS", stempel="24 UUR"),
    "goeroe":    dict(a=(10, 102, 194, 255), b=(255, 214, 0, 255), extra="grafiek,stempel", schreeuw="AGREE?", badge=("7", "LESSEN"),
                      balk="IK NAM ONTSLAG. DIT LEERDE IK.", tweede="LES 4 DEED PIJN", stempel="GRATIS PDF"),
    "crypto":    dict(a=(150, 50, 255, 255), b=(0, 255, 140, 255), extra="grafiek,stralen", schreeuw="TO THE MOON", badge=("100X", "GEGARANDEERD*"),
                      balk="*GEEN FINANCIEEL ADVIES", tweede="KOOP NU", stempel="LAATSTE KANS"),
    "roddel":    dict(a=(255, 0, 140, 255), b=GEEL, extra="stempel", schreeuw="SHOCK!", badge=("EXCLUSIEF", "ALLEEN HIER"),
                      balk="COLLEGA'S DOEN BOEKJE OPEN", tweede="ZIJ WIST VAN NIETS", stempel="ONTHULD"),
}
FONTS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "font.ttf"),
    "/System/Library/Fonts/Supplemental/Impact.ttf",
    "/Library/Fonts/Impact.ttf",
    "C:/Windows/Fonts/impact.ttf",
    "/usr/share/fonts/truetype/google-fonts/Anton-Regular.ttf",
    "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Black.ttf",
    "C:/Windows/Fonts/ariblk.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]


def vind_font(pad=None):
    for kandidaat in ([pad] if pad else []) + FONTS:
        if kandidaat and os.path.isfile(kandidaat):
            return kandidaat
    sys.exit("Geen vet lettertype gevonden. Geef er een mee met --font pad/naar/font.ttf")


def punt(waarde):
    try:
        x, y = (float(v) for v in waarde.split(","))
    except ValueError:
        raise argparse.ArgumentTypeError("gebruik x,y als fracties, bijvoorbeeld 0.2,0.6")
    if not (0 <= x <= 1 and 0 <= y <= 1):
        raise argparse.ArgumentTypeError("x en y moeten tussen 0 en 1 liggen")
    return x, y


class Cringe:
    def __init__(self, im, fontpad, niveau, seed, a=ROOD, b=GEEL):
        self.n = niveau
        self.a, self.b = a, b
        self.k, self.k_rand = a, WIT  # accent voor cirkel, pijl en schreeuw
        self.rng = random.Random(seed)
        self.fontpad = fontpad
        # werk op 2400 breed en schaal aan het eind terug: gladde randen zonder extra pakketten
        self.eind = (min(im.width, 1600), round(min(im.width, 1600) * im.height / im.width))
        self.W, self.H = 2400, round(2400 * im.height / im.width)
        self.u = self.W / 1200
        self.im = im.convert("RGB").resize((self.W, self.H), Image.LANCZOS)

    def font(self, px):
        return ImageFont.truetype(self.fontpad, max(8, int(px * self.u)))

    def laag(self):
        return Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))

    def gloed(self, laag, straal, kleur):
        klein = laag.split()[3].resize((self.W // 4, self.H // 4))
        alfa = klein.filter(ImageFilter.GaussianBlur(straal * self.u / 4)).resize((self.W, self.H))
        g = Image.new("RGBA", laag.size, kleur)
        g.putalpha(alfa.point(lambda v: min(255, v * 2)))
        return g

    # C: contrast kapot
    def frituur(self):
        n = self.n
        im = ImageEnhance.Color(self.im).enhance(1 + n * 0.12)
        im = ImageEnhance.Contrast(im).enhance(1 + n * 0.035)
        im = ImageEnhance.Sharpness(im).enhance(1 + n * 0.2)
        if n >= 9:
            r, g, b = im.split()
            im = Image.merge("RGB", (r.point(lambda v: min(255, int(v * 1.08))), g, b.point(lambda v: int(v * 0.93))))
        if n >= 10:  # jpeg-artefacten: echt gefrituurd is nooit scherp
            import io
            klein = im.resize((self.W // 3, self.H // 3))
            buf = io.BytesIO()
            klein.save(buf, "JPEG", quality=8 if n >= 11 else 16)
            im = Image.open(buf).convert("RGB").resize((self.W, self.H), Image.BICUBIC)
        self.im = im

    def tekst(self, x, y, s, px, vul, rand=ZWART, dikte=0.12, hoek=0, gloed=None, anker="mm"):
        """x,y in werkpixels; anker mm = midden, lm = links-midden."""
        f = self.font(px)
        sw = int(px * self.u * dikte)
        tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
        b = tmp.textbbox((0, 0), s, font=f, stroke_width=sw)
        pad = int(30 * self.u)
        lay = Image.new("RGBA", (b[2] - b[0] + 2 * pad, b[3] - b[1] + 2 * pad), (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((pad - b[0], pad - b[1]), s, font=f, fill=vul, stroke_width=sw, stroke_fill=rand)
        if gloed:
            a = lay.split()[3].filter(ImageFilter.GaussianBlur(8 * self.u))
            g = Image.new("RGBA", lay.size, gloed)
            g.putalpha(a.point(lambda v: min(255, v * 2)))
            lay = Image.alpha_composite(g, lay)
        if hoek:
            lay = lay.rotate(hoek, expand=True, resample=Image.BICUBIC)
        px0 = int(x - lay.width / 2) if anker == "mm" else int(x - pad)
        self.im.alpha_composite(lay, (max(-pad, px0), int(y - lay.height / 2)))
        return lay.width - 2 * pad

    def past(self, s, px, max_breedte):
        """Verklein px tot de tekst binnen max_breedte (werkpixels) past."""
        tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
        while px > 12:
            b = tmp.textbbox((0, 0), s, font=self.font(px), stroke_width=int(px * self.u * 0.12))
            if b[2] - b[0] <= max_breedte:
                break
            px -= 2
        return px

    # R: rode cirkel
    def cirkel(self, cx, cy, straal):
        lay = self.laag()
        d = ImageDraw.Draw(lay)
        d.ellipse([cx - straal, cy - straal * 1.08, cx + straal, cy + straal * 1.08], outline=self.k, width=int((8 + self.n) * self.u))
        self.im.alpha_composite(self.gloed(lay, 6, WIT))
        self.im.alpha_composite(lay)

    # I: indringende pijl
    def pijl(self, x0, y0, x1, y1, kleur, dik):
        lay = self.laag()
        d = ImageDraw.Draw(lay)
        a = math.atan2(y1 - y0, x1 - x0)
        kop, br = dik * 2.9, dik * 2.1
        bx, by = x1 - kop * math.cos(a), y1 - kop * math.sin(a)
        for kl, e in ((ZWART, dik * 0.38), (kleur, 0)):
            d.line([(x0, y0), (bx, by)], fill=kl, width=int(dik + 2 * e))
            d.ellipse([x0 - dik / 2 - e, y0 - dik / 2 - e, x0 + dik / 2 + e, y0 + dik / 2 + e], fill=kl)
            d.polygon([
                (x1 + e * 1.8 * math.cos(a), y1 + e * 1.8 * math.sin(a)),
                (bx - e * math.cos(a) + (br + e) * math.sin(a), by - e * math.sin(a) - (br + e) * math.cos(a)),
                (bx - e * math.cos(a) - (br + e) * math.sin(a), by - e * math.sin(a) + (br + e) * math.cos(a)),
            ], fill=kl)
        self.im.alpha_composite(lay)

    def ster(self, d, cx, cy, r, punten, binnen, kleur, draai=0.0):
        pts = []
        for i in range(punten * 2):
            rr = r * binnen if i % 2 else r
            a = math.pi * i / punten + draai
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d.polygon(pts, fill=kleur)

    # G: glitters
    def glitters(self, vermijd):
        lay = self.laag()
        d = ImageDraw.Draw(lay)
        for _ in range(3 + round(self.n * 1.6)):
            for _poging in range(20):
                x, y = self.W * self.rng.uniform(0.04, 0.96), self.H * self.rng.uniform(0.06, 0.92)
                if all(math.hypot(x - vx * self.W, y - vy * self.H) > vr * self.W for vx, vy, vr in vermijd):
                    break
            self.ster(d, x, y, self.rng.uniform(12, 32) * self.u, 4, 0.2, WIT)
        self.im.alpha_composite(self.gloed(lay, 10, (120, 200, 255, 255)))
        self.im.alpha_composite(lay)

    def ai_badge(self, x, y):
        u = self.u
        w, h = 300 * u, 52 * u
        x = min(max(x - w / 2, 26 * u), self.W - w - 26 * u)
        lay = self.laag()
        d = ImageDraw.Draw(lay)
        d.rounded_rectangle([x, y, x + w, y + h], radius=h / 2, fill=PAARS, outline=WIT, width=int(4 * u))
        self.ster(d, x + 30 * u, y + h / 2, 15 * u, 4, 0.22, GEEL)
        self.im.alpha_composite(lay)
        self.tekst(x + 54 * u, y + h / 2 - 1 * u, "100% AI-MADE", 26, WIT, dikte=0, anker="lm")

    # E: explosie
    def explosie(self, cx, cy, groot, klein):
        u = self.u
        r = (112 + self.n * 3) * u
        cx = min(max(cx, r + 34 * u), self.W - r - 34 * u)
        cy = min(max(cy, r + 34 * u), self.H - r - 34 * u)
        lay = self.laag()
        d = ImageDraw.Draw(lay)
        self.ster(d, cx, cy, r + 9 * u, 14, 0.74, ZWART, -0.2)
        self.ster(d, cx, cy, r, 14, 0.74, self.a, -0.2)
        self.im.alpha_composite(lay)
        self.tekst(cx, cy - 22 * u, groot, self.past(groot, 70, r * 1.25), self.b, hoek=8)
        self.tekst(cx, cy + 40 * u, klein, self.past(klein, 28, r * 1.45), WIT, hoek=8)
        return cx, cy, r

    # !: rand en onderbalk
    def rand(self):
        d = ImageDraw.Draw(self.im)
        for i, kl in enumerate((self.a, self.b, self.a)):
            o = int(i * 7 * self.u)
            d.rectangle([o, o, self.W - 1 - o, self.H - 1 - o], outline=kl, width=int(7 * self.u))

    def vrije_plek(self, vermijd, x0=0.06, x1=0.94, y0=0.08, y1=0.9, marge=0.0):
        for _poging in range(40):
            x, y = self.W * self.rng.uniform(x0, x1), self.H * self.rng.uniform(y0, y1)
            if all(math.hypot(x - vx * self.W, y - vy * self.H) > (vr + marge) * self.W for vx, vy, vr in vermijd):
                break
        return x, y

    def stralen(self, cx, cy, alfa):
        """Zonnestralen vanuit een punt: het beeld moet ergens vandaan knallen."""
        lay = self.laag()
        d = ImageDraw.Draw(lay)
        ver = math.hypot(self.W, self.H)
        for i in range(0, 28, 2):
            a0, a1 = math.pi * i / 14 + 0.1, math.pi * (i + 1) / 14 + 0.1
            d.polygon([(cx, cy), (cx + ver * math.cos(a0), cy + ver * math.sin(a0)), (cx + ver * math.cos(a1), cy + ver * math.sin(a1))],
                      fill=self.b[:3] + (alfa,))
        self.im.alpha_composite(lay)

    def geldregen(self, vermijd):
        u = self.u
        f = self.font(34)
        for _ in range(6 + self.n):
            w, h = int(118 * u), int(60 * u)
            briefje = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            d = ImageDraw.Draw(briefje)
            d.rounded_rectangle([0, 0, w - 1, h - 1], radius=6 * u, fill=GROEN, outline=ZWART, width=int(4 * u))
            d.rounded_rectangle([9 * u, 9 * u, w - 9 * u, h - 9 * u], radius=4 * u, outline=(200, 255, 210, 255), width=int(2 * u))
            d.text((w / 2, h / 2), "€", font=f, fill=WIT, anchor="mm", stroke_width=int(2 * u), stroke_fill=(10, 90, 40, 255))
            briefje = briefje.rotate(self.rng.uniform(-50, 50), expand=True, resample=Image.BICUBIC)
            x, y = self.vrije_plek(vermijd, y1=0.84, marge=0.03)
            self.im.alpha_composite(briefje, (int(x - briefje.width / 2), int(y - briefje.height / 2)))

    def grafiek(self, x0, y0, x1, y1):
        """Een lijn die omhoog gaat. Wat hij meet, staat er niet bij."""
        u = self.u
        pts, stappen = [], 5
        for i in range(stappen + 1):
            t = i / stappen
            zaag = (-0.09 if i % 2 else 0.05) * (y0 - y1) if 0 < i < stappen else 0
            pts.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t ** 1.6 - zaag))
        lay = self.laag()
        d = ImageDraw.Draw(lay)
        for kl, dik in ((ZWART, 30 * u), (self.b, 16 * u)):
            d.line(pts[:-1], fill=kl, width=int(dik), joint="curve")
            for px, py in pts[:-1]:
                d.ellipse([px - dik / 2, py - dik / 2, px + dik / 2, py + dik / 2], fill=kl)
        self.im.alpha_composite(lay)
        self.pijl(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], self.b, 16 * u)

    def stempel(self, cx, cy, s):
        u = self.u
        f = self.font(self.past(s, 40, self.W * 0.26))
        tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
        b = tmp.textbbox((0, 0), s, font=f)
        w, h = b[2] - b[0] + int(44 * u), b[3] - b[1] + int(34 * u)
        lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=8 * u, fill=WIT, outline=self.a, width=int(7 * u))
        d.text((w / 2, h / 2), s, font=f, fill=self.a, anchor="mm")
        lay = lay.rotate(-12, expand=True, resample=Image.BICUBIC)
        cx = min(max(cx, lay.width / 2 + 30 * u), self.W - lay.width / 2 - 30 * u)
        self.im.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

    def kop(self, x, y, titel, breed, max_px=120):
        """Een schreeuwende kop over de foto. Laatste regel in de steunkleur."""
        woorden, d = titel.upper().split(), ImageDraw.Draw(self.im)
        for px in range(max_px, 28, -4):
            f = self.font(px)
            regels, huidig = [], ""
            for w in woorden:
                proef = (huidig + " " + w).strip()
                if d.textlength(proef, font=f) <= breed or not huidig:
                    huidig = proef
                else:
                    regels.append(huidig)
                    huidig = w
            regels.append(huidig)
            if len(regels) <= 4 and all(d.textlength(r, font=f) <= breed for r in regels):
                break
        hoogte = px * self.u * 1.1
        for i, r in enumerate(regels):
            laatste = i == len(regels) - 1 and len(regels) > 1
            self.tekst(x, y + hoogte * (i + 0.5), r, px, self.b if laatste else WIT, dikte=0.13, anker="lm")

    def strooigoed(self, vermijd):
        """Niveau 11: kreten strooien (emoji-fonts zijn niet overal aanwezig, dus letters)."""
        for s in ("!!!", "€€€", "?!", "100%", "OMG", "!!"):
            for _poging in range(30):
                x, y = self.W * self.rng.uniform(0.1, 0.9), self.H * self.rng.uniform(0.12, 0.8)
                if all(math.hypot(x - vx * self.W, y - vy * self.H) > (vr + 0.05) * self.W for vx, vy, vr in vermijd):
                    break
            self.tekst(x, y, s, 44, self.rng.choice([self.b, WIT]), rand=self.a, hoek=self.rng.uniform(-25, 25))


def titelbeeld(titel, fontpad, a, b):
    """Geen foto? Dan bouwen we er een: kleurvlak, stralen, een schreeuwende kop en een mysteriedoos."""
    W, H = 1280, 720
    donker = tuple(int(v * 0.28) for v in a[:3])
    im = Image.new("RGB", (W, H), donker)
    gloed = Image.new("L", (W // 8, H // 8), 0)
    ImageDraw.Draw(gloed).ellipse([W // 8 * 0.45, H // 8 * 0.3, W // 8 * 1.05, H // 8 * 1.25], fill=255)
    gloed = gloed.filter(ImageFilter.GaussianBlur(14)).resize((W, H))
    im.paste(Image.new("RGB", (W, H), a[:3]), mask=gloed)
    im = im.convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ver = math.hypot(W, H)
    for i in range(0, 32, 2):
        a0, a1 = math.pi * i / 16, math.pi * (i + 1) / 16
        d.polygon([(W * 0.74, H * 0.66), (W * 0.74 + ver * math.cos(a0), H * 0.66 + ver * math.sin(a0)),
                   (W * 0.74 + ver * math.cos(a1), H * 0.66 + ver * math.sin(a1))], fill=b[:3] + (46,))
    im.alpha_composite(lay)
    d = ImageDraw.Draw(im)
    # de kop: zo groot mogelijk in maximaal vier regels, laatste regel in de steunkleur
    woorden, breed, hoog = titel.upper().split(), W * 0.6, H * 0.62
    for px in range(150, 30, -6):
        f = ImageFont.truetype(fontpad, px)
        regels, huidig = [], ""
        for w in woorden:
            proef = (huidig + " " + w).strip()
            if d.textlength(proef, font=f) <= breed or not huidig:
                huidig = proef
            else:
                regels.append(huidig)
                huidig = w
        regels.append(huidig)
        if len(regels) <= 4 and len(regels) * px * 1.08 <= hoog and all(d.textlength(r, font=f) <= breed for r in regels):
            break
    y = H * 0.09
    for i, r in enumerate(regels):
        laatste = i == len(regels) - 1 and len(regels) > 1
        d.text((W * 0.05, y), r, font=f, fill=b if laatste else WIT, stroke_width=int(px * 0.12), stroke_fill=ZWART)
        y += px * 1.08
    # de mysteriedoos: er moet iets zijn om te omcirkelen
    x0, y0, k = W * 0.66, H * 0.52, H * 0.27
    d.rounded_rectangle([x0, y0, x0 + k, y0 + k], radius=18, fill=(25, 25, 25, 255), outline=WIT, width=6)
    d.text((x0 + k / 2, y0 + k / 2), "?", font=ImageFont.truetype(fontpad, int(k * 0.8)), fill=b, anchor="mm", stroke_width=6, stroke_fill=ZWART)
    return im.convert("RGB")


def maak(args):
    stijl = STIJLEN[args.stijl]
    fontpad = vind_font(args.font)
    for veld in ("schreeuw", "balk"):
        if getattr(args, veld) is None:
            setattr(args, veld, stijl[veld])
    args.badge = args.badge or stijl["badge"][0]
    args.badge_sub = args.badge_sub if args.badge_sub is not None else stijl["badge"][1]
    args.tweede_tekst = args.tweede_tekst or stijl["tweede"]
    args.stempel = args.stempel or stijl["stempel"]
    extra = set(filter(None, (args.extra if args.extra is not None else stijl["extra"]).lower().split(",")))
    onbekend = extra - {"geld", "stralen", "grafiek", "stempel"}
    if onbekend:
        sys.exit(f"Onbekende versiering: {', '.join(sorted(onbekend))}. Kies uit geld, stralen, grafiek, stempel.")

    if args.invoer:
        try:
            bron = Image.open(args.invoer)
        except Exception as fout:
            sys.exit(f"Kan {args.invoer} niet openen: {fout}")
    elif args.titel:
        bron = titelbeeld(args.titel, fontpad, stijl["a"], stijl["b"])
        args.focus = args.focus or (0.735, 0.71)
        args.straal = args.straal or 0.2
        args.badge_op = args.badge_op or (0.87, 0.2)
        args.pijl_vanaf = args.pijl_vanaf or (0.46, 0.8)
        args.schreeuw_op = args.schreeuw_op or (0.5, 0.7)
        args.vermijd = (args.vermijd or []) + [(0.14, 0.2), (0.36, 0.2), (0.56, 0.2), (0.14, 0.44), (0.36, 0.44), (0.56, 0.44)]
        args.stempel_op = args.stempel_op or (0.9, 0.91)
        extra.discard("stralen")  # zitten al in het titelbeeld
        if not args.uitvoer:
            args.uitvoer = "cringe-thumbnail.jpg"
    else:
        sys.exit("Geef een afbeelding mee, of alleen --titel \"...\" voor een thumbnail uit het niets.")
    c = Cringe(bron, fontpad, args.niveau, args.seed, stijl["a"], stijl["b"])
    if not args.invoer:  # op een vlak in de hoofdkleur valt de hoofdkleur weg
        c.k, c.k_rand = c.b, ZWART
    W, H, u, n = c.W, c.H, c.u, c.n
    uit = set(args.zonder.upper())

    if "C" not in uit:
        c.frituur()
    c.im = c.im.convert("RGBA")

    fx, fy = args.focus or (c.rng.uniform(0.14, 0.34), c.rng.uniform(0.55, 0.75))
    cx, cy = fx * W, fy * H
    straal = min(W, H) * (args.straal or 0.16 + n * 0.008)

    # de pijl komt standaard vanuit het midden van het beeld, tenzij --pijl-vanaf is gezet
    if args.pijl_vanaf:
        dx, dy = args.pijl_vanaf[0] * W - cx, args.pijl_vanaf[1] * H - cy
    else:
        dx, dy = W / 2 - cx, H * 0.42 - cy
    if math.hypot(dx, dy) < straal:
        dx, dy = 1, -0.6
    m = math.hypot(dx, dy)
    dx, dy = dx / m, dy / m
    staart = straal + (150 + n * 8) * u

    if "stralen" in extra:
        c.stralen(cx, cy, 34 + n * 3)
    vermijd = [(fx, fy, straal / W)] + [(v[0], v[1], 0.13) for v in args.vermijd or []]
    if "grafiek" in extra:
        if args.invoer:
            gx = 0.52 if fx < 0.5 else 0.12
            c.grafiek(gx * W, H * 0.86, (gx + 0.36) * W, H * 0.5)
        else:
            c.grafiek(0.07 * W, H * 0.84, 0.4 * W, H * 0.64)
    if "geld" in extra:  # eerst het geld, dan de rest: tekst moet er bovenop blijven
        c.geldregen(vermijd)
    if "R" not in uit:
        c.cirkel(cx, cy, straal)
    if "I" not in uit:
        c.pijl(cx + dx * staart, cy + dy * staart, cx + dx * (straal + 6 * u), cy + dy * (straal + 6 * u), c.k, (15 + n) * u)
    if args.kop and args.invoer:
        kx, ky = args.kop_op or (0.05, 0.05)
        c.kop(kx * W, ky * H, args.kop, args.kop_breedte * W, args.kop_grootte)
    if "N" not in uit:
        if args.schreeuw_op:
            tx, ty = args.schreeuw_op[0] * W, args.schreeuw_op[1] * H
        else:
            tx, ty = cx + dx * (staart + 20 * u), cy + dy * (staart + 20 * u) - 46 * u
        tx, ty = min(max(tx, 160 * u), W - 160 * u), min(max(ty, 70 * u), H - 70 * u)
        c.tekst(tx, ty, args.schreeuw.upper(), c.past(args.schreeuw.upper(), 50 + n * 2, W * 0.36), c.k, rand=c.k_rand, dikte=0.09, hoek=10)

    if "I" not in uit and (args.tweede_pijl or n >= 9):
        px, py = args.tweede_pijl or (c.rng.uniform(0.55, 0.8), c.rng.uniform(0.7, 0.82))
        px, py = px * W, py * H
        c.pijl(px + 112 * u, py + 84 * u, px, py, c.b, 18 * u)
        tekst = args.tweede_tekst.upper()
        tx2 = min(max(px + 40 * u, W * 0.57), W * 0.7)
        c.tekst(tx2, min(py + 132 * u, H - 62 * u), tekst, c.past(tekst, 34, W - tx2 - 50 * u), c.b, hoek=4, anker="lm")

    if "E" not in uit:
        bx, by = args.badge_op or ((0.86, 0.2) if fx < 0.5 else (0.14, 0.2))
        ex, ey, er = c.explosie(bx * W, by * H, args.badge.upper(), args.badge_sub.upper())
        vermijd.append((ex / W, ey / H, er / W))
        ai_x, ai_y = ex, ey + er + 22 * u
    else:
        ai_x, ai_y = (W - 180 * u if fx < 0.5 else 180 * u), 34 * u
    if "stempel" in extra:
        sx, sy = args.stempel_op or ((0.3, 0.14) if fx < 0.5 else (0.7, 0.14))
        c.stempel(sx * W, sy * H, args.stempel.upper())
    if "G" not in uit:
        c.glitters(vermijd)
        if not args.geen_ai_badge:
            if args.ai_badge_op:
                ai_x, ai_y = args.ai_badge_op[0] * W, args.ai_badge_op[1] * H
            c.ai_badge(ai_x, min(ai_y, H - 90 * u))
    if n >= 11:
        c.strooigoed(vermijd)
    if "!" not in uit:
        balk = args.balk.upper()
        c.tekst(34 * u, H - 54 * u, balk, c.past(balk, 42, W * 0.5), WIT, rand=c.a, dikte=0.16, gloed=c.b, anker="lm")
        c.rand()

    doel = args.uitvoer or os.path.splitext(args.invoer)[0] + "-cringe.jpg"
    eind = c.im.convert("RGB").resize(c.eind, Image.LANCZOS)
    eind.save(doel, quality=92)
    print(f"Klaar: {doel} ({eind.width}x{eind.height}, niveau {n})")


def main():
    p = argparse.ArgumentParser(description="De cringifier: maak van een foto, screenshot, slide of losse titel een schreeuwende thumbnail.")
    p.add_argument("invoer", nargs="?", help="de nette afbeelding (weglaten kan, gebruik dan --titel)")
    p.add_argument("--titel", help="maak een thumbnail uit het niets met deze kop")
    p.add_argument("--kop", help="grote kop over een bestaande afbeelding, bijvoorbeeld \"Dit leerde ik in 2027\"")
    p.add_argument("--kop-op", type=punt, help="linkerbovenhoek van de kop (standaard 0.05,0.05)")
    p.add_argument("--kop-breedte", type=float, default=0.55, help="maximale breedte van de kop als fractie van de afbeelding")
    p.add_argument("--kop-grootte", type=int, default=120, help="maximale lettergrootte van de kop (standaard 120, kleiner bij weinig lege ruimte)")
    p.add_argument("--ai-badge-op", type=punt, help="positie van het 100%% AI-MADE label (midden-boven)")
    p.add_argument("--stijl", default="youtube", choices=sorted(STIJLEN), help="genre: youtube (rood/geel), miljonair (geldregen), goeroe (LinkedIn-blauw), crypto (neon), roddel (roze)")
    p.add_argument("--extra", help="versiering, kommagescheiden: geld, stralen, grafiek, stempel. Leeg (\"\") zet alles uit. Standaard wat bij de stijl hoort")
    p.add_argument("--stempel", help="tekst op de stempel")
    p.add_argument("--stempel-op", type=punt, help="midden van de stempel")
    p.add_argument("-o", "--uitvoer", help="doelbestand (standaard: <invoer>-cringe.jpg)")
    p.add_argument("--niveau", type=int, default=8, choices=range(1, 12), metavar="1-11", help="cringe-niveau, 11 is de bedoeling (standaard 8)")
    p.add_argument("--focus", type=punt, help="midden van de rode cirkel als x,y (0-1)")
    p.add_argument("--straal", type=float, help="straal van de cirkel als fractie van de korte zijde")
    p.add_argument("--pijl-vanaf", type=punt, help="punt waar de rode pijl vandaan komt")
    p.add_argument("--schreeuw", help="de schreeuwtekst bij de pijl (standaard uit de stijl)")
    p.add_argument("--schreeuw-op", type=punt, help="positie van de schreeuwtekst")
    p.add_argument("--badge", help="groot getal in de explosie")
    p.add_argument("--badge-sub", help="regel onder het getal")
    p.add_argument("--badge-op", type=punt, help="midden van de explosie")
    p.add_argument("--balk", help="tekst linksonder")
    p.add_argument("--tweede-pijl", type=punt, help="punt waar een gele tweede pijl naar wijst (automatisch vanaf niveau 9)")
    p.add_argument("--tweede-tekst", help="tekst bij de tweede pijl")
    p.add_argument("--vermijd", type=punt, action="append", help="plek waar geen glitters mogen komen, bijvoorbeeld een gezicht (herhaalbaar)")
    p.add_argument("--geen-ai-badge", action="store_true", help="laat het 100%% AI-MADE label weg")
    p.add_argument("--zonder", default="", help="stappen overslaan, bijvoorbeeld --zonder GE")
    p.add_argument("--seed", type=int, default=7, help="vaste willekeur, zodat een resultaat herhaalbaar is")
    p.add_argument("--font", help="pad naar een eigen vet lettertype (ttf/otf)")
    maak(p.parse_args())


if __name__ == "__main__":
    main()
