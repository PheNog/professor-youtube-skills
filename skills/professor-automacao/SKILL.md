---
name: professor-automacao
description: >-
  Responde o que o curso "Torne-se um Mago do YouTube" ensina sobre automação, agentes de IA, bot de música, Niche Finder e documentário automático (lives 05-04 e 05-05), com passo a passo, prompts e custos. Use ao pedir "como automatizo meu canal", "como ele faz documentário com IA", "quanto custa cada ferramenta" ou "me passa o prompt da live".
---

# Professor de automação — lives 05-04 e 05-05 do curso "Torne-se um Mago do YouTube"

> Os caminhos `scripts/`, `references/` e `../` partem da pasta desta skill. Rode os scripts pelo caminho completo e salve os resultados na pasta de trabalho da pessoa. No Mac e no Linux, use `python3`.

Esta skill repete o que o professor (canal Mago do Algoritmo) ensinou em duas lives do módulo 05:
- **05-04** — "Como criar automações com I.A" (25/09/2026, 2h59).
- **05-05** — "Como criar documentários com automação e agente de I.A." (02/10/2026, 3h25).

Citação: `05-04 [113:13]` = live 05-04, minuto 113:13 da live. Nada foi testado aqui. O que não é do curso está em "Opinião (não é do curso)".

## Quando usar
- A pessoa pergunta "o que o curso diz sobre automação / agente / Hermes / documentário com IA".
- Quer o passo a passo de um fluxo das lives (bot de música, Niche Finder, agente editor de documentário) ou um prompt literal.
- Quer os custos que o professor citou (Mureka, ElevenLabs, Minimax, Dark Planner, Claude).
- Quer a resposta de uma pergunta de aluno das lives (contas, AdSense, nichos, duração, contestação).

## Visão geral
- **Ferramenta central:** Hermes Agent (grátis, open source) com a **conta** do Claude como motor (não a API) `05-04 [07:17]`, `[10:07]–[10:21]`. Hermes tem memória persistente e "vai criando skills" a partir da conversa; mexe no computador `05-04 [07:59]–[08:57]`, `[12:43]–[13:11]`. Modelo: Opus 5.5 no esforço médio; Sonnet para conversa simples `05-04 [39:36]–[40:47]`.
- **Método (as duas lives):** entender o processo, dissecar em partes, ensinar uma parte por vez, testar, e só depois juntar numa skill que faz tudo com um prompt. "Você precisa entender o processo, porque entendendo o processo… você consegue automatizar qualquer coisa" `05-04 [45:57]`; "Vai fazendo parte por parte… depois você fala: agora faz tudo de uma vez" `05-04 [176:15]–[176:53]`; "se você conseguir explicar todos os processos… ela vai fazer" `05-05 [65:41]–[66:27]`.
- **Fale com o agente como com um funcionário:** explique quem você é, o que faz e o que quer; pergunte o que não sabe ("tem API? quanto custa?") `05-04 [43:33]–[43:58]`, `[98:22]–[98:39]`.
- **API × navegador:** havendo API barata, use API (não ocupa seu PC); se for cara, bot no navegador em segundo plano — "uma gambiarra" `05-04 [48:24]–[50:27]`.
- **Embalagem é humana:** título e thumbnail "precisa muito da gente mesmo fazendo" `05-04 [42:58]–[43:13]`; "é o que tu mais vai dedicar seu tempo" `05-05 [151:25]–[151:32]`.
- **Risco de IA no YouTube:** "o problema não é automação, o problema é vídeo sem valor, é vídeo apelativo" `05-04 [145:39]–[146:43]`; "todos os vídeos são exatamente a mesma coisa" é o maior problema `05-05 [61:25]–[62:07]`.
- **Mudança de opinião dele:** no curso dizia não usar ferramenta de nicho; "agora já não estou pesquisando mais na mão" `05-04 [168:52]–[169:01]`.

## Fluxos
Detalhe completo, com todos os prompts e minutos: `references/05-04-fluxos.md` e `references/05-05-documentario.md`.

### F0 — Montar o agente (Windows novo) — `05-04 [05:29]–[41:58]`
1. Instalar o app do Claude e o Hermes Agent ("Download for Windows").
2. Recusar o Nous Portal (pago depois de um uso grátis; ~300 modelos). Se pediu cartão, tirar `[20:22]–[22:45]`, `[57:57]–[60:37]`.
3. Conectar a conta do Claude: Settings → Providers/Accounts → Anthropic (conta, não API key). Erros na instalação: print → mandar ao Claude/ChatGPT e seguir `[22:56]–[37:17]`.
4. Escolher Opus 5.5 (médio). Pedir tema escuro (o agente criou o tema "cozy-mocha"; quadro 000775). Ctrl + zoom.
5. Dica: usuário do Windows separado, VM ou máquina só para os canais — o Hermes apaga o que você mandar `[120:24]–[122:49]`.

### F1 — Bot que gera e baixa músicas no Mureka — `05-04 [42:04]–[66:56]`
- **Gatilho:** pedido no chat. **Saída:** MP3 em `Canais/<canal>/músicas`.
1. Contexto: "trabalho com canais darks de música… 10 a 20 músicas por vídeo… a imagem do vídeo é a mesma da thumbnail… vamos por partes".
2. Pedir sem API, pelo navegador; "não faça nada ainda, só me diga se é possível". Resposta: Python controlando o navegador, com "ritmo humano… pra não perder a conta" `[49:12]–[50:54]`.
3. Mandar o link do canal modelo para o agente analisar títulos, descrições e transcrições e montar o estilo de prompt `[51:27]–[53:37]`.
4. Criar `Desktop/Canais/<canal>/` e mandar salvar tudo por canal `[54:12]–[55:45]`.
5. "Crie uma música… e baixe e coloque na pasta MÚSICAS" → o agente escreveu `mureka_bot.py` (Playwright, perfil de navegador próprio, `--canal`, `--quantidade`, `--login`) (quadros 000841, 000901).
6. Fazer login no Mureka quando o bot pedir; o bot gera e baixa (2 músicas no teste) `[60:48]–[66:26]`. Depois: "agora quero que você faça 10".
- **Custo:** site em promoção US$ 1 (7 dias) ≈ 100 músicas no modelo 9.5; API US$ 0,50/música, recarga mínima US$ 30 `[46:35]–[48:17]`, `[19:54]`.

### F2 — Montar o vídeo de música e virar skill — `05-04 [67:04]–[125:03]`
- **Entrada:** thumbnail (feita por fora, no Flow ou ChatGPT) + % de músicas novas/reaproveitadas + duração ou nº de músicas. **Saída:** MP4 na pasta do canal.
1. "Quero fazer um bot para criar vídeos automatizados de música… com as duas músicas que já tem na pasta… com a imagem que eu mandei e um waveform" `[70:24]–[71:10]`.
2. 1º render com 2,98 GB → o agente ajustou o bitrate e ficou 296 MB `[84:56]–[85:55]`.
3. Conferir as skills salvas (saíram duas: Mureka e vídeo) `[86:05]–[86:35]`.
4. "Gere uma página com 10 exemplos de waveforms diferentes" e "transforme isso de gerar páginas de exemplo como uma skill"; escolher um `[86:56]–[93:25]`. O vídeo saiu com fade in e vinheta `[97:30]`.
5. Variante com 10 imagens alternando a cada 5–10 s e espectro sempre embaixo do texto da imagem `[101:50]–[103:43]`.
6. "Condense tudo isso em uma skill de montagem completa de um vídeo de música" `[118:01]–[119:51]`.
7. Uso: "Faça um vídeo de música com essa thumbnail. 40% música nova, 60% música antiga" — e sai do computador `[123:41]–[124:04]`.
- **Regra dele:** metade música nova, metade reaproveitada, ordem aleatória `[102:13]–[102:31]`. Tempo de montagem: ~1 h; "substituímos aqui o CapCut" `[124:47]–[125:03]`.
- **Postar (descrito, não mostrado):** navegador logado no canal; ensinar primeiro a postar um vídeo pronto, depois "gera o vídeo, já posta no canal" `[124:14]–[124:46]`. Contraponto da 05-05: não deixaria bot clicar no Studio; métricas pela API `05-05 [92:56]–[93:24]`.

### F3 — Niche Finder — `05-04 [125:09]–[179:29]`, `05-05 [04:59]–[30:33]`
- **Gatilho:** pedido no chat. **Etapas:** busca → filtro "canal novo muito acima da média" → página HTML de cards ranqueados. **Saída:** página local.
1. Pedido: "encontrar canais validados performando muito recentemente… poucos vídeos, poucos inscritos… primeiro vídeo postado recentemente… média de visualizações alta… menos de um mês… pela API do YouTube… página com cards… ranqueado" `05-04 [128:18]–[130:03]`.
2. API do YouTube: grátis, com cota diária; o agente dá o passo a passo; a chave vai num `.txt`, nunca no chat `05-04 [135:53]–[139:33]`.
3. Busca genérica traz lixo → refinar com um canal de exemplo e idiomas: "traga canais de documentário nesse estilo desse canal, porém em vários idiomas" `05-04 [150:17]–[151:53]`.
4. Achou um bom → "pesquise os títulos desse canal em vários idiomas (PT, ES, EN, DE, FR…)" para ver onde o tema ainda não chegou `05-04 [166:03]–[168:22]`.
5. Na 05-05: "primeiro vídeo do canal postado há 1 semana ou menos e… performando mt acima da media", só PT-BR, FR, DE, EN, ES. O agente fez `semana_idiomas.py`: scraping de youtube.com/results ("esta semana", por views, zero cota) + API só para canais/vídeos; "acima da média" = mediana de views/dia da coorte da mesma semana, por formato (quadros 000019, 000241).
- **Exemplos achados:** 17 vídeos, 3 semanas, monetizado; 12 dias, monetizado; mesmo título levado da Espanha para a Alemanha `05-04 [160:04]–[165:48]`.
- **Pesquisa agendada (sugestão):** todo dia às 18 h, pelos gostos ensinados; você corrige "isso não, isso mais" `05-04 [169:46]–[170:31]`.
- **Limite:** "não dá para automatizar isso… você precisa ter o seu discernimento" `05-04 [169:17]–[169:35]`.

### F4 — Agente editor de documentário (Cadeia de Comando) — `05-05 [40:40]–[134:25]`
- **Gatilho:** "faz o vídeo" com título (depois de treinado). **Saída:** MP4 + pasta com roteiro, narração, mídias e fontes.
1. Escolher um estilo clonável e um tema que combine com o seu país (guerra "não combina tão bem com o Brasil") `[30:49]–[40:37]`. Ele recomenda criar estética própria, não copiar `[42:35]–[42:49]`.
2. "Analise o estilo de edição do meu canal, disseque todos os elementos… parte por parte" + link; o agente baixa com yt-dlp e analisa `[40:59]–[45:05]`.
3. Dizer as fontes de mídia: IA (Dark Planner → Google Flow), banco (Pexels/Pixabay, API grátis), YouTube (yt-dlp), fotos do Google, motion graphics no Remotion em ≥ 20% `[50:32]–[55:10]`.
4. Mandar prints de cada recurso (polaroid na mesa, ficha com foto à esquerda e dados à direita, cidade e ano no canto) + "use a sua criatividade… seguindo essa estética"; "não faça nada ainda, só guarde" `[55:28]–[58:43]`.
5. "Analise a estrutura e estilo de roteiro desse canal" `[62:22]`.
6. Regra de variedade: estética fixa, nenhum vídeo idêntico `[60:59]–[62:07]`.
7. Produção (mostrada parte por parte): roteiro → mapa de mídia por bloco (o Claude decide e confere imagem × fala) → narração → baixar banco, fotos reais e YouTube (o agente troca o que não serve) → gerar IA → montar e renderizar `[68:43]–[131:57]`.
8. Fixar: intro "bem animada, bem dinâmica" (~40% motion), resto mais simples (10–20%) `[121:32]–[122:02]`, `[133:28]–[134:11]`.
9. Voz fixa do canal (ElevenLabs, "voz do Nassif… guarde isso") `[138:51]–[149:49]`.
10. Prompt único com o título → vídeo de 5 min em 27 min, só mídia real, custo extra só a voz `[151:40]–[153:13]`, `[189:27]`, `[195:41]–[195:53]`.
11. Revisar e corrigir só a parte (música alta, efeitos) `[194:26]–[195:41]`.

### F5 — Painel dos canais (bot dele, descrito) — `05-04 [171:22]–[172:49]`
Abre o YouTube Studio de cada canal pelos navegadores AdsPower e Dolphin (para o Hermes não ser o elo entre os canais), tira print do último vídeo, inscritos e receita, junta as vendas de ebook e monta uma página só.

### F6 — Outros agentes citados
- Cortar silêncios e erros das gravações dele e mandar ao CapCut para revisão `05-04 [174:36]–[175:18]`.
- Resumo de filme: mandar o vídeo-modelo + o filme, não "assistir o filme" `05-04 [172:57]–[174:05]`.
- Mangá → vídeo em parallax com camadas e efeitos; ideia de canal de mangá sem anime ("eu sou a demanda disso") `05-05 [178:30]–[183:36]`.
- Documentário com Dark Planner (o fluxo dele em 25/09): Hermes faz roteiro e minutagem de mídia, Dark Planner narra, gera imagens, edita e exporta `05-04 [106:53]–[107:29]`.

## Prompts
Literais da tela ou ditados na live (lista completa nas referências). Troque os colchetes.

- Contexto inicial (05-04 [43:58]–[45:10]): "Eu trabalho com canais darks de música. Geralmente esses vídeos têm entre 10 a 20 músicas por vídeo. A imagem do vídeo é a mesma da thumbnail. […] Quero que você me ajude a criar uma ferramenta para automatizar isso para mim. Mas vamos por partes. Primeiro quero criar um bot para baixar, para gerar e baixar músicas para mim no Mureka."
- Sem API (05-04 [49:12]–[49:44]): "Não quero usar a API. Quero que você crie um bot para gerar as músicas pelo navegador mesmo. Tenho uma conta com alguns créditos. Não faça nada ainda, só me diga se é possível."
- Pastas (tela, 05-04 quadro 000829): "Quero que você crie uma pasta no meu DESKTOP chamada CANAIS e crie subpastas com os nomes dos meus canais […] tudo que eu te peça sobre determinado canal seja salvo e organizado nessas pastas do canal."
- Gerar música (tela, 05-04 quadro 000841): "Agora quero que você crie uma música considerando o estilo de música do meu canal analisado de forma automática e baixe e coloque na pasta MÚSICAS nesse canal"
- Página de exemplos (05-04 [86:56]–[87:26]): "Quero que você gere uma página com 10 exemplos de waveforms diferentes." / "Quero que transforme isso de gerar páginas de exemplo como uma skill."
- Skill completa (05-04 [118:01]–[118:56]): "Quero que você condense tudo isso em uma skill de montagem completa de um vídeo de música. Sempre que eu te pedir para gerar um vídeo para mim, eu vou te enviar a thumbnail, vou te dar a porcentagem que quero de músicas novas que você precisa gerar no Mureka e a porcentagem de músicas reutilizadas."
- Títulos em vários idiomas (05-04 [167:28]–[168:22]): "Gostei desse canal. Quero criar um canal parecido. Mas antes, quero que você faça uma pesquisa só de canais parecidos com esse. Quero que você pesquise os títulos desse canal em vários idiomas: português, espanhol, inglês, alemão, francês etc. Me traga esses canais na página para eu dar uma olhada."
- Niche Finder semanal (tela, 05-05 quadro 000241): "quero q vc use a skill de niche finder pra encontrar pra mim canais performando bem nos idiomas PT-BR, FRANCES, ALEMAO, INGLES E ESPANHOL e quero que seja com o primeiro video do canal postado há 1 semana ou menos e com o canal ja performando mt acima da media"
- Agente editor (tela, 05-05 quadro 000685): "Quero criar um agente editor de vídeo para o meu canal, para automatizar a edição do meu canal, pra isso quero que você analise o estilo de edição do meu canal, disseque todos os elementos e o estilo em que os vídeos são editados parte por parte e me traga o que você entendeu da edição do meu canal"
- Mapa de mídia (05-05 [70:42]–[71:25]): "Agora quero que você crie aquele documento onde você decide em que momento deve usar cada fonte de mídia. Por exemplo: imagem gerada por IA, imagem de banco, vídeo de banco, vídeo buscado do YouTube, imagem buscada do Google etc."
- Narração sem API (05-05 [86:20]–[86:31]): "Eu sei que não dá para gerar o áudio pela API. Eu quero automatizar esse processo pelo meu computador mesmo. Você gera pelo meu PC. O Dark Planner está aberto."
- Prompt único (05-05 [151:40]–[153:13]): "[título] Você já conhece toda a estrutura de criação de roteiro e edição de vídeo do meu canal. Agora quero que você faça um vídeo inteiro sobre esse tema acima. Dessa vez, não quero que gere vídeo nem imagem com IA. Você vai só usar imagem e vídeo de banco e do YouTube. Quero uma introdução assim como a que você fez anteriormente e depois quero a continuação do vídeo. Quero que o vídeo inteiro tenha uma duração de cinco minutos. O resto do vídeo não precisa ter tanto motion graphic e tanta edição quanto na introdução. Pode ser mais simples. Guarde isso para os próximos vídeos também."

## Ferramentas e custos
| Ferramenta | Para quê | Custo citado | Fonte |
|---|---|---|---|
| Hermes Agent | agente com memória e skills, mexe no PC | grátis | 05-04 [07:17] |
| Claude (conta) | motor do Hermes | R$ 100/mês basta para canal dark; ele paga R$ 500. Bot de música = 5% do limite de 5 h no de R$ 500 (~25% no de R$ 100) | 05-04 [07:37]–[07:51], [113:13]–[114:57] |
| ChatGPT/Codex | alternativa ao Claude | "gasta muito mais" | 05-04 [06:11]–[06:20] |
| Mureka | músicas (pelo navegador) | site US$ 1 ≈ 100 músicas; API US$ 0,50/música, mín. US$ 30 | 05-04 [46:35]–[48:17] |
| API YouTube Data | Niche Finder | grátis, cota diária | 05-04 [139:17]–[139:23] |
| yt-dlp | baixar vídeo/áudio do YouTube | grátis | 05-05 [44:29]–[46:29] |
| Pexels / Pixabay | banco de imagem e vídeo | API grátis | 05-05 [47:49]–[48:02] |
| API de imagens do Google | fotos reais | "é de graça" | 05-05 [97:24]–[97:34] |
| Remotion | motion graphics | — | 05-05 [51:35]–[51:52], [69:57]–[70:10] |
| ElevenLabs | voz (V4 "o melhor") | US$ 6 ≈ 2 vídeos de 20 min ≈ R$ 15/vídeo | 05-05 [15:58]–[16:14], [201:27]–[201:53] |
| Minimax | voz/clonagem | US$ 5 = 100 mil créditos ≈ 100 min ≈ R$ 4–5/vídeo de 20 min | 05-05 [17:59]–[18:44] |
| Dark Planner | narração ilimitada, Flow em lote, HeyGen, Niche Finder | R$ 100/mês; "recomendo, por enquanto" | 05-05 [10:29], [202:27]–[202:42] |
| Google Flow | imagem/vídeo de IA; thumbnail | conta revendida ~R$ 14–15 (opinião do professor) | 05-05 [198:27]–[199:27] |
| HeyGen | lip sync de avatar | não paga; não sabe o preço | 05-05 [08:22]–[10:13] |
| CapCut | substituído na música | "quase 100"/"R$ 80" por mês | 05-04 [124:54], 05-05 [86:40] |

Custo por vídeo que ele mediu: documentário de 5 min sem IA generativa = só a voz (Claude é mensal) `05-05 [195:41]–[197:27]`. Render não gasta crédito de IA `05-05 [85:04]–[85:28]`.

**Automático × manual (como ele faz):**
- Automático: gerar e baixar música, montar vídeo de música, roteiro, mapa de mídia, narração (até pelo navegador), busca e download de mídia, motion graphics, render, descrição, pesquisa de nicho, painel de canais.
- Manual ou com aprovação dele: título (escolhe entre sugestões), thumbnail, escolha do nicho ("discernimento"), revisão do vídeo pronto, login nas contas.

**Volume dele:** 15 canais, 10 ativos `05-04 [101:01]–[101:09]`. Programa 5–6 vídeos por canal de uma vez; 10 foi teste; 60 é demais `05-04 [93:55]–[94:25]`. O vídeo de música feito quase todo pela IA ficou acima da média do canal (1.200 views no dia seguinte) `05-04 [94:25]–[95:41]`.

## Perguntas e respostas da live
As 70+ respostas estão em `references/qa-lives.md`. As que mais ensinam:
- Duração: documentário com roteiro, 20–40 min; música, 1 h ou mais; menos de 8 min "não compensa"; 11 min "diminui muito o RPM" `05-05 [80:49]–[84:51]`.
- Demanda: "Não é que você precisa modelar canal recente, você precisa fazer um documentário de um… tema que tem demanda"; canal recente performando é o melhor indício `05-05 [169:44]–[170:52]`.
- AdSense: 3–4 canais no mesmo; AdSense com canal desmonetizado tem "chance alta" de contaminar o novo `05-05 [99:40]–[99:50]`, `[110:07]–[110:40]`.
- Contas: Gmail novo, aquecer; antigo, criar e postar; ele cria um e-mail por semana `05-05 [138:01]–[141:48]`.
- Mineração sem risco: pesquisa num navegador sem conta logada `05-05 [122:58]–[123:23]`.
- Contestação: mostrar o processo e o agente que você treinou, não "mando o título e ele faz" `05-05 [63:11]–[64:53]`.
- Vídeo de terceiros: pode se adiciona algo; repostar sem adicionar, não `05-05 [46:34]–[47:10]`.
- Shorts no canal de música: não ("não existe público de shorts de música") `05-05 [113:24]–[114:45]`.
- Oscilação: 10 mil → 4 mil num dia é normal; o YouTube testa em ondas `05-05 [149:34]–[154:16]`.
- Reset: só canal monetizado ou com público; trocando idioma, apagar e esperar 7–10 dias `05-04 [157:05]–[158:56]`.

## Erros comuns
- Pedir tudo de uma vez ("edita o vídeo completo aí pra mim") → "ficou uma bosta"; ensinar passo por passo `05-04 [176:15]–[176:53]`.
- Mandar só o link do canal de referência → entende "não perfeito"; mande prints e explique cada detalhe `05-05 [59:03]–[59:27]`.
- Todos os vídeos iguais → o principal problema do YouTube com canal de IA `05-05 [61:25]–[62:07]`.
- Colar chave de API no chat ou mostrar na tela → ele vazou as do Pexels e do Dark Planner ao vivo e trocou `05-04 [136:48]–[138:53]`, `05-05 [139:28]–[143:55]`.
- Achar que toda ferramenta tem API → o TTS do Dark Planner não tem; automatizar pelo PC, com o app aberto `05-05 [85:59]–[86:31]`, `[94:44]–[95:15]`.
- Busca genérica no Niche Finder → lixo; dar exemplo, idioma e formato `05-04 [147:23]–[150:34]`.
- Deixar o Hermes no seu usuário do dia a dia → ele apaga o que você mandar; separe usuário ou máquina `05-04 [121:20]–[121:33]`.
- Não revisar → música alta demais; aluno apontou Curitiba "no Rio Grande do Sul" no roteiro `05-05 [194:26]`, `[195:57]`.
- Primeiro render pesado (2,98 GB) → pedir otimização `05-04 [85:00]–[85:55]`.
- Pagar API de download do YouTube ou site cheio de anúncio → yt-dlp `05-05 [44:41]–[45:17]`.

## Opinião (não é do curso)
- Os números de custo e tempo são de uma pessoa, em duas lives, com contas dele e preços de set/out 2026; ele mesmo diz que "tudo fica obsoleto muito rápido" `05-04 [77:22]`. Confirme antes de usar.
- Há tensão entre as duas lives: na 05-04 ele usa bot que abre o Studio de todos os canais (por AdsPower/Dolphin); na 05-05 diz que não deixaria bot clicar no Studio. Ele não explica a diferença.
- O vídeo de 5 min foi mostrado, não publicado; não há dado de retenção dele. O roteiro teve erro factual que passou.
- A conta do Google Flow revendida (GGMax/GGDark) é indicação do professor; pode violar termos do Google — não é recomendação.

## Fontes
- As duas lives, vistas inteiras: 05-04 ([00:00]–[179:29]) e 05-05 ([00:00]–[205:18]).
- Notas: `../professor-youtube/references/aulas/05-04.md` e `05-05.md`. Os minutos da nota 05-04 diferem um pouco dos daqui; valem os daqui.
- **Lacuna:** as telas da 05-04 só foram vistas até ~[70:00] e as da 05-05 até ~[58:00]. Depois disso (Niche Finder da 05-04, produção e resultado do documentário da 05-05) só há a fala.
- Detalhes: `references/05-04-fluxos.md`, `references/05-05-documentario.md`, `references/qa-lives.md`.
