#!/usr/bin/env python3
"""Het C.R.I.N.G.E.!-framework: van nette foto naar schreeuwende thumbnail.

Zeven stappen, elk los uit te zetten:
  C  Contrast kapot        R  Rode cirkel          I  Indringende pijl
  N  Nietszeggende schreeuw G  Glitters            E  Explosie
  !  Rand en onderbalk

Voorbeeld:
  python cringe.py foto.jpg --niveau 9 --focus 0.16,0.65 --schreeuw "WTF?!"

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
    def __init__(self, im, fontpad, niveau, seed):
        self.n = niveau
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
        d.ellipse([cx - straal, cy - straal * 1.08, cx + straal, cy + straal * 1.08], outline=ROOD, width=int((8 + self.n) * self.u))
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
        self.ster(d, cx, cy, r, 14, 0.74, ROOD, -0.2)
        self.im.alpha_composite(lay)
        self.tekst(cx, cy - 22 * u, groot, self.past(groot, 70, r * 1.25), GEEL, hoek=8)
        self.tekst(cx, cy + 40 * u, klein, self.past(klein, 28, r * 1.45), WIT, hoek=8)
        return cx, cy, r

    # !: rand en onderbalk
    def rand(self):
        d = ImageDraw.Draw(self.im)
        for i, kl in enumerate((ROOD, GEEL, ROOD)):
            o = int(i * 7 * self.u)
            d.rectangle([o, o, self.W - 1 - o, self.H - 1 - o], outline=kl, width=int(7 * self.u))

    def strooigoed(self, vermijd):
        """Niveau 11: kreten strooien (emoji-fonts zijn niet overal aanwezig, dus letters)."""
        for s in ("!!!", "€€€", "?!", "100%", "OMG", "!!"):
            for _poging in range(30):
                x, y = self.W * self.rng.uniform(0.1, 0.9), self.H * self.rng.uniform(0.12, 0.8)
                if all(math.hypot(x - vx * self.W, y - vy * self.H) > (vr + 0.05) * self.W for vx, vy, vr in vermijd):
                    break
            self.tekst(x, y, s, 44, self.rng.choice([GEEL, WIT]), rand=ROOD, hoek=self.rng.uniform(-25, 25))


def maak(args):
    try:
        bron = Image.open(args.invoer)
    except Exception as fout:
        sys.exit(f"Kan {args.invoer} niet openen: {fout}")
    c = Cringe(bron, vind_font(args.font), args.niveau, args.seed)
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

    if "R" not in uit:
        c.cirkel(cx, cy, straal)
    if "I" not in uit:
        c.pijl(cx + dx * staart, cy + dy * staart, cx + dx * (straal + 6 * u), cy + dy * (straal + 6 * u), ROOD, (15 + n) * u)
    if "N" not in uit:
        if args.schreeuw_op:
            tx, ty = args.schreeuw_op[0] * W, args.schreeuw_op[1] * H
        else:
            tx, ty = cx + dx * (staart + 20 * u), cy + dy * (staart + 20 * u) - 46 * u
        tx, ty = min(max(tx, 160 * u), W - 160 * u), min(max(ty, 70 * u), H - 70 * u)
        c.tekst(tx, ty, args.schreeuw.upper(), 50 + n * 2, ROOD, rand=WIT, dikte=0.09, hoek=10)

    if "I" not in uit and (args.tweede_pijl or n >= 9):
        px, py = args.tweede_pijl or (c.rng.uniform(0.55, 0.8), c.rng.uniform(0.7, 0.82))
        px, py = px * W, py * H
        c.pijl(px + 112 * u, py + 84 * u, px, py, GEEL, 18 * u)
        tekst = args.tweede_tekst.upper()
        tx2 = min(max(px + 40 * u, W * 0.57), W * 0.7)
        c.tekst(tx2, min(py + 132 * u, H - 62 * u), tekst, c.past(tekst, 34, W - tx2 - 50 * u), GEEL, hoek=4, anker="lm")

    vermijd = [(fx, fy, straal / W)]
    if "E" not in uit:
        bx, by = args.badge_op or ((0.86, 0.2) if fx < 0.5 else (0.14, 0.2))
        ex, ey, er = c.explosie(bx * W, by * H, args.badge.upper(), args.badge_sub.upper())
        vermijd.append((ex / W, ey / H, er / W))
        ai_x, ai_y = ex, ey + er + 22 * u
    else:
        ai_x, ai_y = (W - 180 * u if fx < 0.5 else 180 * u), 34 * u
    for v in args.vermijd or []:
        vermijd.append((v[0], v[1], 0.13))
    if "G" not in uit:
        c.glitters(vermijd)
        if not args.geen_ai_badge:
            c.ai_badge(ai_x, min(ai_y, H - 90 * u))
    if n >= 11:
        c.strooigoed(vermijd)
    if "!" not in uit:
        balk = args.balk.upper()
        c.tekst(34 * u, H - 54 * u, balk, c.past(balk, 42, W * 0.5), WIT, rand=ROOD, dikte=0.16, gloed=GEEL, anker="lm")
        c.rand()

    doel = args.uitvoer or os.path.splitext(args.invoer)[0] + "-cringe.jpg"
    eind = c.im.convert("RGB").resize(c.eind, Image.LANCZOS)
    eind.save(doel, quality=92)
    print(f"Klaar: {doel} ({eind.width}x{eind.height}, niveau {n})")


def main():
    p = argparse.ArgumentParser(description="Het C.R.I.N.G.E.!-framework: maak van elke foto een schreeuwende thumbnail.")
    p.add_argument("invoer", help="de nette foto")
    p.add_argument("-o", "--uitvoer", help="doelbestand (standaard: <invoer>-cringe.jpg)")
    p.add_argument("--niveau", type=int, default=8, choices=range(1, 12), metavar="1-11", help="cringe-niveau, 11 is de bedoeling (standaard 8)")
    p.add_argument("--focus", type=punt, help="midden van de rode cirkel als x,y (0-1)")
    p.add_argument("--straal", type=float, help="straal van de cirkel als fractie van de korte zijde")
    p.add_argument("--pijl-vanaf", type=punt, help="punt waar de rode pijl vandaan komt")
    p.add_argument("--schreeuw", default="WTF?!", help="de schreeuwtekst bij de pijl")
    p.add_argument("--schreeuw-op", type=punt, help="positie van de schreeuwtekst")
    p.add_argument("--badge", default="10X", help="groot getal in de explosie")
    p.add_argument("--badge-sub", default="MEER CRINGE", help="regel onder het getal")
    p.add_argument("--badge-op", type=punt, help="midden van de explosie")
    p.add_argument("--balk", default="RECRUITERS HATEN HEM", help="tekst linksonder")
    p.add_argument("--tweede-pijl", type=punt, help="punt waar een gele tweede pijl naar wijst (automatisch vanaf niveau 9)")
    p.add_argument("--tweede-tekst", default="NR. 3 IS BIZAR", help="tekst bij de tweede pijl")
    p.add_argument("--vermijd", type=punt, action="append", help="plek waar geen glitters mogen komen, bijvoorbeeld een gezicht (herhaalbaar)")
    p.add_argument("--geen-ai-badge", action="store_true", help="laat het 100%% AI-MADE label weg")
    p.add_argument("--zonder", default="", help="stappen overslaan, bijvoorbeeld --zonder GE")
    p.add_argument("--seed", type=int, default=7, help="vaste willekeur, zodat een resultaat herhaalbaar is")
    p.add_argument("--font", help="pad naar een eigen vet lettertype (ttf/otf)")
    maak(p.parse_args())


if __name__ == "__main__":
    main()
