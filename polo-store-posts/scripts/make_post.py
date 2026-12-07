#!/usr/bin/env python3
"""Gera posts no padrão visual da Polo Store (feed 4:5 e story 9:16).

Uso:
  python3 make_post.py --foto camiseta.jpg --titulo "Clássico que não sai de moda" \
      --produto "Polo Piquet Preta" --tamanhos "P,M,G,GG" --status pronta \
      [--preco "R$ 129,90"] [--saida pasta/] [--formato feed|story|ambos]
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
LOGO = ROOT / "assets" / "logo.png"  # opcional: logo oficial em PNG

VERDE = (29, 42, 26)        # verde do logo
VERDE_CLARO = (58, 82, 54)
CREME = (239, 230, 210)
BRANCO = (255, 255, 255)

STATUS = {
    "pronta": "PRONTA ENTREGA",
    "encomenda": "SOB ENCOMENDA",
    "lancamento": "LANÇAMENTO",
    "ultimas": "ÚLTIMAS UNIDADES",
}


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def cover(img, w, h, foco_y=0.45, foco_x=0.5):
    """Recorta a foto preenchendo w x h (como object-fit: cover)."""
    img = ImageOps.exif_transpose(img).convert("RGB")
    escala = max(w / img.width, h / img.height)
    nw, nh = round(img.width * escala), round(img.height * escala)
    img = img.resize((nw, nh), Image.LANCZOS)
    x = int((nw - w) * foco_x)
    y = int((nh - h) * foco_y)
    return img.crop((x, y, x + w, y + h))


def gradiente(w, h, inicio, cor=VERDE, opac_max=245):
    """Faixa escura subindo do rodapé, pra o texto ficar legível."""
    g = Image.new("L", (1, h), 0)
    for y in range(h):
        t = 0 if y < inicio else (y - inicio) / (h - inicio)
        g.putpixel((0, y), int(opac_max * min(1, t ** 0.8 * 1.15)))
    g = g.resize((w, h))
    camada = Image.new("RGB", (w, h), cor)
    return camada, g


def quebra(draw, texto, fnt, largura):
    linhas, atual = [], ""
    for p in texto.split():
        teste = (atual + " " + p).strip()
        if draw.textlength(teste, font=fnt) <= largura:
            atual = teste
        else:
            if atual:
                linhas.append(atual)
            atual = p
    if atual:
        linhas.append(atual)
    return linhas


def marca(base, x, y, alinhamento="right"):
    """Logo oficial (se existir em assets/logo.png) ou a marca em texto."""
    d = ImageDraw.Draw(base)
    if LOGO.exists():
        logo = Image.open(LOGO).convert("RGBA")
        logo.thumbnail((150, 150), Image.LANCZOS)
        px = x - logo.width if alinhamento == "right" else x
        base.paste(logo, (px, y), logo)
        return
    f1 = font("Lora-Bold.ttf", 38)
    t1 = "POLO STORE"
    w1 = d.textlength(t1, font=f1)
    px = x - w1 if alinhamento == "right" else x
    d.text((px + 2, y + 2), t1, font=f1, fill=(0, 0, 0))
    d.text((px, y), t1, font=f1, fill=BRANCO)
    cx = px + w1 / 2
    for dx in (-30, 0, 30):
        estrela(d, cx + dx, y + 64, 9, CREME)


def estrela(d, cx, cy, r, cor):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=cor)


def selo(d, x, y, texto):
    f = font("Outfit-Bold.ttf", 30)
    w = d.textlength(texto, font=f)
    pad_x, h = 30, 62
    d.rounded_rectangle((x, y, x + w + 2 * pad_x, y + h), radius=h // 2, fill=VERDE,
                        outline=CREME, width=2)
    d.text((x + pad_x, y + h / 2), texto, font=f, fill=CREME, anchor="lm")


def tamanhos(d, x, y, lista):
    f = font("Outfit-Bold.ttf", 30)
    for t in lista:
        w = max(64, d.textlength(t, font=f) + 34)
        d.rounded_rectangle((x, y, x + w, y + 58), radius=10, outline=CREME, width=2)
        d.text((x + w / 2, y + 29), t, font=f, fill=CREME, anchor="mm")
        x += w + 14
    return x


def montar(foto, args, w, h):
    base = cover(Image.open(foto), w, h, foco_y=args.foco, foco_x=args.foco_x)
    # leve contraste/nitidez
    base = base.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=3))

    inicio_grad = int(h * (0.55 if h > 1400 else 0.50))
    camada, mascara = gradiente(w, h, inicio_grad)
    base.paste(camada, (0, 0), mascara)

    d = ImageDraw.Draw(base)
    m = 64
    topo = 70 if h > 1400 else m

    selo(d, m, topo, STATUS[args.status])
    marca(base, w - m, topo - 6)

    # bloco inferior, de baixo para cima
    f_rod = font("Outfit-Regular.ttf", 27)
    f_prod = font("Outfit-Bold.ttf", 34)
    f_tit = font("Lora-Italic.ttf", 76 if w >= 1080 else 60)
    f_preco = font("Outfit-Bold.ttf", 44)

    y = h - (150 if h > 1400 else m) - 34
    rodape = "Peça pelo Direct ou WhatsApp  •  Enviamos para todo Brasil"
    d.text((m, y), rodape, font=f_rod, fill=CREME)
    d.line((m, y - 26, w - m, y - 26), fill=(*CREME,), width=1)

    y -= 26 + 30 + 58
    fim = tamanhos(d, m, y, [t.strip().upper() for t in args.tamanhos.split(",") if t.strip()])
    if args.preco:
        d.text((w - m, y + 29), args.preco, font=f_preco, fill=BRANCO, anchor="rm")

    y -= 30 + 40
    d.text((m, y), args.produto.upper(), font=f_prod, fill=CREME)

    linhas = quebra(d, args.titulo, f_tit, w - 2 * m)
    alt = 88 if w >= 1080 else 70
    y -= 24 + alt * len(linhas)
    for i, l in enumerate(linhas):
        d.text((m, y + i * alt), l, font=f_tit, fill=BRANCO)

    return base


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--foto", required=True)
    p.add_argument("--titulo", required=True, help="Frase de impacto")
    p.add_argument("--produto", required=True, help="Nome da peça")
    p.add_argument("--tamanhos", default="P,M,G,GG")
    p.add_argument("--status", choices=STATUS.keys(), default="pronta")
    p.add_argument("--preco", default="")
    p.add_argument("--foco", type=float, default=0.45,
                   help="0 = mostra o topo da foto, 1 = mostra a base")
    p.add_argument("--foco-x", dest="foco_x", type=float, default=0.5,
                   help="0 = mostra a esquerda da foto, 1 = mostra a direita")
    p.add_argument("--formato", choices=["feed", "story", "ambos"], default="ambos")
    p.add_argument("--saida", default=".")
    p.add_argument("--nome", default="")
    a = p.parse_args()

    saida = Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)
    nome = a.nome or Path(a.foto).stem
    gerados = []
    if a.formato in ("feed", "ambos"):
        f = saida / f"{nome}_feed.jpg"
        montar(a.foto, a, 1080, 1350).save(f, quality=95)
        gerados.append(f)
    if a.formato in ("story", "ambos"):
        f = saida / f"{nome}_story.jpg"
        montar(a.foto, a, 1080, 1920).save(f, quality=95)
        gerados.append(f)
    for f in gerados:
        print(f)


if __name__ == "__main__":
    main()
