# 3 · A página (estrutura e design)

A página longa do funil principal: educa, convence e termina em botão que abre um pop-up (nome, telefone, e-mail) e leva ao WhatsApp (ou a uma agenda de call). Esta parte é só visual e construção. O texto vem da `2-COPY.md`.

**De modelo de referência se tira só estrutura e design, nunca cor, fonte, frase ou número.** A cor vem da identidade do cliente.

## 1. Ordem dos blocos na tela

Faixas alternando claro e escuro dão ritmo. Cada faixa tem um propósito e termina em botão.

1. Primeira dobra: promessa + vídeo (ou foto do expert) + botão, tudo sem rolar.
2. Prova e contexto (dado de mercado, resultado).
3. Mecanismo em cards.
4. Para quem serve (lista com check).
5. Depoimentos em vídeo, cada um com texto de apoio.
6. Conteúdo: o que recebe, módulos ou etapas.
7. Bônus em caixas com valor.
8. Garantia com selo.
9. Autor.
10. Future pacing.
11. Chamada final com as 3 saídas.
12. Rodapé e botão flutuante de WhatsApp.

## 2. O pop-up

O botão não leva direto ao checkout: abre um pop-up curto, que captura o contato antes do WhatsApp (ou da call).

Especificação:
- Título com o nome do produto: "Quero mais informações sobre [produto]".
- Uma frase: "Preencha o formulário abaixo que em breve entrarei em contato com você".
- 3 campos: Nome, E-mail, DDD + WhatsApp.
- Botão com a ação exata ("Quero agendar uma chamada de vídeo" ou "Quero finalizar minha inscrição").
- Após enviar: salvar o contato (GHL via webhook, quando houver) e abrir o WhatsApp com a **mensagem pronta** da oferta.
- Formulário em popup por etapas é o padrão da Vissia (um campo por vez, quando fizer sentido).
- Pixel e eventos: conversão só no lead real (ver regras de tracking).

## O que as páginas que vendem têm em comum

Sem menu; vídeo e botão na primeira dobra; prova logo depois (vídeos e prints reais); mecanismo com nome em cartões; "para quem é" e "mesmo que"; número de autoridade grande; bônus como presente; escassez com motivo real; garantia com selo; perguntas em acordeão; botão repetido a cada faixa; faixas alternando o fundo.

## 3. Construção

- **Antes de criar:** ler `4-conhecimento/referencias-design/padroes-sites-e-paginas/INDICE.md` e abrir **todas** as referências, seção por seção.
- **Ativar `/frontend-design`** (padrão em toda página ou site). Estrutura e regras de página de expert: skill `/pagina-expert` (container 1140 px dentro de 1920, primeira dobra completa até o botão, headline de no máximo 3 linhas, botão profissional com efeito, hero em duas versões desktop e mobile).
- **Identidade primeiro:** sem guia de identidade do cliente, chamar `/identidade`. Cor, fonte e tom vêm dele.
- **Página fiel à referência:** quando o Paulo pedir réplica, copiar o design exato e comparar lado a lado antes de mostrar.
- **Imagens de pessoas:** `/foto-ia`. Mockups: prompts de imagem.
- **Verificação:** print em 1920x960, 1366x680 e 500x800 antes de dizer que está pronta. Sem rolagem lateral no celular. Nunca palavra sozinha na última linha.
- **Todo site e página que a Vissia fizer entra no `INDICE.md`** ao terminar (inventário, prints, ESTRUTURA.md).

## Checklist de design

- [ ] Primeira dobra com promessa, imagem e botão sem rolar (desktop e celular)
- [ ] Faixas alternando, cada uma com um botão
- [ ] Prova perto de cada afirmação
- [ ] Pop-up testado: campos, envio, abertura do WhatsApp com a mensagem
- [ ] Botão flutuante de WhatsApp
- [ ] Carrega rápido no celular (imagens leves)
- [ ] Cores e fontes só da identidade do cliente
