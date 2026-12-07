---
name: fp-oferta
description: Cria a oferta irresistível de um produto, serviço, consultoria ou mentoria do Paulo ou de um cliente da Vissia, pelo método do mentor do Paulo (promessa específica com "sem [objeções]", mecanismo único, prova, bônus com preço, garantia, por que agora). Primeira etapa do funil principal (página longa que leva ao WhatsApp). Faz o briefing do produto (16 perguntas), monta a ficha da oferta e pede aprovação. Use quando o Paulo disser "/fp-oferta", "vamos criar a oferta", "tenho um produto/ideia/cliente e preciso da oferta", "oferta irresistível". Só faz a oferta: copy, página, WhatsApp, call e criativos são outras skills da pasta funil-principal.
---

> **Nota para quem instalou:** esta skill nasceu na empresa Vissia. Onde ler "Paulo", entenda a pessoa que está usando. Caminhos como `0-vissia/`, `1-clientes/`, `3-produtos/`, `4-conhecimento/` e skills de fora deste pacote (`/identidade`, `/xavier` etc.) são da estrutura original: se não existirem, siga sem eles e pergunte o que faltar. Salve os arquivos na pasta do projeto atual.

# Oferta irresistível (`fp-oferta`)

Etapa 1 da pasta `funil-principal`. Só cria a oferta. Não escreve copy de página, não monta página, não faz atendimento.

## Ler antes
1. `playbook/1-OFERTA.md` (método completo, checklist, as 16 perguntas do briefing).
2. A pasta do cliente ou produto: `CLAUDE.md`, `_memoria/`, `BRIEFING.md` e `ESTADO.md` se existirem.
3. `4-conhecimento/frameworks/framework-oferta-narrativa.md` e `framework-mecanismo-unico.md`.
4. `0-vissia/inteligencia/precificacao` ao precificar serviço novo.
5. Se o nicho não tiver pesquisa de avatar, rodar `/xavier` e `/nucleo-oferta` antes. Esta skill usa o resultado deles, não refaz a pesquisa.

Playbook visual (HTML com prints): `playbook/1-OFERTA.html`. Visão geral do funil: `../geral/PLAYBOOK-GERAL.html`.

## Passos
1. **Identificar o dono** (Paulo, cliente ou app) e o tipo (serviço, produto, consultoria, mentoria). Ler a pasta dele. Perguntar onde isso se encaixa na jornada (atração → funil → comercial → venda → recompra → indicação).
2. **Briefing do produto:** responder as 16 perguntas do playbook com o que já existe nos arquivos. Perguntar ao Paulo só o que faltar, uma ou duas perguntas por vez, em linguagem simples.
3. **Esqueleto da oferta (uma linha por campo)** para o Paulo aprovar antes de detalhar: promessa na fórmula, mecanismo, entrega, bônus, preço, garantia, prova disponível.
   - **Checkpoint 1:** promessa e mecanismo aprovados.
4. **Detalhar:** preencher `modelos/ficha-oferta.md` na pasta do produto. Bônus sempre com valor de mercado ao lado e a objeção que cada um mata. Preço com âncora e motivo real.
   - **Checkpoint 2:** ficha aprovada.
5. **Passar adiante:** a ficha é a entrada da `fp-copy-pagina`.

## Onde salvar
- Produto do Paulo: `3-produtos/<nome>/oferta/ficha-oferta.md`.
- Cliente: `1-clientes/<cliente>/<produto>/oferta/ficha-oferta.md`.
- Criar ou atualizar `ESTADO.md` na pasta do produto (pronto, falta, depende de quem).
- Nada na raiz do Vissia.

## Regras
- Prova real sempre. **Nunca inventar** depoimento, número, resultado ou autoridade. Sem prova: usar as saídas do playbook (prova própria, técnica, demonstração).
- Promessa de renda ou saúde só com prova real; revisar com `compliance-checker` antes de anunciar.
- Preço, prazo e escassez só com motivo verdadeiro.
- Exemplos de terceiros servem de estrutura. Nunca copiar frases, números ou nome de método.
- Sem travessão na copy. Português do Brasil.
- Se o Paulo repetir uma correção ou pedir algo que ele já fez, avisar que é repetição e propor registrar no playbook.
- Ao fim: perguntar em uma linha se registra no sistema de gestão e se vale virar conteúdo (`/conteudo`).
