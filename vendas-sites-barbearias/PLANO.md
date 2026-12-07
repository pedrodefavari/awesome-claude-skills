# Venda de sites para barbearias: Nova Andradina e Vale do Ivinhema

Plano para montar o negócio do vídeo "ChatGPT vs Claude: Qual IA Faz R$ 200 Mais Rápido Sozinha?", com você fazendo pelo celular e o Claude fazendo a parte técnica.

**Meta do primeiro mês:** enviar 40 propostas e fechar de 2 a 4 sites. Pelo vídeo, quem decide o resultado é o volume de propostas: muitos donos gostam e mesmo assim não compram.

---

## Como funciona (resumo)

| Etapa | Quem faz | Tempo |
|---|---|---|
| 1. Achar barbearias sem site no Google Maps | Você (prints) | 20 min por cidade |
| 2. Montar a planilha de clientes | Claude (a partir dos prints) | minutos |
| 3. Criar um site de exemplo para cada barbearia | Claude (a partir do site modelo) | minutos por site |
| 4. Enviar a proposta no WhatsApp | Você, uma por uma | 2 min por mensagem |
| 5. Responder, negociar e fechar | Você, com as respostas prontas daqui | - |
| 6. Ajustar o site com os dados reais e publicar | Claude + você | 1 a 2 dias |

---

## Etapa 1: achar as barbearias (pelo celular)

1. Abra o **Google Maps** e pesquise `barbearia Nova Andradina`.
2. Toque em cada resultado e veja se aparece o botão **"Site"**.
   - **Sem site** (ou só com link do Instagram): é cliente em potencial.
   - Com site próprio: pule.
3. Para cada barbearia sem site, **tire um print** do cartão que mostra nome, nota, endereço, telefone e horário.
4. Mande os prints aqui no chat. Pode mandar vários de uma vez.

Depois repita para as outras cidades da região: **Ivinhema, Batayporã, Taquarussu, Anaurilândia, Angélica, Novo Horizonte do Sul, Deodápolis, Glória de Dourados e Jateí**.

Também vale buscar `barbearia` no Instagram com o nome da cidade: muitas barbearias pequenas só existem lá.

**Prioridade:** nota alta no Google (4,5 ou mais) e muitas avaliações, mas sem site. O dono já tem clientes e cuida do negócio, só falta presença online.

---

## Etapa 2: planilha de clientes

O arquivo `leads.csv` tem as colunas que eu preencho a partir dos seus prints. Você atualiza a coluna **status** conforme as conversas andam:

`a contatar` → `proposta enviada` → `respondeu` → `negociando` → `fechado` / `recusou` / `sem resposta`

---

## Etapa 3: site de exemplo personalizado

O **site modelo** (`site-modelo/index.html`) já está pronto. Para cada barbearia, eu troco:

- nome, endereço, WhatsApp e Instagram;
- horários (copiados do Google Maps);
- serviços e preços (se aparecerem no Instagram ou no Maps; senão, ficam como "exemplo").

O site de exemplo sai com uma faixa no topo dizendo **"Modelo de demonstração"**. Isso é importante: deixa claro que é uma proposta, não o site oficial da barbearia.

---

## Etapa 4: mensagens de WhatsApp

**Regras para não ter o número bloqueado:**
- Envie **uma por uma**, no máximo 15 a 20 por dia, sempre personalizadas.
- Nunca use disparo automático nem lista de transmissão para quem não tem seu número salvo.
- Se a pessoa pedir para não mandar mais, pare e marque "recusou" na planilha.
- Envie em horário comercial, de preferência no meio da manhã ou no meio da tarde, em dias de movimento fraco (terça a quinta).

### Mensagem 1: primeiro contato

> Oi, tudo bem? Aqui é o [seu nome], aqui de [sua cidade].
> Vi a **[nome da barbearia]** no Google Maps, nota [nota] com [n] avaliações, parabéns!
> Reparei que vocês ainda não têm site, então montei um modelo de como ficaria, já com os horários e o botão para o cliente agendar direto no WhatsApp:
> [link do site de exemplo]
> Se curtir, deixo ele no ar com o seu domínio. Posso te mandar os detalhes?

### Mensagem 2: lembrete (2 dias depois, se não respondeu)

> Oi, [nome]! Conseguiu dar uma olhada no site que eu montei para a [barbearia]? Qualquer coisa que quiser mudar (foto, preço, cor), eu ajusto sem compromisso.

### Mensagem 3: última tentativa (5 dias depois)

> [Nome], último toque para não te incomodar: o modelo da [barbearia] continua aqui ([link]). Se um dia quiser colocar no ar, é só me chamar. Abraço e bom trabalho!

### Quando a pessoa responde "quanto custa?"

> O site completo sai por **R$ 297**: metade agora no Pix e metade quando estiver no ar, com seu endereço próprio (tipo **suabarbearia.com.br**).
> Está incluso: o site com seus serviços, preços, horários, fotos, mapa e botão de agendamento no WhatsApp, além do primeiro ano de domínio e hospedagem.
> Fica pronto em até 3 dias depois que você me mandar as fotos e os preços.

---

## Etapa 5: preços e negociação

**Tabela:**

| Plano | Preço | O que inclui |
|---|---|---|
| Site completo | **R$ 297** (50% + 50%) | Site, domínio .com.br e hospedagem do 1º ano, 1 rodada de ajustes |
| Manutenção (opcional) | **R$ 39/mês** | Mudanças de preço, fotos e horários quando ele pedir |
| Renovação anual (sem manutenção) | **R$ 120/ano** | Domínio e hospedagem do ano seguinte |

**Sua margem:** o custo é o domínio .com.br (cerca de R$ 40 por ano no registro.br) mais a hospedagem. A hospedagem pode ser gratuita no começo (Netlify ou Cloudflare Pages); a Hostinger, como no vídeo, só vale quando você tiver vários clientes.

**Regra de ouro do vídeo:** se o cliente oferecer menos (ex.: "faço por R$ 200"), **segure o preço e facilite o pagamento** em vez de baixar.

### Respostas para as objeções mais comuns

**"Tá caro" / "Faz por R$ 200?"**
> Entendo! O valor é R$ 297 porque já inclui o domínio e a hospedagem do primeiro ano, então você não paga mais nada por 12 meses. Para facilitar, dá para fazer metade agora e metade só quando estiver no ar, aí você vê pronto antes de pagar o resto.

**"Já tenho Instagram"**
> O Instagram é ótimo e continua! O site entra junto: quando alguém pesquisa "barbearia em [cidade]" no Google, ele aparece com seus preços, horários e o botão de agendar, e leva a pessoa para o seu Instagram também.

**"Vou pensar"**
> Tranquilo! Só para eu saber: o que você mudaria no modelo? Se for detalhe, eu já ajusto e te mando, sem compromisso.

**"Meu sobrinho / um conhecido faz"**
> Show! Se ele não conseguir, o modelo está pronto aqui, é só me chamar.

**"Não tenho tempo para mandar foto e informação"**
> Sem problema, eu pego tudo do seu Google e do seu Instagram. Você só confere no final.

### Fechamento

1. Confirme o combinado por escrito no WhatsApp: valor, o que inclui, prazo e forma de pagamento.
2. Receba os 50% no Pix.
3. Peça: logo (se tiver), 3 a 6 fotos do espaço e dos cortes, lista de serviços e preços, e o nome que ele quer no domínio.
4. Me mande tudo aqui: eu atualizo o site e tiro a faixa de demonstração.

---

## Etapa 6: entrega

1. Registrar o domínio no **registro.br** (no seu CPF/CNPJ ou no do cliente; o melhor é no do cliente, para ser dele).
2. Publicar o site (eu te passo o passo a passo na hora, pelo celular mesmo).
3. Mandar o link final e receber os outros 50%.
4. **Extra que vende sozinho:** colocar o link do site no perfil do Google Maps e na bio do Instagram da barbearia.
5. Peça uma indicação: "Conhece outro dono de barbearia ou salão que precisa de site?"

---

## Rotina sugerida (30 min por dia)

- **Segunda:** prints de uma cidade nova e envio para o Claude.
- **Terça a quinta:** 15 propostas por dia e respostas às conversas.
- **Sexta:** lembretes (mensagens 2 e 3) e atualização da planilha.

Depois das barbearias, o mesmo modelo serve para **salões, manicures, pet shops, lanchonetes e oficinas**. É só me pedir uma versão nova do site modelo.
