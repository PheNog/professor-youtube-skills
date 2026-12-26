# 05-05 — Live "Como criar documentários com automação e agente de I.A." (02/10/2026, 3h25)

Fonte: live 05-05, ouvida inteira ([00:00]–[205:18]). As telas só foram vistas até ~[58:00] (prints de referência do canal Cadeia de Comando); depois disso, só a fala.

Convenções: **"literal (tela)"** = lido no quadro (960×540, às vezes parcial); **"ditado"** = fala juntada enquanto ele digita. Nada aqui foi testado por nós.

Ponto de partida: o Hermes é o da live 05-04 ("só sabe fazer vídeo de música… e o Niche Finder"), sem as skills do Hermes principal dele [04:40]–[04:59]. Motor: Claude Opus 5.5; ele usa também "uma skill de anti AI slop" no Hermes [76:57]–[77:09]. ChatGPT/Codex servem no lugar do Claude [53:52]–[54:02].

---

## 1. Achar o nicho e o estilo a clonar [03:27]–[40:37]

1. Niche Finder (skill da 05-04). Prompt literal (tela, quadro 000241):
   > quero q vc use a skill de niche finder pra encontrar pra mim canais performando bem nos idiomas PT-BR, FRANCES, ALEMAO, INGLES E ESPANHOL e quero que seja com o primeiro video do canal postado há 1 semana ou menos e com o canal ja performando mt acima da media
   Por que só esses idiomas: "quando foge muito… começa a vir uns conteúdos muito diferentes… indianos esquisitos" [05:10]–[05:34].
   O agente escreveu `semana_idiomas.py` (literal (tela), quadro 000019): "SEMANA x IDIOMAS — canais cujo 1º vídeo saiu há <= N dias (padrão 7) e já performam muito acima da média, em PT-BR, FR, DE, EN, ES. Busca: scraping do youtube.com/results (filtro 'esta semana', ordenado por views) -> zero quota. API só para channels / playlistItems / videos (~1 unidade por 50 itens). Uso: `python semana_idiomas.py [--dias 7] [--abrir]`". "Acima da média" = compara com a coorte de canais novos da mesma semana, por formato (longos/shorts), pela mediana de views/dia (quadro 000241). Rodou "a busca ampliada (2.400 buscas em 5 idiomas)".
   Resultado fraco nessa vez ("acho só bosta… teria que pedir mais") [29:29]–[30:33].
2. Niche Finder do Dark Planner, como apoio: "todo mundo [que] tem o Dark Planner vê os mesmos canais" — serve "pra estudar" [12:47]–[13:00].
3. Canais vistos e comentados: culinária com avatar falando (precisa HeyGen para lip sync — "no Dark Planner tem literalmente essa automação… você só conecta seu HeyGen") [08:22]–[11:13]; documentário do ovo ("workflow bem simples: gera a imagem, confere a imagem e anima") [23:21]–[24:01]; canais "100% editados com IA… estilo bem Claude, você bate o olho e sabe" [25:50]–[26:23]; vídeo de 5 dias com 1 milhão de views [29:05]; casos criminais com bodycam (precisa da gravação real; "processo bem diferente") [34:59]–[35:31]; geografia (Namíbia, Colorado) [36:29]–[39:23].
4. Escolha: **Cadeia de Comando** (dossiês de máfia/crime) — "tem vários estilos, ele usa imagem, vídeo, motion" [39:29]–[40:37]. Tema de guerra ele descartou para o Brasil: "não combina tão bem… não tem um público que assistiria" [30:49]–[31:40]. Na tela, a extensão do Dark Planner mostrava o vídeo de referência "O Mafioso que Morava no Brasil e Derrubou a Cosa Nostra | Tommaso Buscetta": 116K views, VPH 346, engajamento 2,68% (quadro 000643).
5. Aviso dele: "Não que vocês tem que copiar o estilo de edição dos outros… eu recomendo vocês não fazer isso… você tem muito mais chance… se for uma coisa única" [42:35]–[42:49]. Pode juntar referências de vários canais "num agente só" [42:57]–[43:09]; pode juntar a edição de um com o roteiro de outro [64:59]–[65:08].

## 2. Treinar o agente editor [40:40]–[62:15]

"Cada canal diferente… eu tenho um agente diferente" (shorts, documentário, culinária, vídeos do Mago) [43:17]–[43:41]. Método: referências → ele estuda → "de primeira não vai ficar exatamente do jeito que você quer… você vai lapidando até ele editar 100%" [43:57]–[44:15].

Prompts em ordem:
1. Literal (tela, quadro 000685), num chat novo com Opus 5.5 + link do canal:
   > Quero criar um agente editor de vídeo para o meu canal, para automatizar a edição do meu canal, pra isso quero que você analise o estilo de edição do meu canal, disseque todos os elementos e o estilo em que os vídeos são editados parte por parte e me traga o que você entendeu da edição do meu canal
   O agente instalou o **yt-dlp** para baixar e analisar os vídeos [44:29]–[45:05].
2. Fontes de mídia (ditado) [50:32]–[51:52]:
   > Quero que esse agente use o Dark Planner para gerar imagens e vídeos com IA no sistema do Dark Planner que gera pelo Google Flow. Também quero que ele use imagens e vídeos de banco de imagem do Pixabay e do Pexels; já configurei a API deles. Também quero que ele busque vídeos do YouTube. E também quero que ele faça Motion Graphics [infográficos] usando o Remotion, em pelo menos 20% do vídeo.
3. Fotos reais (ditado) [54:48]–[55:10], com print da referência:
   > Também quero que você busque imagens do Google. Como, por exemplo, quando estiver falando sobre uma pessoa específica, eu quero que busque a imagem dessa pessoa. Uma foto que apareça assim como essa referência.
4. Motion graphics por print (ditado) [56:09]–[57:59]:
   > [Os] motion graphics exemplos são esse: a imagem da referência [e] tem uma espécie de polaroid com a imagem buscada no Google.
   > Outro exemplo de infográfico da outra referência, que tem a imagem da pessoa na esquerda e as informações sobre ela na direita.
   > Outro exemplo é como essa terceira imagem de referência, que aparece o nome da cidade no canto quando fala da cidade. E também o ano.
   Prints na tela: foto sobre a mesa estilo polaroid; ficha "DOSSIÊ" com foto (quadro 000745); cartão "ESTRICNINA — Escondida sob as unhas durante dias" com carimbo "RELATO" (quadro 000643); tag "PALERMO · ANOS 1920" no canto sobre imagem sépia (quadro 000757).
5. (ditado) [58:17]–[58:29]:
   > Também quero que use a sua criatividade para criar motion graphics que façam sentido com o que está sendo explicado no roteiro. Mas seguindo essa estética das imagens de referência.
6. (ditado) [58:43]: "Não faça nada ainda, só guarde essas informações."
   Resposta lida por ele [59:36]–[59:48]: entendeu "mapas de rota, linha do tempo… contadores, recortes de jornal, sempre na mesma estética de papel envelhecido, sépia, dourado e detalhes em vermelho… salvei na memória".

Dissecação que o agente devolveu (literal (tela) parcial, quadro 000727; baixa resolução):
- "Corte seco ou dissolve curto (~0,5 s). Usa dip-to-black antes do logo e nas viradas de capítulo."
- "Movimento vem só do Ken Burns e da entrada dos cards e carimbos. Não há whooshes, glitches nem zooms agressivos."
- "Narração masculina grave, calma, com frases curtas e pausas dramáticas."
- Trilha jazz noir/crime (Kevin MacLeod "Night on the Docks", Pixabay "Mafioso"), com cortes, fades e ducking sob a voz; loudness em torno de −14 LUFS, variação ~3,4 LU, "mix bem comprimido e estável".
- O estilo mudou entre os dossiês (fundo preto liso → blur da própria foto; lower thirds → fitas de papel; entraram ilustrações de IA e stills de filme rotulados): "Antes de automatizar, você precisa decidir qual dos dois é o oficial."
- "O que vira o agente — quase 100% templatizável: logo, tag de capítulo, lower third, ficha (3 variantes), carimbo e end screen… fotos sobre a mesa com Ken Burns e grade sépia… legendas a partir do SRT da narração… mix com ducking."
- "A 'inteligência' do agente se resume a ler o roteiro e decidir, para cada frase, qual imagem usar, qual tipo de plano, qual tag de lugar e data e qual carimbo (RELATO, LENDA ou ILUSTRAÇÃO)." Guia salvo num arquivo `…EDICAO_ESTILO.md`.

Só o link × link + prints: "se só mandar o link… ele ainda vai conseguir entender bem, só que não perfeito… por isso… eu também tirei print e estou explicando" [59:03]–[59:27].

Regra de variedade [60:59]–[62:07]: estética e estrutura fixas ("o branding do canal"), mas "não é pra editar todos os vídeos idênticos… o problema que o YouTube tem com um canal que é feito com inteligência artificial é que todos os vídeos são exatamente a mesma coisa… treinar o agente de vocês pra isso".

7. Roteiro (ditado) [62:22]–[62:29]: "Analise a estrutura e estilo de roteiro desse canal." [link]

## 3. Produzir parte por parte (para entender) [68:43]–[131:57]

"Se eu já falar aqui pra ele, faz o vídeo, ele já vai fazer tudo. Mas eu vou mostrar parte por parte" [62:48]–[63:04]; "vocês não precisam fazer isso" [94:18]–[94:40].

**3.1 Roteiro.** (ditado) [68:43]–[68:58]: "Faz uma introdução de um roteiro de mil caracteres com base nesse estilo de roteiro." → "Guarda esse roteiro" [70:32]. Saiu a intro "Chicago, 14 de fevereiro de 1929…" (Al Capone).

**3.2 Mapa de mídia por bloco.** (ditado) [70:42]–[71:25]:
> Agora quero que você crie aquele documento onde você decide em que momento deve usar cada fonte de mídia. Por exemplo: imagem gerada por IA, imagem de banco, vídeo de banco, vídeo buscado do YouTube, imagem buscada do Google etc.
Primeiro veio só o total; ele pediu: "Ótimo, mas quero que você explique cada bloco do roteiro, o que vai usar" [75:11]. Totais da intro (~1 min): Remotion 40 s, imagem do Google 11 s, vídeo do YouTube 8 s, vídeo de IA (cortado), imagem de IA 5 s, imagem de banco 3 s [75:24]–[75:47]; antes, o agente tinha posto 52% de Remotion [74:47]. Exemplos de bloco: "Chicago, 14 de fevereiro de 1929" → filmagem real de Chicago nos anos 1920, do YouTube, com a tarja "Chicago…" no canto; "Numa garagem da Clark Street" → foto real do Google [75:59]–[76:35]. "É a inteligência do Claude que decide… ela mesma analisa… repassa com o roteiro e com as imagens para ver se está tudo batendo… está falando de coelho e está passando um peixe… ela vai mudar" [72:29]–[73:11]. Isso acontece "nos bastidores" [76:37]–[76:45]. "Não quero vídeo de IA nessa intro" — para não gastar crédito [77:22], [78:05]–[78:08].

**3.3 Conferir dependências.** (ditado) [78:33]–[78:45]: "Você tem tudo que você precisa para montar esse vídeo? Por exemplo, as APIs de banco de imagem etc." Resposta: imagens de IA pelo Dark Planner ok; Pexels ok; Pixabay sem chave → "não usa o Pixabay por enquanto, só o Pexels basta" (mas "conecta os dois… quanto mais banco de imagem… melhor fica"); YouTube parcial — "vídeo que tem violência pede verificação de idade"; instalar o Remotion [79:49]–[80:43]. O agente fez sozinho um teste do Remotion [82:59]–[83:05].

**3.4 Narração.** Opções: Dark Planner, Minimax, ElevenLabs ou narrar você mesmo e entregar o arquivo [83:44]–[83:57]. Automatizou no Dark Planner (ditado) [84:14]–[84:42]:
> Tô com o Dark Planner aberto. No Dark Planner existe o Text to Speech. Quero que você gere o áudio desse roteiro na voz do Alejandro Duran e me mande o áudio aqui.
Resposta: "Não consigo gerar esse áudio direto. A chave da API não dá acesso ao gerador de narração" [85:59]–[86:11], [104:13]. Ele: "Eu sei que não dá para gerar o áudio pela API. Eu quero automatizar esse processo pelo meu computador mesmo. Você gera pelo meu PC. O Dark Planner está aberto" [86:20]–[86:31]. Funcionou em segundo plano; "agora ele já aprendeu… nos próximos ele só vai fazer isso automático" [93:29]–[93:45]. Ferramenta sem API precisa estar aberta; com API, não (geração de imagem do Dark Planner tem API: Configurações → API) [94:44]–[95:15], [119:42]–[119:52].

**3.5 Pasta do canal.** Criada por causa da regra da 05-04: narração, roteiro, prompts (da narração) [95:22]–[95:52]; depois a pasta do vídeo com "fotos reais" etc. [161:09]–[161:15]. Tudo salvo por parte: refazer só o pedaço que não gostou, sem refazer o vídeo [67:01]–[67:29].

**3.6 Baixar mídia.** "Agora baixa todos os vídeos de banco de imagem que vão ser usados nesse vídeo" [94:06]–[94:16] → ex.: no trecho "não foi uma bala", buscou "bala, pistola"; baixou um contador [96:15]–[96:40]. "Baixa as fotos reais agora" [96:58] → foto do Al Capone, relatórios, recortes do Google (API do Google para imagens, "é de graça") [97:24]–[97:34], [104:28]–[105:22]. "Baixa as do YouTube agora" [105:55] → cinejornais da época; o agente julga e troca vídeo que não serve [108:25]–[108:43], [112:28]–[112:36]. A trilha ele mesmo escolheu [106:22]. "Agora gere as imagens com IA" [113:10] → geradas no Dark Planner/Google Flow sozinho [115:28]–[115:45].

**3.7 Montar.** "Agora faça o vídeo completo editado" [115:54]–[116:01]. Demora mais por causa dos motion graphics (40% na intro) [120:28]–[120:43]. Resultado (intro de ~1 min, voz do Dark Planner) [131:00]–[132:09]: "Chicago, 14 de fevereiro de 1929. Numa garagem da Clark Street, sete homens são colocados contra a parede… O que derrubou o gangster mais famoso da América não foi uma bala. Foi um livro de contabilidade esquecido numa casa de jogo. O nome dele era Alfonso Capone. Scarface." Opinião dele: "é até melhor do que feito na mão" [133:15].

**3.8 Fixar a regra da intro.** (ditado) [133:28]–[134:11]:
> Ótimo, a introdução ficou muito boa. Eu quero que todas as introduções de todos os meus vídeos desse canal sigam mais ou menos essa mesma estrutura, bem animada, bem dinâmica na introdução, mas o resto do vídeo eu quero que seja um pouco mais simples, com menos motion graphics.
Na fala: intro "40% de motion", o resto "10, 20%", porque fazer motion "demora muito" [121:32]–[122:02].

## 4. Trocar a voz para ElevenLabs [136:50]–[149:52]

1. (ditado) [138:51]–[138:58]: "Quero conectar a API do Eleven Labs aqui no Hermes. Como eu faço isso?" Resposta lida [139:28]–[139:42]: "O Hermes já vem com suporte ao ElevenLabs, só falta a chave que hoje está comentada no arquivo de configuração. Não cole a chave aqui no chat. Pegue a chave no site do ElevenLabs, abra profile → API keys."
2. Na busca da chave, vazou a chave do Pexels e a do Dark Planner na live; ele trocou as duas [142:28]–[143:55] ("toda live vaza alguma coisa diferente").
3. Escolher voz (ditado) [145:22]–[145:37]: "[Me traga] exemplo de uma voz de documentário sobre crime. Também não quero que seja uma voz genérica que todo mundo use." O agente gerou amostras da mesma frase; ele escolheu e fixou: "Quero usar sempre a voz do Nassif para esse canal. Guarde isso" [148:59]–[149:07] → "A partir de agora toda a narração do Cadeia de Comando sai na voz do Nassif" [149:40]–[149:49].
4. Clonar: ele procura vozes de narrador, clona e "muda um pouquinho elas, pra não ficar idêntica a voz da pessoa real" [161:43]–[161:58].

## 5. O vídeo inteiro com um prompt [149:58]–[194:21]

1. Título (ditado) [150:11]–[150:17]: "Me traga cinco sugestões de títulos para novos vídeos" (com base nos títulos do canal). Sugestões lidas [150:56]–[151:16]: "O chefão do cartel que mudou de rosto e se escondeu em São Paulo – Juan Carlos Abadía"; "O gangster mais procurado da América era informante do FBI"; "Ajudou os Estados Unidos a vencer a guerra de dentro da prisão". Escolheu a primeira. "Obviamente o título, principalmente o título e a thumbnail, é o que tu mais vai dedicar seu tempo" [151:25]–[151:32].
2. Prompt único (ditado) [151:40]–[153:13]:
   > [título] Você já conhece toda a estrutura de criação de roteiro e edição de vídeo do meu canal. Agora quero que você faça um vídeo inteiro sobre esse tema acima. Dessa vez, não quero que gere vídeo nem imagem com IA. Você vai só usar imagem e vídeo de banco e do YouTube. Quero uma introdução assim como a que você fez anteriormente e depois quero a continuação do vídeo. Quero que o vídeo inteiro tenha uma duração de cinco minutos. O resto do vídeo não precisa ter tanto motion graphic e tanta edição quanto na introdução. Pode ser mais simples. Guarde isso para os próximos vídeos também.
   Sem Dark Planner nenhum ("100% sem usar o Dark Planner") [137:06]–[137:15], [159:28]–[159:34].
3. O agente: criou a pasta do vídeo, gerou a narração, buscou fotos reais (até o mapa de Barueri/Alphaville), baixou banco de imagem e YouTube "da época", e "pega os créditos de tudo… ele até coloca aqui a fonte" [161:03]–[162:30], [166:37]–[166:44], [185:25]–[185:38]. Escreveu também a descrição do vídeo [197:38].
4. Tempo: **27 minutos** para o vídeo de 5 min [189:27]. Render ~70–75% com 3–4 min faltando [186:28]–[186:59]. "Tanto faz se ele está demorando, porque eu posso deixar ele fazendo… e fazer outra coisa" [172:53]–[173:07].
5. Roteiro que saiu (trechos) [189:38]–[194:21]: abre "Barueri, Grande São Paulo, 7 de agosto de 2007, 6 da manhã. Agentes da Polícia Federal cercam uma casa num condomínio de luxo em Aldeia da Serra. Lá dentro, o morador é rendido de cueca…"; revelação do nome no fim da intro ("O nome dele era Juan Carlos Ramírez Abadía. Chupeta."); CTA no meio: "Se você quer ver como esse disfarce terminou e outros dossiês como este, inscreva-se no Cadeia de Comando"; fecho: "O homem que operou o próprio rosto para escapar da lei terminou recebendo da própria lei um novo nome. Este foi o dossiê número 4 do Cadeia de Comando. Inscreva-se, porque o próximo dossiê já está sendo aberto."
6. Revisão dele [194:26]–[195:41]: música alta demais em relação à voz e trocaria os efeitos sonoros; "de resto ficou perfeito"; pediu "diminui a música". Um aluno apontou erro factual: o roteiro pôs Curitiba no Rio Grande do Sul [195:57]–[196:41] (ele não conferiu na live).
7. Pedir só o roteiro também funciona: "Agora faça o roteiro, apenas o roteiro, sem fazer o vídeo inteiro" [135:02]–[135:10]. Dá para pedir a faixa de efeitos separada e jogar num editor para ajuste fino [135:28]–[135:44].

## 6. Custos medidos nesta live

| Item | Número | Onde |
|---|---|---|
| Vídeo de 5 min (prompt único, sem IA generativa) | Custo extra só a voz do ElevenLabs; Claude é a mensalidade | [195:41]–[195:53], [197:07]–[197:27] |
| ElevenLabs gasto no vídeo | ele leu ~6 mil créditos, depois "3.500 × 4 = 14.000 créditos" | [199:46]–[200:23] |
| ElevenLabs, plano mais barato | US$ 6 ≈ 2 vídeos de 20 min ≈ **R$ 15 por vídeo** só de narração ("meio caro") | [201:27]–[201:53] |
| ElevenLabs, planos que ele citou | paga ~US$ 20; "tem um plano mais barato, de 10 dólares" (antes da conta do agente) | [138:38]–[138:48] |
| Minimax | 100 mil créditos = US$ 5 ≈ R$ 25 ≈ 100 mil caracteres ≈ 100 min → 6–7 vídeos de 20 min → **~R$ 4–5 por vídeo** | [17:59]–[18:44], [202:02] |
| Dark Planner | R$ 100/mês, narração "infinita", Google Flow embutido; "eu recomendo, por enquanto, para todo mundo" | [10:29], [202:27]–[202:42] |
| Voz grátis | "fica bem ruim" | [14:09], [202:18]–[202:23] |
| Conta Google Flow (para IA de imagem) | ~R$ 14–15 em GGMax/GGDark; bot ~R$ 10 (opinião do professor; não é recomendação) | [198:27]–[199:27] |
| Claude | gasta mais no 1º vídeo (explicar, baixar); depois reutiliza e gasta menos | [163:37]–[164:41] |
| Render | não gasta crédito de IA — é a sua máquina; o que gasta é a edição | [85:04]–[85:28] |

Teste sugerido de custo: ver o % do limite de 5 h antes e depois de renderizar um vídeo de teste ("se gastar 1%, 2%, tá de boa") [85:34]–[85:51].

## 7. Outros agentes e ideias mostrados

- Mangá → vídeo: manda o link do mangá; o agente baixa as páginas, recolore, separa camadas (fundo, personagem) e anima em parallax, com efeitos sonoros; "tá meio bugado… dando trabalho" [178:30]–[181:56]. Ideia de canal: mangá sem anime — "eu sei que existe demanda, porque eu sou a demanda disso" [183:04]–[183:36]. O mesmo processo dá documentário animado sem "cara de IA" [182:24]–[182:58].
- Amigo do Instagram com conteúdo 100% editado com IA, inclusive um joguinho feito pela IA para o vídeo [176:44]–[179:43].
- Canal novo criado num chat (aluno): o agente sugeriu nichos, fez imagem de perfil e thumbnail [74:16]–[74:36].
- Baixar 2 min do Goku falando para clonar a voz, sem link: o agente acha sozinho [111:18]–[111:39].
- Venda de ferramenta: "tem gente que… cobra 15 mil reais"; "ferramenta vai se tornar totalmente ultrapassada"; só faz sentido ferramenta para uso muito específico de empresa [87:13]–[88:11], [195:15]–[195:23].
