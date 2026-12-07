---
name: fp-criativos
description: Planeja o lote de criativos (anúncios) do funil principal, a partir da oferta aprovada e da primeira dobra da página - transforma características em benefícios (10 passos do criativo campeão), distribui 2 criativos por nível de consciência para teste, escolhe o padrão visual (um criativo por serviço com prova na mão, anúncio que repete a promessa da página, aula gratuita como isca) e entrega a lista com texto, formato, prova e CTA, mais o controle do que já foi testado. Chama as skills que produzem o criativo em si (ad-copy, /ganchos, lt-criativos, /video-ia, /foto-ia). Use quando o Paulo disser "/fp-criativos", "criativos dessa oferta", "anúncios para esse funil", "lote de criativos". Só planeja e escreve o lote; não faz oferta, página, WhatsApp nem call.
---

> **Nota para quem instalou:** esta skill nasceu na empresa Vissia. Onde ler "Paulo", entenda a pessoa que está usando. Caminhos como `0-vissia/`, `1-clientes/`, `3-produtos/`, `4-conhecimento/` e skills de fora deste pacote (`/identidade`, `/xavier` etc.) são da estrutura original: se não existirem, siga sem eles e pergunte o que faltar. Salve os arquivos na pasta do projeto atual.

# Criativos do funil (`fp-criativos`)

Etapa 6 da pasta `funil-principal`. Planeja o lote e escreve cada criativo. A produção da imagem ou vídeo usa as skills existentes.

## Ler antes
1. `playbook/6-CRIATIVOS.md` (10 passos, níveis de consciência, 4 padrões visuais com prints). HTML: `playbook/6-CRIATIVOS.html`.
2. `oferta/ficha-oferta.md` e a primeira dobra da página (o criativo repete a promessa dela).
3. Pasta do cliente (identidade, tom, termos proibidos).
4. `.claude/skills/low-ticket/low-ticket-k/skills/lt-criativos-imagem` quando o funil for low ticket (controle de combinações já testadas).
5. Controle de lotes anteriores do produto, se existir (`criativo/controle.md`).

## Passos
1. **Benefícios:** preencher o quadro de 10 características → benefícios → frase de criativo (`modelos/lote-criativos.md`).
2. **Níveis:** distribuir 2 criativos por nível de consciência para o teste.
3. **Padrão visual:** escolher com o Paulo entre os padrões do playbook (um criativo por entregável com prova na mão, anúncio que repete a promessa, aula gratuita como isca). Abrir os prints do padrão escolhido. **Checkpoint 1:** lista e padrão aprovados.
4. **Escrever cada criativo:** formato, estilo, texto sobreposto, cor, emoção, prova real, CTA, texto principal, título e descrição. Com o prompt de imagem quando for gerar (`/foto-ia`, `lt-criativos-imagem`). **Checkpoint 2:** aprovado.
5. **Conferir** coerência com a página (mesma promessa) e compliance.
6. **Registrar no controle** o que foi feito, para o próximo lote não repetir.

## Onde salvar
`<pasta do produto>/criativo/lote-01.md` e `criativo/controle.md`. Atualizar `ESTADO.md`. Nada na raiz.

## Regras
- Benefício, nunca característica.
- Mesma promessa do anúncio e da primeira dobra da página.
- Prova real, nunca inventar número ou depoimento.
- Revisar compliance (renda, saúde, antes e depois).
- Dados da Meta: CTR, CPC, CPL e ROAS lado a lado, 3 melhores e 3 piores, com recomendação (pausar, escalar ou testar variação).
- Prompt de imagem: não inventar elemento, elementos integrados; logo e rosto pelos fluxos próprios.
- Orgânico não é anúncio: não misturar.
- Sem travessão.
