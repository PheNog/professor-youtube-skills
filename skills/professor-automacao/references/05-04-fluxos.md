# 05-04 — Live "Como criar automações com I.A" (25/09/2026, 2h59)

Fonte: live 05-04, ouvida inteira ([00:00]–[179:29]). As telas só foram vistas até ~[70:00] (a thumbnail "NOIR JAZZ" usada no teste do vídeo); depois disso, só a fala. A nota `../../professor-youtube/references/aulas/05-04.md` usa outros minutos em alguns pontos (ex.: uso do Claude em [101:15] na nota, [113:13] aqui); valem os daqui.

Convenções: **"literal (tela)"** = lido no quadro; **"ditado"** = o que ele fala enquanto digita, juntado das linhas da transcrição (pode faltar palavra). Nada aqui foi testado por nós.

---

## 0. Ambiente: Hermes + Claude, do zero (Windows novo)

Objetivo da live: "uma automação completa pra canal de música" e "um Niche Finder", do zero [01:09]–[01:18]. Documentário ficou para a live seguinte (05-05) "porque é um pouco demorado" — "mais ou menos uma semana que eu tô todo dia conversando" [01:22]–[01:29]; também porque usa o Dark Planner, que é pago [02:29].

Passos mostrados:
1. Baixar o app do Claude no site ("normal, não tem nenhum segredo") [05:29]–[05:39]. Escolheu o Claude porque "economiza muito mais"; tudo dá para fazer com o ChatGPT, mas "gasta muito mais" [05:59]–[06:20].
2. Baixar o **Hermes Agent** → "Download for Windows" [07:01]–[07:07]. Hermes é "gratuito. Ele é open source" [07:17]. Ele roda na máquina dele; pretende passar para uma VPS [07:29].
3. Na instalação, o Hermes oferece o **Nous Portal** ("vários modelos", ~300; uso grátis limitado e depois cobra). Não precisa: escolher rodar sem ele e conectar o Claude [20:22]–[22:45]. Se pediu cartão, foi o Nous Portal; desconectar e tirar o cartão, ou usar cartão temporário [57:57]–[60:37].
4. Conectar a **conta** do Claude (não a API): Settings → Providers/Accounts → "Anthropic" (opção de conta, não a de API key) [22:56]–[25:13], [83:16]–[83:56]. "Não precisa conectar a API do Claude. Pode conectar a conta direto" [23:18]. Abriu PowerShell, deu erro, mandou o erro ao Claude e seguiu a correção ("rodar pelo caminho completo") até receber o token [25:28]–[35:58]. Regra: deu erro, "printa e manda pra uma LLM" [26:12]–[26:30], [37:02]–[37:17]. Prompt de ajuda (ditado) [23:58]: "Quero conectar minha conta do Claude no Hermes. Me diga o passo a passo."
5. Modelos: Opus 5.5 no esforço **médio** para coisa complexa (programar, pesquisar, título); **high** só para análise gigante; Sonnet para conversa simples, gasta menos token [39:36]–[40:47]. Na live, só Opus 5.5 [40:43]. A tela mostra "Opus 5.5 · Med" no Hermes (quadro 000901).
6. Tema: pediu um tema escuro (ditado [40:59]): "Não gosto desse layout totalmente branco do Hermes, quero fazer um layout mais escuro…". O Hermes criou o tema "cozy-mocha" (literal (tela), quadro 000775: "Criei e ativei um tema escuro chamado cozy-mocha… Pra voltar ao tema padrão: `hermes config set display.skin default`"). Ctrl + zoom porque o texto vem pequeno [41:24].

Por que Hermes e não o Claude sozinho: "memória persistente", "vai criando skills" sozinho a partir da conversa e "vai aperfeiçoando, aprendendo com os erros" [07:59]–[08:57]; "Hermes, ele é feito para mexer no seu computador" [12:43]–[13:11]. Skills "são prompts", texto leve [22:14]–[22:21]. Memória pode crescer com arquivos e Obsidian [88:12]–[88:22].

## 1. Regra API × navegador (vale para todos os fluxos)

- "Sempre quando tiver como usar API, o ideal é usar API" — não usa o seu computador [19:33]–[19:39], [48:24]–[48:46], [49:51]–[50:05].
- Se a API é cara, "você pode fazer um bot para ele mexer no seu computador", em segundo plano; "é uma gambiarra" e "o meu lá está cheio de gambiarra" [50:05]–[50:27].
- Pelo computador consome o processamento da máquina, mas "são coisas simples" [19:18]–[19:31].
- Para qualquer serviço: pergunte ao agente "Como que eu configuro essa API? Tem algum custo? Quanto custa? Ah, não dá pra pagar isso? Então eu quero que você use o meu computador e faça" [98:27]–[98:39]. Ex.: API do Google Drive não tem custo [55:47]–[56:25].

## 2. Fluxo A — Bot que gera e baixa músicas no Mureka (pelo navegador)

**Gatilho:** pedido no chat do Hermes. **Saída:** MP3 na pasta `Canais/<canal>/músicas`.

Custos que ele mostrou [46:35]–[48:17], [19:54]:
- API oficial: o agente estimou "100 músicas pela API oficial do Mureka custa entre 3 dólares a 50"; no site da API, modelo 9.5 = **US$ 0,50 por música**; recarga mínima **US$ 30**. "Pela API fica muito caro… Tem que fazer gambiarra mesmo."
- Conta pelo site: promoção de **US$ 1 por 7 dias** (quadro 000871: "Try Premier $1 · 7 days"), 1.000 golds, "acho que dá pra fazer umas cem músicas", modelo 9.5 → "tô pagando aqui cinco reais pra fazer cem músicas" [47:49]–[48:08], [13:27]–[13:31].
- Testou o Flow Music do Google (conta Pro): funciona pelo Hermes, "mas acho a qualidade… bem ruim" [48:53]–[49:07].

Passo a passo (como ele fez):
1. Contexto primeiro, "como se fosse um funcionário" [43:33]–[43:58], [98:22]. Prompt (ditado) [43:58]–[45:10]:
   > Eu trabalho com canais darks de música. Geralmente esses vídeos têm entre 10 a 20 músicas por vídeo. A imagem do vídeo é a mesma da thumbnail. [Com] um efeito de movimento e com um espectro de áudio conforme a música toca. Quero que você me ajude a criar uma ferramenta para automatizar isso para mim. Mas vamos por partes. Primeiro quero criar um bot para baixar, para gerar e baixar músicas para mim no Mureka.
2. Pedir o caminho sem API (ditado) [49:12]–[49:44]:
   > Não quero usar a API. Quero que você crie um bot para gerar as músicas pelo navegador mesmo. Tenho uma conta com alguns créditos. Não faça nada ainda, só me diga se é possível.
   Resposta: dá, "com Python que controla o navegador", com "ritmo humano… pra não perder a conta" [50:33]–[50:54].
3. Dar o canal modelo (ele usou o canal do Samuca como se fosse dele) (ditado) [51:27]–[51:44]:
   > Esse é o meu canal de música. [link] Analise o estilo de música que eu uso nos meus vídeos. Também guarde essa informação pra você.
   O agente leu títulos, descrições e até as transcrições ("se fosse música com letra, ele já ia pegar o estilo de letra") e montou um "estilo de prompt" [52:52]–[53:37], [67:56]–[68:11].
   > Sim, o estilo de música do meu canal é esse estilo de jazz mesmo. Todas as músicas são instrumentais. Tendo isso em mente, você construa um bot para criar esse tipo de música. [53:41]–[54:06]
4. Pastas por canal (literal (tela) parcial, quadro 000829; ditado [54:12]–[54:51]):
   > Quero que você crie uma pasta no meu DESKTOP chamada CANAIS e crie subpastas com os nomes dos meus canais. Por enquanto, meu único canal é esse mesmo. E quero que tudo que eu te peça sobre determinado canal seja salvo e organizado nessas pastas do canal.
   Resultado: `Canais/<canal>/músicas`, `thumbnails`, depois `vídeos` [55:22]–[55:45]. Pode ser no Drive com a API do Drive [55:47]–[56:25].
5. Gerar (literal (tela), quadro 000841):
   > Agora quero que você crie uma música considerando o estilo de música do meu canal analisado de forma automática e baixe e coloque na pasta MÚSICAS nesse canal
   O agente escreveu `mureka_bot.py` (literal (tela)): "Mureka Bot — gera músicas instrumentais no mureka.ai pelo navegador e baixa os MP3s. Uso: `python mureka_bot.py --canal "Toms Jazz Lounge" --quantidade 1`; `python mureka_bot.py --login` # só abre o navegador para você fazer login. O bot usa um perfil de navegador próprio (pasta `.\perfil-navegador`). Na primeira vez, faça login no Mureka na janela que abrir — a sessão fica salva." O código usa Playwright (`page.get_by_text("Custom")`, `page.get_by_role("switch")` para o instrumental) (quadro 000901).
6. Login: o bot parou "esperando você fazer o login no Mureka" [60:48]; ele logou com Google (literal (tela): "Já estou logado no Mureka e com o google aberto") [61:27].
7. O agente submeteu a geração ("feed …, V9.5, queue position 170"), descobriu que o Mureka devolve caminhos `mp3_url` relativos e reescreveu a captura (quadro 000901). Gerou e baixou 2 músicas na pasta [64:20]–[66:26]. Pode ficar minimizado/em segundo plano [58:27]–[58:33], [63:33].
8. "Agora eu quero que você faça 10" — e você vai fazer outra coisa [66:44]–[66:52].

Aprendizado do agente: "na primeira vez ele demora… se ele errar alguma coisa no caminho, ele vai anotar isso" [57:27]–[57:52], [66:06].

## 3. Fluxo B — Montar o vídeo de música (substituiu o CapCut "em uma hora")

**Entrada:** thumbnail (feita por fora) + músicas da pasta. **Saída:** MP4 em `Canais/<canal>/vídeos`.

Thumbnail e título ficam com você: "faz por fora mesmo… pelo Google Flow… ou pelo ChatGPT"; "essa parte precisa muito da gente mesmo fazendo" [42:25]–[43:13]; "não dá para automatizar 100%… precisa da visão ali humana" [69:56]–[70:13]. Para o teste, usou uma thumbnail do canal modelo ("NOIR JAZZ", quadro 001123) [67:12]–[69:50].

1. Prompt (ditado) [70:24]–[71:10]:
   > Agora quero fazer um bot para criar vídeos automatizados de música para mim. Quero que teste com essa imagem que estou te mandando. Quero que seja um vídeo com as duas músicas que já tem na pasta do canal, com a imagem que eu mandei e um waveform.
2. O agente já fez com espectro e movimento de tela porque isso tinha sido dito antes [79:56]–[80:04]. Primeiro render: 2,98 GB; ele perguntou por quê; o agente mudou o bitrate e ficou 296 MB [84:56]–[85:55].
3. Conferir que virou skill (ditado) [86:05]: "Você está guardando as coisas que você está aprendendo em skills?" → "Salvei duas skills": puxar música no Mureka e fazer o vídeo [86:26]–[86:35].
4. Página de exemplos (o "workflow que eu faço sempre") (ditado) [86:56]–[87:26]:
   > Quero que você gere uma página com 10 exemplos de waveforms diferentes.
   > Quero que transforme isso de gerar páginas de exemplo como uma skill.
   Depois escolhe um ("quero que sempre use esse") ou deixa a página para escolher a cada vídeo [88:25]–[88:46]. Saíram exemplos animados; o agente pôs o waveform na posição que viu nos vídeos do canal modelo sem ele pedir [92:25]–[93:14]. Escolheu um que mostra a minutagem de cada música (defeito: não se mexe com a música) [93:15]–[93:25], [96:51]–[97:23]. O vídeo saiu com fade in e vinheta [97:30]–[97:32].
5. Versão com várias imagens (só para ensinar; canal de música dele usa uma imagem só) [97:42]–[103:50]:
   > Baixe uma thumbnail aleatória desse canal. / Baixe 10 thumbnails aleatórias desse canal e salve todas na pasta imagens. [98:05]–[98:55]
   ("obviamente você não vai sair baixando… thumbnail de uma pessoa… é só pra simular"; no real, gerar numa IA de imagem [98:57], [100:42]–[100:49].)
   > Agora quero fazer o processo inteiro. Quero que você gere e baixe duas músicas novas do Mureka. Também utilize as duas músicas já existentes na pasta do canal, de forma totalmente aleatória, sempre mudando a ordem. Porém, dessa vez, quero que você use as 10 imagens presentes na pasta imagens, revezando entre elas durante o vídeo. Quero que cada imagem dure de 5 segundos a 10 segundos na tela. Também quero que o espectro de áudio sempre fique embaixo do texto da imagem. Ou seja, se trocar de imagem, o espectro muda de lugar, sempre ficando embaixo do texto da imagem. Menos quando não tiver texto. [101:50]–[103:43]
   Recomendação dele: "metade música que já tem, metade música nova… totalmente aleatória, muda totalmente a ordem" [102:13]–[102:31].
6. Saiu uma prévia (ele não queria: "pode falar: não quero que gere prévia nunca") e depois o vídeo de 2 min; render na máquina, 55% com 3 min faltando [115:11]–[117:48]. Opinião dele: "fica melhor do que se eu fosse fazer manualmente", com transição e o waveform sempre sob o texto [116:24]–[116:42]; "ficou melhor que o meu original" [117:19].
7. Condensar numa skill (ditado) [118:01]–[119:51]:
   > Perfeito, ficou muito bom o vídeo. Quero que você condense tudo isso em uma skill de montagem completa de um vídeo de música. Sempre que eu te pedir para gerar um vídeo para mim, eu vou te enviar a thumbnail, vou te dar a porcentagem que quero de músicas novas que você precisa gerar no Mureka e a porcentagem de músicas reutilizadas.
   Mais: a duração (ele pôs 1 hora) ou a quantidade de músicas ("dez músicas" ou "o suficiente pra dar uma hora") [119:33]–[119:51]. Ele elogia o agente: "parece que é bom mesmo elogiar" [117:59]–[119:30].
8. Uso diário (ditado) [123:41]–[124:04]:
   > Quero que você faça um vídeo de música com essa thumbnail. Quero que seja 40% música nova, 60% música antiga.
   "E vai sair do computador… e ele já vai fazer o vídeo sozinho." Tempo para montar tudo: "uma hora"; "substituímos aqui o CapCut de… quase 100 reais por mês" [124:47]–[125:03].

Sugestão não executada — editor próprio [99:50]–[100:27]: "Quero que antes de renderizar o vídeo você me abra uma espécie de estúdio, onde vai ter todas as músicas que você montou pro vídeo, de uma forma que eu possa cortar, trocar as músicas, movimentar, diminuir os elementos na imagem, aumentar…"; dá para fazer legenda automática também.

## 4. Fluxo C — Postar (descrito, não mostrado)

[124:14]–[124:46]: abrir o navegador logado no canal; ensinar primeiro só a postar um vídeo pronto ("Não coloca todo o processo de uma vez. Quero que você aprenda a postar vídeos no meu canal"); depois "Quero que você faça tudo de uma vez: gera o vídeo, já posta no canal".
Nota: na 05-05 ele diz que não deixaria bot clicar no Studio (cliques sempre no mesmo lugar parecem robô) e prefere a API [92:56]–[93:24] (ver qa-lives.md).

Rodar fora do PC: na VPS fica 24 h; dá para ligar Telegram ou WhatsApp e mandar "Faz 3 vídeos para o meu canal de música" de qualquer lugar [132:49]–[133:46].

## 5. Fluxo D — Niche Finder (API do YouTube → página de cards)

**Gatilho:** pedido no chat. **Etapas:** busca pela API do YouTube → filtro de canal novo performando → página HTML com cards ranqueados. **Saída:** página local.

1. Prompt (ditado) [125:11]–[126:05]:
   > Você me ajudou a criar uma automação para produzir vídeos para meu canal de música. Porém, quero que você me ajude a encontrar novos nichos para eu explorar com meus canais de música. Quero criar uma ferramenta para encontrar canais validados e performando acima da média recentemente. Quero criar outro canal de jazz parecido com o meu canal que te mandei anteriormente.
2. Mudou para busca genérica (votação do chat) [126:29]–[128:16]. Prompt (ditado) [128:18]–[130:03]:
   > Quero que você me ajude a encontrar novos nichos. Quero criar uma ferramenta de Niche Finder que consiste basicamente em encontrar canais validados performando muito recentemente. Por exemplo, canais com poucos vídeos, poucos inscritos, criados recentemente, com o primeiro vídeo do canal postado recentemente e que esteja com uma média de visualizações alta recentemente — eu quero dizer menos de um mês. Quero que nessa ferramenta você faça a busca desses canais pela API do YouTube e depois me traga em uma página com cards de cada canal, e ranqueado do mais […]
3. Chave da API: o agente pediu; "Me faça o passo a passo para pegar a API do YouTube" [135:23]–[135:53]: login, criar projeto, gerar chave [136:36]–[136:53]. O agente "sempre fala pra não jogar no chat"; ele pôs a chave num .txt [138:35]–[138:53]. A API do YouTube "é de graça", com limite diário de consultas; alternativa: "via scrapper… pelo navegador" [139:17]–[139:33].
4. Primeiro resultado: shorts e longos separados; muita "bizarrice" na busca genérica; puxou canais de música porque sabia que ele trabalha com música [147:07]–[148:12]. Ex.: canal de música com 19 vídeos, 4 mil inscritos, menos de um mês [147:39]–[147:47]; 12 vídeos, duas semanas, 700 mil views "mas é praticamente tudo de um vídeo" [148:53].
5. Refinar com exemplo (ditado) [150:17]–[151:53]:
   > Você trouxe muito canal esquisito. Quero que você traga agora canais de documentário nesse estilo desse canal [link], porém em vários idiomas.
   "É sempre bom trabalhar com exemplo para ele entender" [150:34]. Não precisou dizer "só longos": o agente deduziu que documentário não é short [152:41]–[152:55].
6. Resultado: canal de 17 vídeos, 3 semanas, monetizado ("é só você levar pra outro país") [160:04]–[160:22]; canal de 12 dias monetizado [160:39]; canais russos e de história de comida ("história da batata", já existe no Brasil) [160:56]–[162:31]; rede "Kirtop" com o mesmo canal em vários idiomas [163:22]–[164:02]; canal espanhol com o mesmo título levado para a Alemanha [164:52]–[165:48]. Dá para pedir "quero que todos sejam monetizados" [163:04]. "Acho bem melhor que o NextLev também. Você pede do jeito que você quer" [164:37].
7. Pesquisa de títulos em vários idiomas (ditado) [167:28]–[168:22]:
   > Gostei desse canal. Quero criar um canal parecido. Mas antes, quero que você faça uma pesquisa só de canais parecidos com esse. Quero que você pesquise os títulos desse canal em vários idiomas: português, espanhol, inglês, alemão, francês etc. [Principais países.] Me traga esses canais na página para eu dar uma olhada.
   Serve para "descobrir idiomas que esse canal não foi ainda… França, por exemplo" [166:03]–[166:54]. Resultado: histórias de comida em vários idiomas (arroz, tomate, Pringles) — "muita coisa pra pegar referência de tema", modelar de vários canais do mesmo subnicho [178:05]–[179:29].
8. Pesquisa agendada (sugestão) [169:46]–[170:31]: "um bot… todo dia, às 6 horas da tarde, ele fazer uma pesquisa com base ali nos meus gostos… e me traga exemplos de canais" (também temas, títulos, thumbnails); você responde "esse daqui eu não gosto… isso daqui você pode trazer mais". "Você cria um funcionário pra você, só que tu é o chefe."

Mudança de opinião [168:52]–[169:35]: "No curso lá eu falei que eu não usava o Next Level… eu gostava de pesquisar na mão mesmo. Agora já não estou pesquisando mais na mão." Mas: "não dá para automatizar isso… você precisa ter o seu discernimento".

Região: pedir país dá força — "pega o canal da Alemanha, você leva pra Espanha… da Espanha… pro Brasil"; "quanto mais específico… melhor" [131:53]–[132:28].

## 6. Fluxo E — Painel dos canais (descrito; bot dele)

[171:22]–[172:49]: para o Hermes não ser "o ponto em comum de todos os meus canais", o bot entra pelos navegadores AdsPower ("OddsPower" na transcrição) e Dolphin, onde cada canal já está logado; abre o YouTube Studio de cada um, tira print do último vídeo, inscritos e receita, junta as vendas de ebook de cada canal e monta "uma página com todos os meus canais". Motivo: "não ter que ficar abrindo um canal por canal".

## 7. Outros agentes que ele citou

- Editar os próprios vídeos: manda a gravação, o agente corta silêncios e as partes em que ele errou e repetiu; "não fica 100% perfeito"; depois joga no CapCut e ele revisa [174:34]–[175:18]. Vai fazer isso com a própria live [176:58]–[177:10].
- Resumo de filme: assistir o filme inteiro "vai torrar os tokens"; melhor mandar o vídeo-modelo + o filme e pedir as mesmas cenas do modelo — "vale o teste" [172:57]–[174:05].
- Ensinar estilo de edição: "mandar print do que você quer", não o vídeo inteiro [175:54]–[176:14].
- Baixador de vídeo do YouTube próprio, em vez de sites [177:24]–[177:38].
- Vídeo com IA de vídeo: "conecta a API dessa IA no Hermes… você pode fazer com imagem, com vídeo baixado do YouTube… de banco de imagens" [144:53]–[145:23].
- Documentário com Dark Planner (o processo dele em 25/09) [106:53]–[107:29]: "O Hermes faz o roteiro… manda a narração pro Dark Planner. O Dark Planner gera as imagens… O Hermes vai lá e baixa os vídeos em banco de imagem… criam… minutagem de quando tem que ser imagem de IA, quando tem que ser banco de imagem. Depois… montam tudo num prompt e manda pro Dark Planner. E o Dark Planner edita o vídeo e exporta." Dark Planner gera as imagens por uma extensão no navegador [127:14]–[127:24].

## 8. Números da live

- Gasto de Claude para montar o bot de música: 5% do limite de 5 h no plano de R$ 500 (5× o de R$ 100) → ~25% no de R$ 100; "pode fazer 4 bots desse a cada 5 horas"; montar vídeo gasta muito menos token do que programar [113:13]–[114:57].
- Canais dele: 15, ativos 10 [101:01]–[101:15]. Plano de R$ 500 porque programa muito; "se fosse só pra canal dark… o de 100 já daria" [101:31]–[101:46], [07:37]–[07:51].
- Programar vídeos: fez 10 de uma vez no canal "Gotham" como teste; nos outros, 5–6; 60 é demais [93:55]–[94:25].
- Vídeo feito quase todo pela IA (thumbnail, título — ele escolheu entre os sugeridos — e postagem): 1.200 views no dia seguinte, acima da média do canal [94:25]–[95:41].
- Mureka: US$ 1 ≈ 100 músicas (site) × US$ 0,50/música (API) [47:49]–[48:17].

## 9. Erros e cuidados que apareceram

- Instalação: erros diferentes por máquina (Windows zerado, Mac) → print + LLM [36:04]–[37:17].
- Nous Portal pede cartão → não precisa [57:57]–[60:37].
- Chave de API não vai no chat nem na tela ("não posso vazar minha API… senão vocês vão hackear meu e-mail") [136:48]–[138:53].
- Primeiro render pesado demais (2,98 GB) → pedir para otimizar [85:00]–[85:55].
- Busca genérica traz lixo ("umas nojeiras", canais indianos) → refinar com exemplo e idioma [147:23]–[150:34].
- Hermes mexe no computador: "pedir aqui para ele apagar as suas coisas, ele vai apagar" → usuário do Windows separado, máquina virtual ou máquina só para isso [120:24]–[122:49].
- Ensinar tudo de uma vez = "ficou uma bosta": ir passo por passo, testar cada passo, depois juntar [176:15]–[176:53].
