---
name: fp-whatsapp
description: Monta o atendimento no WhatsApp do funil principal (quando o lead vem da página, pelo pop-up e pela mensagem pronta do botão): mensagem pronta do botão, boas-vindas automática com áudio, follow-up de 3 dias, resposta para cada objeção, escassez honesta, fechamento com link de pagamento e pós-venda. Funciona para atendimento humano e para agente de IA no GHL. Parte da oferta aprovada. Use quando o Paulo disser "/fp-whatsapp", "monta o atendimento do WhatsApp dessa oferta", "scripts de WhatsApp do funil", "mensagem de boas-vindas e follow-up". Só o atendimento no WhatsApp: a call é a fp-call.
---

> **Nota para quem instalou:** esta skill nasceu na empresa Vissia. Onde ler "Paulo", entenda a pessoa que está usando. Caminhos como `0-vissia/`, `1-clientes/`, `3-produtos/`, `4-conhecimento/` e skills de fora deste pacote (`/identidade`, `/xavier` etc.) são da estrutura original: se não existirem, siga sem eles e pergunte o que faltar. Salve os arquivos na pasta do projeto atual.

# Atendimento no WhatsApp (`fp-whatsapp`)

Etapa 4 da pasta `funil-principal`. Só o atendimento escrito. Não cria oferta, copy de página, nem a call.

## Ler antes
1. `playbook/4-WHATSAPP.md` (passo a passo com os 6 prints reais). HTML: `playbook/4-WHATSAPP.html`.
2. `oferta/ficha-oferta.md` aprovada e a copy da página (o atendimento repete a promessa e os bônus, nunca inventa).
3. `4-conhecimento/cursos-e-sistemas/vendas-whatsapp/` (método ACV e vibe selling).
4. Se for agente de IA no GHL: `4-conhecimento/frameworks/framework-ia-conversation.md` e `framework-agentes-ghl-por-funil.md`.
5. Pasta do cliente (tom de voz, regras de linguagem, termos proibidos).

## Passos
1. **Confirmar** destino da venda (checkout direto ou call), quem atende (humano ou IA) e o tom.
2. **Esqueleto:** lista das mensagens (botão, boas-vindas, follow-up 1/2/3, objeções, fechamento, pós-venda) com uma linha cada. **Checkpoint 1:** esqueleto aprovado.
3. **Escrever** em `modelos/mensagens.md` copiado para a pasta do produto: texto completo de cada mensagem, com o roteiro do áudio de boas-vindas.
4. **Se for IA no GHL:** montar o prompt do agente com as mensagens como base; regras de "nunca inventar", quando passar para humano. Entregar o **prompt inteiro**, não só o trecho. Respeitar o limite de caracteres do campo (contador do GHL ≈ `wc` menos 1).
5. **Testar:** o Paulo roda a conversa de ponta a ponta (botão, boas-vindas, uma objeção, fechamento). **Checkpoint 2:** aprovado.

## Onde salvar
`<pasta do produto>/whatsapp/mensagens.md` (e `prompt-agente.md` se houver IA). Atualizar `ESTADO.md`. Nada na raiz.

## Regras
- **A IA e o atendente nunca inventam** preço, prazo, vaga ou bônus. Só o que está na ficha.
- Escassez só com motivo verdadeiro.
- Mensagens curtas, uma ideia por mensagem, linguagem do avatar, sem travessão.
- Frases dos prints são referência de estrutura, jamais copiar.
- Ao corrigir um prompt, banir a frase que falhou e devolver o prompt completo.
- GHL: antes de prescrever ação na tela, ver a tela.
- Ao fim: perguntar em uma linha se registra no sistema de gestão.
