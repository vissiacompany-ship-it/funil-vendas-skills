# Funil Principal: do produto ao fechamento

O funil que o Paulo usa para vender serviço, produto, consultoria e mentoria (dele e de clientes). Método do mentor, ainda válido. Cada etapa é uma skill separada, com seu playbook, seus prints e seus modelos. Esta página é o geral: mostra como as partes se encaixam.

## O funil em uma linha

**Anúncio → página longa → botão → pop-up (nome, telefone, e-mail) → WhatsApp (ou call) → fechamento → pós-venda.**

A página faz o trabalho de convencer. O WhatsApp (ou a call) é o lugar de **fechar e tirar dúvida**, não de vender do zero.

Todo projeto é pensado na jornada completa: **atração → funis → comercial → venda → recompra/upsell → indicação.** Ao começar, perguntar onde isso se encaixa.

## As etapas e as skills

| # | Etapa | Skill | Entrada | Saída |
|---|---|---|---|---|
| 1 | Oferta irresistível | `fp-oferta` | ideia, produto ou cliente | ficha da oferta aprovada |
| 2 | Copy da página de vendas | `fp-copy-pagina` | ficha da oferta | esqueleto e copy dos 14 blocos |
| 3 | Página | `fp-pagina` | copy + identidade | `index.html` com pop-up |
| 4 | Atendimento no WhatsApp | `fp-whatsapp` | ficha e copy | mensagens, follow-up e objeções (ou prompt do agente) |
| 5 | Call de vendas | `fp-call` | ficha da oferta | roteiro Spin Selling |
| 6 | Criativos | `fp-criativos` | ficha e primeira dobra | lote de criativos e controle |

A `fp-do-zero` é o acionador: pergunta onde o Paulo está, chama a skill certa na ordem e atualiza o `ESTADO.md`. Ela não faz o trabalho das outras.

**Quando usar cada uma sozinha:** cada skill funciona isolada. Se o Paulo só precisa dos scripts de WhatsApp de uma oferta que já existe, vai direto na `fp-whatsapp`.

## Pastas

```
funil-principal/
  fp-do-zero/       acionador, na ordem, com ESTADO.md
  geral/            esta visão geral (PLAYBOOK-GERAL.html)
  fp-oferta/        SKILL.md · playbook/1-OFERTA.md+html · modelos/ficha-oferta.md
  fp-copy-pagina/   SKILL.md · playbook/2-COPY.md+html · modelos/esqueleto-copy.md
  fp-pagina/        SKILL.md · playbook/3-PAGINA.md+html
  fp-whatsapp/      SKILL.md · playbook/4-WHATSAPP.md+html · modelos/mensagens.md
  fp-call/          SKILL.md · playbook/5-CALL.md+html · modelos/roteiro-call.md
  fp-criativos/     SKILL.md · playbook/6-CRIATIVOS.md+html · modelos/lote-criativos.md
  gerar_html.py     refaz todos os HTML a partir dos .md
```

## Regras do funil inteiro

- **Prova real sempre.** Nunca inventar depoimento, número, resultado ou autoridade.
- **Escassez e preço só com motivo verdadeiro.** Mentir na oferta perde o resto da escada de valor.
- **Material de terceiro:** só estrutura e método, nunca frases, números ou nome de método.
- **Esqueleto antes de texto.** Checkpoint de aprovação do Paulo em cada etapa.
- **Identidade do cliente antes de qualquer entrega visual** (`/identidade`).
- **Compliance** em promessa de renda ou saúde (`compliance-checker`).
- **Sem travessão** na copy. Português do Brasil.
- Cada produto tem pasta própria com `ESTADO.md` (pronto, falta, depende de quem). Nada na raiz do Vissia.

## Como evoluir

- Corrigiu algo duas vezes? Registrar no playbook da etapa.
- Página ou oferta nova estudada: printar e acrescentar ao playbook (`3-PAGINA.md` ou `6-CRIATIVOS.md`) e rodar o gerador.
- Toda página que a Vissia fizer entra no `INDICE.md` de padrões de sites e páginas.
