---
name: polo-store-posts
description: Cria posts de Instagram (feed 4:5 e story 9:16) e legendas no padrão visual da Polo Store (@usepolostore), loja de roupas e bonés masculinos premium. Use quando o usuário mandar fotos de peças (camisetas, polos, bermudas, bonés, conjuntos) para postar, pedir legenda, frase, calendário ou ideias de conteúdo para a Polo Store.
---

# Posts da Polo Store

Transforma a foto de uma peça em post pronto: imagem com a identidade da marca + legenda + sugestão de horário.

## Antes de começar
**Estilo aprovado: foto limpa (referência @lojapubstore).** O dono REJEITOU os layouts com faixa, moldura, selo e texto em cima da foto (`make_post.py`). Use `scripts/foto_limpa.py` por padrão (look `quente`) e leia `references/referencia-pubstore.md` e `references/referencia-fragnons.md`. Só use `make_post.py` se o usuário pedir esse estilo.

Leia `references/marca.md` (identidade, paleta, tom de voz, hashtags). Para frases e legendas use `references/legendas.md`; para planejar a semana use `references/calendario.md`.

## Fluxo para cada peça
1. **Coletar dados.** O que o usuário não informar, deduza da foto e assuma o padrão:
   - peça e cor (olhe a foto)
   - status: `pronta` (padrão), `encomenda`, `lancamento` ou `ultimas`
   - tamanhos (padrão `P,M,G,GG`)
   - preço: só exiba se o usuário informar
2. **Escolher a frase de impacto** (até 6 palavras) no banco de frases ou criar uma no mesmo tom. Não repita a mesma frase em posts seguidos.
3. **Gerar as imagens (padrão: foto limpa):**
   ```bash
   python3 scripts/foto_limpa.py <foto> [--foco 0.4] [--foco-x 0.5] --saida <pasta> --nome <slug>
   # capa de carrossel com 2-4 fotos e texto grosso:
   python3 scripts/foto_limpa.py f1 f2 f3 --capa "LINHA 1|LINHA 2" --saida <pasta> --nome 01_capa
   ```
   Estilo antigo com arte (só se pedirem):
   ```bash
   python3 scripts/make_post.py --foto <foto> --titulo "<frase>" \
     --produto "<Nome da peça e cor>" --tamanhos "P,M,G,GG" --status pronta \
     [--preco "R$ 129,90"] [--foco 0.45] --saida <pasta> --nome <slug>
   ```
   - `--foco` ajusta o recorte vertical (0 = topo da foto, 1 = base). Se a peça ficar cortada ou escondida atrás do texto, aumente o valor e gere de novo.
   - Gera `<slug>_feed.jpg` (1080x1350) e `<slug>_story.jpg` (1080x1920).
   - Se existir `assets/logo.png` (logo oficial com fundo transparente), ele é usado no canto. Senão, aparece a marca em texto.
4. **Conferir a imagem** (abrir o JPG): a peça precisa estar visível e o texto legível. Ajuste e gere de novo se precisar.
5. **Entregar:** as duas imagens + a legenda no formato de `references/legendas.md` + o melhor horário (12h–13h ou 19h–21h).

## Várias peças de uma vez
Gere um post por peça e sugira um carrossel "Pronta entrega da semana" com todas. Distribua os posts individuais ao longo da semana seguindo o calendário.

## Regras
- Nunca colocar logo, fonte ou slogan de outra marca no layout. A etiqueta original pode aparecer na foto, e a marca pode ser citada na legenda só para descrever a peça.
- Não inventar preço, prazo nem estoque. Se faltar, pergunte ou deixe sem.
- Dicas de foto para o usuário: mesmo fundo sempre (concreto claro), luz de janela, peça passada.
