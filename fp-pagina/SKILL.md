---
name: fp-pagina
description: Constrói a página de vendas longa do funil principal (promessa, prova, bônus, garantia, autor, future pacing e botão que abre pop-up com nome, telefone e e-mail e leva ao WhatsApp ou a uma call), no padrão Vissia, a partir da copy aprovada (fp-copy-pagina) e da identidade do cliente. Use quando o Paulo disser "/fp-pagina", "monta a página dessa oferta", "constrói a página de vendas do funil principal". Só a página: oferta, copy, WhatsApp, call e criativos são outras skills.
---

> **Nota para quem instalou:** esta skill nasceu na empresa Vissia. Onde ler "Paulo", entenda a pessoa que está usando. Caminhos como `0-vissia/`, `1-clientes/`, `3-produtos/`, `4-conhecimento/` e skills de fora deste pacote (`/identidade`, `/xavier` etc.) são da estrutura original: se não existirem, siga sem eles e pergunte o que faltar. Salve os arquivos na pasta do projeto atual.

# Página de vendas do funil principal (`fp-pagina`)

Etapa 3 da pasta `funil-principal`. Constrói e verifica a página. Não cria oferta nem copy.

## Entradas obrigatórias
| Entrada | Quem produz | Se não existir |
|---|---|---|
| Copy aprovada (`oferta/copy-pagina-vendas.md`) | `fp-copy-pagina` | chamar `fp-copy-pagina` |
| Guia de identidade do cliente | `/identidade` | chamar `/identidade` |
| Mensagem pronta do WhatsApp (e destino: WhatsApp ou call) | `fp-copy-pagina` / `fp-whatsapp` | definir com o Paulo |

## Ler antes
1. `playbook/3-PAGINA.md` (ordem, referências printadas, pop-up, construção). HTML: `playbook/3-PAGINA.html`.
2. Páginas de referência que a pessoa mandar (nunca criar no escuro).
3. `.claude/skills/pagina-expert/SKILL.md`: regras de hero, container, botão, mobile, deploy. Esta skill usa as mesmas regras.
4. A identidade do cliente (cor, fonte, tom) e a copy aprovada.

## Passos
1. **Referência de estrutura:** pedir ou escolher uma página de referência. De fora vem só estrutura e design. **Checkpoint 1:** referência aprovada.
2. **Plano de seções:** lista das faixas na ordem, com ritmo claro/escuro, o que tem em cada uma e onde ficam os botões. **Checkpoint 2:** plano aprovado.
3. **Ativar `/frontend-design`** e construir: primeiro a primeira dobra (hero) para aprovar, depois a página completa.
   - **Checkpoint 3:** hero aprovado.
4. **Pop-up:** nome, e-mail e DDD+WhatsApp (ou por etapas). Ao enviar, abrir o WhatsApp com a mensagem pronta (`https://wa.me/55<número>?text=...`). Salvar o contato quando houver webhook do GHL. Definir tracking simples: pixel no clique do botão e conversão só no lead real.
5. **Verificar com print:** 1920x960, 1366x680 e 500x800; sem rolagem lateral no celular; nenhuma palavra sozinha na última linha; pop-up abrindo e levando ao WhatsApp. Só então dizer que está pronta.
6. **Entregar o caminho do `index.html`** (não abrir o navegador). Deploy na Vercel só quando o Paulo pedir, com nome de projeto explícito.
7. **Registrar** a página no `INDICE.md` de padrões (inventário, prints, ESTRUTURA.md).

## Onde salvar
`<pasta do produto>/pagina/index.html` com `assets/`. Atualizar `ESTADO.md`. Nada na raiz do Vissia.

## Regras
- De modelo de fora: estrutura e design, nunca cor, fonte ou frase.
- Cor e fonte só da identidade do cliente.
- Pedido de ajuste visual não muda a estrutura do texto; pedido de copy não muda o design.
- Não colocar texto fora da copy aprovada.
- Depoimentos, selos e logos de parceiros só se forem reais.
- Mesmo texto no celular e no desktop.
- Mesa40 está no ar: não mexer sem confirmar.
- Ao fim: perguntar em uma linha se registra no sistema de gestão e se vale virar conteúdo (`/conteudo`); se for caso bom, `/caso-portfolio` (só com autorização do cliente).
