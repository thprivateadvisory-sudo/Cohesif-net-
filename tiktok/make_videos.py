"""Génère 4 vidéos TikTok 1080x1920 pour Cohesif Net (motion design fait main, sans template IA).
Usage : python3 tiktok/make_videos.py   (depuis la racine du dépôt)
"""
import math, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "tiktok")
NAVY = (13, 27, 42); GOLD = (196, 160, 74); GOLD_D = (160, 126, 50)
WHITE = (255, 255, 255); CREAM = (247, 248, 251); GREEN = (74, 222, 128)
F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
_fc = {}
def font(w, s):
    k = (w, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(F % w, s)
    return _fc[k]

def ease(x):  # easeOutCubic
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def ease_back(x):
    x = max(0.0, min(1.0, x)); c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

PHOTO = Image.open(os.path.join(ROOT, "IMG_3383.jpeg")).convert("RGB")
LOGO = Image.open(os.path.join(ROOT, "F014A877-E42C-4AC2-B4FA-85BC8E87629A.png")).convert("RGB")
LOGO = LOGO.crop((90, 380, 1440, 620))  # recadrage serré
def logo_rgba(width):
    l = LOGO.resize((width, int(LOGO.height * width / LOGO.width)), Image.LANCZOS).convert("RGBA")
    px = l.load()
    for y in range(l.height):  # fond blanc -> transparent
        for x in range(l.width):
            r, g, b, a = px[x, y]
            m = min(r, g, b)
            if m > 235: px[x, y] = (r, g, b, 0)
            elif m > 200: px[x, y] = (r, g, b, int(255 * (235 - m) / 35))
    return l
LOGO_BIG = logo_rgba(820)

def photo_bg(t, dur, dark=0.55, blur=0):
    """Ken Burns sur la photo, assombrie."""
    s = 1.08 + 0.10 * (t / dur)
    pw = int(W * s); ph = int(pw * PHOTO.height / PHOTO.width)
    if ph < H * s: ph = int(H * s); pw = int(ph * PHOTO.width / PHOTO.height)
    img = PHOTO.resize((pw, ph), Image.BILINEAR)
    ox = (pw - W) // 2; oy = int((ph - H) * (0.35 + 0.1 * t / dur))
    img = img.crop((ox, oy, ox + W, oy + H))
    if blur: img = img.filter(ImageFilter.GaussianBlur(blur))
    return Image.blend(img, Image.new("RGB", (W, H), NAVY), dark)

def solid(c): return Image.new("RGB", (W, H), c)

def wrap(text, f, maxw, d):
    out = []
    for para in text.split("\n"):
        words, line = para.split(" "), ""
        for w_ in words:
            test = (line + " " + w_).strip()
            if d.textlength(test, font=f) <= maxw: line = test
            else: out.append(line); line = w_
        out.append(line)
    return out

def text_block(img, text, y, size=96, weight="ExtraBold", color=WHITE, t=0.0, delay=0.0,
               anim="up", align="center", hl=None, maxw=860, x=None, lh=1.12):
    """Texte animé mot par mot. hl = mots surlignés en or."""
    d = ImageDraw.Draw(img, "RGBA")
    f = font(weight, size)
    lines = wrap(text, f, maxw, d)
    k = 0
    for i, line in enumerate(lines):
        lw = d.textlength(line, font=f)
        lx = (W - lw) / 2 if align == "center" else (x or 90)
        ly = y + i * size * lh
        cx = lx
        for word in line.split(" "):
            p = ease((t - delay - k * 0.06) / 0.35)
            k += 1
            if p <= 0: cx += d.textlength(word + " ", font=f); continue
            dy = (1 - p) * 40 if anim == "up" else 0
            a = int(255 * p)
            col = GOLD if hl and word.strip(".,!?…:").lower() in hl else color
            d.text((cx, ly + dy), word, font=f, fill=col + (a,))
            cx += d.textlength(word + " ", font=f)
    return y + len(lines) * size * lh

def pill(img, text, cy, t, delay, bg=GOLD, fg=NAVY, size=54):
    d = ImageDraw.Draw(img, "RGBA")
    f = font("Bold", size)
    p = ease_back((t - delay) / 0.45)
    if p <= 0: return
    tw = d.textlength(text, font=f); pw, ph = tw + 90, size + 56
    s = max(0.01, p)
    x0 = W / 2 - pw * s / 2; y0 = cy - ph * s / 2
    d.rounded_rectangle((x0, y0, x0 + pw * s, y0 + ph * s), radius=ph * s / 2, fill=bg + (255,))
    if p > 0.6:
        d.text((W / 2, cy), text, font=f, fill=fg, anchor="mm")

def tick_row(img, label, y, t, delay):
    d = ImageDraw.Draw(img, "RGBA")
    p = ease((t - delay) / 0.3)
    if p <= 0: return
    x = 170 - (1 - p) * 60
    d.rounded_rectangle((x, y, x + 84, y + 84), radius=20, fill=GREEN + (int(255 * p),))
    # coche
    d.line([(x + 20, y + 44), (x + 37, y + 62), (x + 66, y + 24)], fill=NAVY + (int(255 * p),), width=11, joint="curve")
    d.text((x + 120, y + 42), label, font=font("Bold", 62), fill=WHITE + (int(255 * p),), anchor="lm")

def progress(img, t, dur):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, int(W * t / dur), 10), fill=GOLD)

def handle(img, alpha=200):
    d = ImageDraw.Draw(img, "RGBA")
    d.text((90, 120), "COHESIF NET · NANCY", font=font("SemiBold", 34), fill=CREAM + (alpha,))

def cta_scene(t, dur, line1, line2):
    img = solid(CREAM)
    d = ImageDraw.Draw(img, "RGBA")
    p = ease(t / 0.5)
    lg = LOGO_BIG.copy()
    if p < 1: lg.putalpha(lg.getchannel("A").point(lambda v: int(v * p)))
    img.paste(lg, ((W - lg.width) // 2, int(430 - 30 * (1 - p))), lg)
    text_block(img, line1, 760, 84, "ExtraBold", NAVY, t, 0.3, hl=None, maxw=880)
    text_block(img, line2, 1010, 52, "SemiBold", GOLD_D, t, 0.7, maxw=880)
    pill(img, "07 56 85 57 27", 1240, t, 1.0, bg=NAVY, fg=WHITE, size=62)
    text_block(img, "cohesifnet.fr  ·  devis gratuit 24h", 1380, 42, "Medium", NAVY, t, 1.3)
    return img

# ---------------------------------------------------------------- VIDÉO 1 : canapé
def v1(t):
    if t < 3.0:
        img = photo_bg(t, 3, 0.62)
        text_block(img, "Ton canapé a l'air propre ?", 620, 118, "Black", WHITE, t, 0.1, hl={"propre"})
        text_block(img, "(regarde bien)", 1010, 56, "Medium", CREAM, t, 1.4)
    elif t < 7.0:
        tt = t - 3; img = solid(NAVY)
        text_block(img, "En vrai, il garde :", 420, 80, "ExtraBold", GOLD, tt, 0.0)
        for i, w in enumerate(["la sueur", "les miettes", "les poils", "les odeurs", "les acariens"]):
            text_block(img, w, 600 + i * 130, 96, "Black", WHITE, tt, 0.5 + i * 0.5)
    elif t < 11.5:
        tt = t - 7; img = photo_bg(t, 11.5, 0.7, blur=6)
        text_block(img, "Un aspirateur ne suffit pas.", 480, 92, "ExtraBold", WHITE, tt, 0.0)
        text_block(img, "On injecte. On extrait. Tout ressort.", 800, 92, "Black", WHITE, tt, 1.2,
                   hl={"injecte.", "extrait.", "ressort."})
        text_block(img, "Injection-extraction pro, chez toi.", 1180, 50, "Medium", CREAM, tt, 2.6)
    elif t < 14.5:
        tt = t - 11.5; img = solid(GOLD)
        text_block(img, "Canapé dès", 560, 90, "ExtraBold", NAVY, tt, 0.0)
        text_block(img, "69 €", 700, 260, "Black", NAVY, tt, 0.4)
        text_block(img, "Matelas dès 59 € · Nancy & 54", 1040, 54, "SemiBold", NAVY, tt, 1.0)
    else:
        img = cta_scene(t - 14.5, 3.5, "Écris « CANAPÉ » en commentaire", "On te rappelle avec un prix précis.")
    if t < 14.5: handle(img)
    progress(img, t, 18); return img

# ---------------------------------------------------------------- VIDÉO 2 : propriétaires / agences
def v2(t):
    if t < 3.2:
        img = solid(NAVY)
        text_block(img, "Ton locataire part vendredi.", 560, 104, "Black", WHITE, t, 0.1, hl={"vendredi."})
        text_block(img, "Le nouveau arrive lundi.", 900, 104, "Black", WHITE, t, 1.3, hl={"lundi."})
    elif t < 6.2:
        tt = t - 3.2; img = solid(NAVY)
        text_block(img, "Il te reste", 480, 80, "ExtraBold", CREAM, tt, 0.0)
        hours = 72 - int(24 * ease(tt / 2.4))
        d = ImageDraw.Draw(img)
        d.text((W / 2, 860), f"{hours}h", font=font("Black", 330), fill=GOLD, anchor="mm")
        text_block(img, "pour rendre l'appart louable.", 1120, 64, "SemiBold", WHITE, tt, 0.6)
    elif t < 11.6:
        tt = t - 6.2; img = photo_bg(t, 11.6, 0.72)
        text_block(img, "On s'en occupe en 48h :", 330, 72, "ExtraBold", GOLD, tt, 0.0)
        for i, l in enumerate(["Cuisine dégraissée", "Salle de bain", "Sols & plinthes", "Vitres", "Moquette shampouinée"]):
            tick_row(img, l, 560 + i * 150, tt, 0.6 + i * 0.6)
    elif t < 14.8:
        tt = t - 11.6; img = solid(CREAM)
        text_block(img, "Remise en état locative", 520, 76, "ExtraBold", NAVY, tt, 0.0)
        text_block(img, "179 à 589 €", 700, 140, "Black", NAVY, tt, 0.4)
        text_block(img, "Agences : tarif dégressif dès 4 missions/mois", 900, 54, "SemiBold", GOLD_D, tt, 1.0, maxw=820)
    else:
        img = cta_scene(t - 14.8, 3.5, "Propriétaire ou agence à Nancy ?", "Envoie « ÉTAT DES LIEUX » en DM.")
    if t < 14.8 and not (11.6 <= t): handle(img)
    progress(img, t, 18.3); return img

# ---------------------------------------------------------------- VIDÉO 3 : bureaux / commerces
def v3(t):
    if t < 3.4:
        img = solid(CREAM)
        text_block(img, "8h00.", 520, 220, "Black", NAVY, t, 0.0)
        text_block(img, "Ton premier client entre.", 850, 92, "ExtraBold", NAVY, t, 0.7)
        text_block(img, "Il regarde quoi en premier ?", 1100, 64, "SemiBold", GOLD_D, t, 1.8)
    elif t < 7.2:
        tt = t - 3.4; img = solid(NAVY)
        for i, w in enumerate(["Les traces sur la vitrine.", "La poubelle pleine.", "Les toilettes.", "Le sol."]):
            text_block(img, w, 480 + i * 210, 92, "Black", WHITE, tt, 0.2 + i * 0.75, hl={"vitrine.", "pleine.", "toilettes.", "sol."})
    elif t < 11.6:
        tt = t - 7.2; img = photo_bg(t, 11.6, 0.66)
        text_block(img, "Nous, on passe le soir.", 520, 100, "Black", WHITE, tt, 0.0, hl={"soir."})
        text_block(img, "Toi, tu arrives le matin et c'est propre.", 820, 78, "ExtraBold", WHITE, tt, 1.2)
        text_block(img, "Bureaux · cabinets · commerces · restos", 1220, 46, "Medium", CREAM, tt, 2.5)
    elif t < 14.8:
        tt = t - 11.6; img = solid(GOLD)
        text_block(img, "Contrat mensuel", 520, 84, "ExtraBold", NAVY, tt, 0.0)
        text_block(img, "dès 200 €", 660, 170, "Black", NAVY, tt, 0.4)
        text_block(img, "HT / mois", 860, 70, "ExtraBold", NAVY, tt, 0.7)
        text_block(img, "Contrat écrit · RC pro · le soir", 1010, 50, "SemiBold", NAVY, tt, 1.0, maxw=800)
    else:
        img = cta_scene(t - 14.8, 3.5, "Tu as des locaux à Nancy ?", "Visite + devis gratuits sous 24h.")
    if t < 14.8 and not (3.4 > t): handle(img)
    progress(img, t, 18.3); return img

# ---------------------------------------------------------------- VIDÉO 4 : abonnement particuliers
def v4(t):
    if t < 3.2:
        img = solid(NAVY)
        text_block(img, "Combien de samedis tu as perdus à nettoyer cette année ?", 560, 100, "Black", WHITE, t, 0.1, hl={"samedis"})
    elif t < 6.4:
        tt = t - 3.2; img = solid(NAVY)
        n = int(52 * ease(tt / 1.8))
        d = ImageDraw.Draw(img)
        d.text((W / 2, 760), str(n), font=font("Black", 380), fill=GOLD, anchor="mm")
        text_block(img, "samedis par an.", 1010, 84, "ExtraBold", WHITE, tt, 0.4)
        text_block(img, "Canapé, matelas, vitres, tapis…", 1180, 56, "Medium", CREAM, tt, 1.4)
    elif t < 10.8:
        tt = t - 6.4; img = photo_bg(t, 10.8, 0.6)
        text_block(img, "Et si quelqu'un s'en occupait", 560, 100, "Black", WHITE, tt, 0.0)
        text_block(img, "tous les mois ?", 790, 120, "Black", GOLD, tt, 1.0)
    elif t < 14.8:
        tt = t - 10.8; img = solid(CREAM)
        d = ImageDraw.Draw(img, "RGBA")
        plans = [("Essentiel", "99 €", "1 passage/mois"), ("Confort", "189 €", "2 passages/mois"), ("Prestige", "349 €", "chaque semaine")]
        text_block(img, "Abonnement ménage pro", 330, 74, "ExtraBold", NAVY, tt, 0.0)
        for i, (n_, p_, s_) in enumerate(plans):
            p = ease((tt - 0.4 - i * 0.5) / 0.4)
            if p <= 0: continue
            y = 520 + i * 300 + (1 - p) * 50
            pop = i == 1
            d.rounded_rectangle((110, y, W - 110, y + 250), radius=36,
                                fill=(NAVY if pop else WHITE) + (int(255 * p),),
                                outline=GOLD + (int(255 * p),), width=5)
            c = WHITE if pop else NAVY
            d.text((170, y + 85), n_, font=font("ExtraBold", 64), fill=c + (int(255 * p),), anchor="lm")
            d.text((170, y + 170), s_, font=font("Medium", 42), fill=(GOLD if pop else GOLD_D) + (int(255 * p),), anchor="lm")
            d.text((W - 170, y + 125), p_, font=font("Black", 92), fill=(GOLD if pop else NAVY) + (int(255 * p),), anchor="rm")
        text_block(img, "TTC / mois · Nancy & Meurthe-et-Moselle", 1450, 42, "Medium", NAVY, tt, 2.0)
    else:
        img = cta_scene(t - 14.8, 3.5, "Récupère tes samedis.", "Commente « SAMEDI » : on te rappelle.")
    if 6.4 <= t < 10.8: handle(img)
    progress(img, t, 18.3); return img

VIDEOS = [("tiktok_1_canape.mp4", v1, 18.0), ("tiktok_2_proprietaires.mp4", v2, 18.3),
          ("tiktok_3_bureaux.mp4", v3, 18.3), ("tiktok_4_abonnement.mp4", v4, 18.3)]

def render(name, fn, dur):
    path = os.path.join(OUT, name)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=44100:cl=stereo",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-shortest", "-movflags", "+faststart", path], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        p.stdin.write(fn(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print("ok", path)

if __name__ == "__main__":
    import sys
    sel = sys.argv[1:] or [v[0] for v in VIDEOS]
    for name, fn, dur in VIDEOS:
        if name in sel: render(name, fn, dur)
