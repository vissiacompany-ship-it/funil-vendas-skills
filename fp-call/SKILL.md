---
name: fp-call
description: Monta o roteiro da call de vendas (sessão estratégica de alto ticket) do funil principal, no método Spin Selling do mentor do Paulo (situação, problema, implicação, necessidade): abertura, perguntas do nicho, meta e motivo, prova, implicação, apresentação em passos, fechamento com preço e condição real, e follow-up depois da call. Usada quando o botão da página leva a uma call em vez de checkout direto. Use quando o Paulo disser "/fp-call", "roteiro da call dessa oferta", "script de reunião de vendas", "como conduzir a call", "Spin Selling". Só a call: o atendimento escrito é a fp-whatsapp.
---

> **Nota para quem instalou:** esta skill nasceu na empresa Vissia. Onde ler "Paulo", entenda a pessoa que está usando. Caminhos como `0-vissia/`, `1-clientes/`, `3-produtos/`, `4-conhecimento/` e skills de fora deste pacote (`/identidade`, `/xavier` etc.) são da estrutura original: se não existirem, siga sem eles e pergunte o que faltar. Salve os arquivos na pasta do projeto atual.

# Call de vendas (`fp-call`)

Etapa 5 da pasta `funil-principal`. Só o roteiro e o preparo da call.

## Ler antes
1. `playbook/5-CALL.md` (roteiro completo, antes e depois da call). HTML: `playbook/5-CALL.html`.
2. `oferta/ficha-oferta.md` aprovada (promessa, mecanismo, preço, garantia).
3. `0-vissia/inteligencia/precificacao` e a ficha do cliente (se a call for da Vissia vendendo serviço).
4. O que o lead já respondeu no pop-up e no WhatsApp.

## Passos
1. **Confirmar** quem conduz (Paulo, closer, SDR agenda), a duração e o destino (contrato, proposta, checkout).
2. **Adaptar o roteiro** ao nicho: preencher `modelos/roteiro-call.md` com as perguntas de situação e problema reais do avatar, a prova, a apresentação em passos e o fechamento. O esqueleto do playbook não muda; o conteúdo vem da oferta.
3. **Esqueleto primeiro** (uma linha por etapa). **Checkpoint 1:** esqueleto aprovado.
4. **Detalhar** perguntas, transições e a frase de fechamento. Preparar a lista de objeções esperadas e resposta curta para cada (ver `../fp-whatsapp/modelos/mensagens.md`).
5. **Follow-up pós-call:** resumo por escrito em até 1 hora e sequência de 24 h, 3 dias e 7 dias.
   - **Checkpoint 2:** roteiro aprovado.

## Onde salvar
`<pasta do produto>/comercial/roteiro-call.md`. Atualizar `ESTADO.md`. Nada na raiz.

## Regras
- Preço, desconto e prazo de decisão **só com motivo real**. Valores do mentor são exemplo, não da Vissia.
- Prova real; nunca inventar caso.
- O gancho da call é algo que o lead realmente recebe (diagnóstico ou plano de ação).
- Frases de exemplo são estrutura; reescrever no tom do especialista.
- Sem travessão.
- Se o Paulo repetir uma correção, registrar no playbook e avisar que é repetição.
