#!/usr/bin/env python3
"""Estilo "foto limpa" (referência: lojas de streetwear como a Pub Store).

Sem moldura nem faixa: só a foto no formato do Instagram, com cor e nitidez
ajustadas. Opcional: capa de carrossel/Reels com texto grande e grosso.

  python3 foto_limpa.py foto --saida pasta --nome slug [--foco 0.4] [--foco-x 0.5]
  python3 foto_limpa.py --capa "LINHA 1|LINHA 2" f1 f2 f3 --saida pasta --nome capa
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

FONTS = Path(__file__).resolve().parent.parent / "assets" / "fonts"


LOOK = "neutro"


def vinheta(img, forca=0.55):
    w, h = img.size
    m = Image.radial_gradient("L").resize((w, h), Image.LANCZOS)
    m = m.point(lambda v: int(255 * forca * max(0, (v / 255 - 0.45) / 0.55) ** 1.6))
    img.paste(Image.new("RGB", (w, h), (12, 9, 6)), (0, 0), m)
    return img


def tratar(img):
    img = ImageOps.exif_transpose(img).convert("RGB")
    if LOOK == "quente":
        # estilo "loja premium": sombras fundas, tom quente, vinheta
        img = ImageEnhance.Contrast(img).enhance(1.18)
        img = ImageEnhance.Brightness(img).enhance(0.93)
        r, g, b = img.split()
        r = r.point(lambda v: min(255, int(v * 1.06 + 4)))
        b = b.point(lambda v: int(v * 0.90))
        img = Image.merge("RGB", (r, g, b))
        img = ImageEnhance.Color(img).enhance(1.08)
        img = img.filter(ImageFilter.UnsharpMask(radius=2, percent=80, threshold=3))
        return vinheta(img)
    img = ImageEnhance.Contrast(img).enhance(1.08)
    img = ImageEnhance.Color(img).enhance(1.05)
    return img.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=3))


def cover(img, w, h, fy=0.4, fx=0.5):
    e = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * e), round(img.height * e)), Image.LANCZOS)
    x, y = int((img.width - w) * fx), int((img.height - h) * fy)
    return img.crop((x, y, x + w, y + h))


def capa(fotos, linhas, w=1080, h=1350):
    base = Image.new("RGB", (w, h), "black")
    n = len(fotos)
    larg = w // n
    for i, f in enumerate(fotos):
        base.paste(cover(tratar(Image.open(f)), larg, h, fy=0.25, fx=0.22), (i * larg, 0))
    sombra = Image.new("L", (w, h), 0)
    ds = ImageDraw.Draw(sombra)
    for y in range(h):
        ds.line((0, y, w, y), fill=int(170 * max(0, (y - h * 0.45) / (h * 0.55))))
    base.paste(Image.new("RGB", (w, h), "black"), (0, 0), sombra)
    d = ImageDraw.Draw(base)
    tam = 190
    f = ImageFont.truetype(str(FONTS / "BigShoulders-Bold.ttf"), tam)
    y = h - 90 - tam * len(linhas) * 0.92
    for l in linhas:
        d.text((w / 2, y), l, font=f, fill="white", anchor="mt")
        y += tam * 0.92
    return base


def main():
    p = argparse.ArgumentParser()
    p.add_argument("fotos", nargs="+")
    p.add_argument("--capa", default="")
    p.add_argument("--foco", type=float, default=0.4)
    p.add_argument("--foco-x", dest="foco_x", type=float, default=0.5)
    p.add_argument("--look", choices=["neutro", "quente"], default="quente",
                   help="quente = sombras fundas, tom quente e vinheta (padrão)")
    p.add_argument("--saida", default=".")
    p.add_argument("--nome", default="")
    a = p.parse_args()
    global LOOK
    LOOK = a.look
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    if a.capa:
        f = out / f"{a.nome or 'capa'}.jpg"
        capa(a.fotos, a.capa.split("|")).save(f, quality=95)
        print(f)
        return
    for foto in a.fotos:
        nome = a.nome or Path(foto).stem
        img = tratar(Image.open(foto))
        for sufixo, (w, h) in {"feed": (1080, 1350), "story": (1080, 1920)}.items():
            f = out / f"{nome}_{sufixo}.jpg"
            cover(img, w, h, a.foco, a.foco_x).save(f, quality=95)
            print(f)


if __name__ == "__main__":
    main()
