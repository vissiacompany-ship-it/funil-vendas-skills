---
name: fp-copy-pagina
description: Escreve a copy da página de vendas longa do funil principal (a que termina no botão que abre pop-up e leva ao WhatsApp), bloco a bloco, na estrutura de 14 blocos do mentor do Paulo (promessa, vídeo, mecanismo, pra quem serve, depoimentos, história, o que vai receber, exemplo, garantia, autor, bônus, future pacing, chamada para ação, dicas finais). Parte da ficha de oferta aprovada (fp-oferta). Mostra o esqueleto para aprovação e depois escreve o texto. Use quando o Paulo disser "/fp-copy-pagina", "copy da página de vendas", "escreve a copy dessa oferta", "carta de vendas". Só copy: a página visual é a fp-pagina.
---

> **Nota para quem instalou:** esta skill nasceu na empresa Vissia. Onde ler "Paulo", entenda a pessoa que está usando. Caminhos como `0-vissia/`, `1-clientes/`, `3-produtos/`, `4-conhecimento/` e skills de fora deste pacote (`/identidade`, `/xavier` etc.) são da estrutura original: se não existirem, siga sem eles e pergunte o que faltar. Salve os arquivos na pasta do projeto atual.

# Copy da página de vendas (`fp-copy-pagina`)

Etapa 2 da pasta `funil-principal`. Escreve só o texto. Não monta página.

## Ler antes
1. `playbook/2-COPY.md` (14 blocos, moldes, padrões, cuidados). HTML com prints: `playbook/2-COPY.html`.
2. `oferta/ficha-oferta.md` do produto. **Sem ficha aprovada, não começar: chamar a `fp-oferta`.**
3. Pasta do cliente ou produto (CLAUDE.md, `_memoria/`), guia de identidade e tom de voz quando existirem (`/identidade`, `/playbook-tom`).
4. Banco de copy (`4-conhecimento/copy/3-banco-copy/`) e frameworks antes de começar do zero.

## Passos
1. **Confirmar** funil, avatar e oferta exata (a ficha). Perguntar só o que faltar.
2. **Esqueleto primeiro:** preencher `modelos/esqueleto-copy.md` (uma linha por bloco, com **a promessa de uma frase da seção** e a prova que ela usa). Usar a ordem das validadas (seção "A ordem que se repete" do playbook) e incluir os blocos que os 14 não tinham quando cabem: "mesmo que", pra quem NÃO é, comparativo tradicional x método, empilhar valor, 3 opções. Mostrar ao Paulo.
   - **Checkpoint 1:** esqueleto aprovado. Não escrever texto antes.
3. **Escrever o texto completo** bloco a bloco, seguindo os moldes do playbook. Salvar em `copy-pagina-vendas.md` com um título por bloco e, no topo, tipo de funil, produto, cliente, avatar e data.
   - Direto, começa pela dor e nunca pela solução, na linguagem do avatar, prova antes da oferta, um CTA por bloco, sem jargão corporativo.
4. **Botões e mensagem do WhatsApp:** definir o texto de cada botão, o microtexto e a mensagem pronta que abre no WhatsApp (ver `../fp-whatsapp`).
5. **Conferir** com a lista do esqueleto. Se houver promessa de renda ou saúde, indicar a revisão com `compliance-checker`.
   - **Checkpoint 2:** texto aprovado.
6. Entregar para a `fp-pagina`.

## Onde salvar
`<pasta do produto>/oferta/copy-pagina-vendas.md` (esqueleto em `oferta/esqueleto-copy.md`). Atualizar `ESTADO.md`. Nada na raiz.
Arquivo novo no banco de copy leva cabeçalho (funil, ativo, produto, cliente, avatar, resultado, data, o que funcionou) quando for virar referência.

## Regras
- **Nunca inventar** depoimento, número, prazo, escassez ou autoridade. Sem prova de cliente: usar as saídas do bloco 5.
- Referência de página dá ordem, função e promessa de cada seção, jamais as frases, números, nomes de método ou depoimentos.
- **Toda seção tem uma promessa de uma linha** (resultado, descoberta, alívio, identificação, quebra de objeção, prova, autoridade, diferença, valor, risco zero, urgência com motivo, decisão). Seção sem promessa não entra.
- Nunca travessão. Nunca palavra sozinha na última linha.
- Mobile tem o mesmo texto do desktop.
- Pedido de copy não muda o design de uma página pronta: editar só as seções pedidas.
- Mercado global: adaptar culturalmente, nunca traduzir literal.
