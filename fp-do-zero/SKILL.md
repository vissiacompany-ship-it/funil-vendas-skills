---
name: fp-do-zero
description: Acionador do funil principal de vendas do Paulo (página longa que leva ao WhatsApp ou a uma call). Pergunta em que etapa ele está (só tenho a ideia, tenho a oferta, tenho a copy, tenho a página...) e chama as skills certas na ordem - fp-oferta, fp-copy-pagina, fp-pagina, fp-whatsapp, fp-call, fp-criativos - passando o material de uma para a outra e mantendo o ESTADO.md do produto. Não faz o trabalho das outras. Use quando o Paulo disser "/fp-do-zero", "vamos montar o funil principal", "tenho um produto/serviço/cliente e quero o funil completo", "por onde eu começo a vender isso", "oferta, página, WhatsApp e call".
---

> **Nota para quem instalou:** esta skill nasceu na empresa Vissia. Onde ler "Paulo", entenda a pessoa que está usando. Caminhos como `0-vissia/`, `1-clientes/`, `3-produtos/`, `4-conhecimento/` e skills de fora deste pacote (`/identidade`, `/xavier` etc.) são da estrutura original: se não existirem, siga sem eles e pergunte o que faltar. Salve os arquivos na pasta do projeto atual.

# Funil principal do zero (`fp-do-zero`)

Skill acionadora. **Não faz oferta, copy, página, atendimento, call nem criativo.** Só descobre onde o Paulo está, chama a skill certa, passa o material e atualiza o `ESTADO.md`. Cada skill é independente e pode ser chamada sozinha a qualquer momento.

## Ler antes
1. `../geral/GERAL.md` (visão geral, pastas, regras do funil).
2. A pasta do cliente ou produto (`CLAUDE.md`, `_memoria/`) e o `ESTADO.md` do produto, se existir. Retomar de onde parou.

## Passo 0: descobrir o ponto de partida
Perguntar em uma linha (com emoji nas opções, para o Paulo clicar):
- 🌱 Só tenho a ideia ou o cliente (sem oferta) → começa na etapa 1
- 📦 Tenho a oferta definida → etapa 2
- ✍️ Tenho a copy → etapa 3
- 🖥️ Tenho a página → etapas 4, 5 ou 6
- Ou o Paulo diz exatamente qual etapa quer → chamar só essa skill.

Também perguntar: **destino da venda** (checkout direto, WhatsApp, call) e **onde isso se encaixa na jornada** (próximo produto, recompra, indicação).

## Etapas e checkpoints

| # | Etapa | Skill | Saída | Checkpoint (o Paulo aprova) |
|---|---|---|---|---|
| 1 | Oferta irresistível | `fp-oferta` | `oferta/ficha-oferta.md` | promessa, mecanismo, entrega, bônus, preço |
| 2 | Copy da página | `fp-copy-pagina` | `oferta/copy-pagina-vendas.md` | esqueleto e depois texto |
| 3 | Página | `fp-pagina` | `pagina/index.html` | referência, plano de seções, hero, página |
| 4 | WhatsApp | `fp-whatsapp` | `whatsapp/mensagens.md` | esqueleto e teste de ponta a ponta |
| 5 | Call | `fp-call` | `comercial/roteiro-call.md` | esqueleto e roteiro |
| 6 | Criativos | `fp-criativos` | `criativo/lote-01.md` | lista, padrão visual, cada criativo |

Ordem sugerida: 1 → 2 → 3 → 4 (ou 5, se o destino for call) → 6. A etapa 6 pode começar assim que a primeira dobra da página estiver aprovada. Passos 4 e 5 não dependem um do outro.

## A ponte entre as etapas
- `fp-oferta` → `fp-copy-pagina`: a ficha da oferta é a única fonte de promessa, mecanismo, bônus, preço e prova. Não perguntar de novo.
- `fp-copy-pagina` → `fp-pagina`: a copy aprovada e a mensagem pronta do WhatsApp.
- `fp-copy-pagina` → `fp-whatsapp` e `fp-call`: o atendimento repete promessa, bônus e preço da copy. Nunca inventa.
- `fp-pagina` → `fp-criativos`: o criativo repete a promessa da primeira dobra.
- Falta identidade do cliente: chamar `/identidade` antes da página.

## Como conduzir
1. Chamar a skill da etapa e deixar ela conduzir os checkpoints dela.
2. Ao terminar cada etapa, **atualizar o `ESTADO.md`** do produto (pronto, falta, depende de quem) e dizer qual é a próxima.
3. Se o Paulo pular uma etapa que a seguinte exige (ex.: pedir página sem copy), avisar e propor fazer a anterior antes.
4. Se o Paulo repetir contexto ou correção, avisar que é repetição e registrar no playbook da etapa.

## Onde salvar
Produto do Paulo: `3-produtos/<nome>/`. Cliente: `1-clientes/<cliente>/<produto>/`. Subpastas: `oferta/`, `pagina/`, `whatsapp/`, `comercial/`, `criativo/` e `ESTADO.md`. Nada na raiz do Vissia; conferir com `ls` no fim.

## Regras
- Cada skill fica com o seu trabalho. Esta só aciona e organiza.
- Prova real, escassez real, sem travessão, esqueleto antes do texto.
- Ao fim do trabalho: perguntar em uma linha se vale mapear o processo, registrar no sistema de gestão e virar conteúdo (`/conteudo`).
