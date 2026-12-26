---
name: professor-capa
description: >-
  Modela a capa (thumbnail) de um vídeo que já deu certo: analisa a capa de referência, escreve os prompts, gera A e B quando houver gerador de imagem e confere com o checklist (aulas 03-03 e 04-03). Use ao pedir "faz a capa desse vídeo", "modela essa thumb", "minha capa está boa?" ou "quero duas opções de capa".
---

# Professor Capa: modelar thumbnails com IA (curso "Torne-se um Mago do YouTube")

> Os caminhos `scripts/`, `references/` e `../` partem da pasta desta skill. Rode os scripts pelo caminho completo e salve os resultados na pasta de trabalho da pessoa. No Mac e no Linux, use `python3`.

Esta skill reproduz o que a aula **03-03 (Como modelar thumbnails e imagens virais, 24:20)** ensina, mais os trechos de capa da **04-03 (Criando um canal de música da forma correta)** e o princípio de modelagem da **01-02 (O que ninguém fala sobre modelagem)**. Os carimbos `[aula mm:ss]` são o minuto da aula; os marcados com "tela" foram lidos no que aparece no vídeo. Detalhes extras:
- `references/prompts.md`: todos os prompts do curso, literais, como digitados na tela e como falados.
- `references/exemplos-de-capa.md`: cada capa mostrada nas aulas, descrita quadro a quadro.
- `references/outras-aulas.md`: o que outras aulas dizem sobre capa (só ponteiros, tirados das notas).

Para ver o vídeo modelo inteiro (tela, cortes, letreiros e fala), use a skill `watch` (`../watch/SKILL.md`).

## Quando usar
- A pessoa achou um vídeo ou canal validado e quer a capa "dele" para um título já escolhido.
- A pessoa quer conferir se uma capa pronta está "modelada direito" (checklist abaixo).
- A pessoa pede duas opções de capa (A/B) para o mesmo vídeo.

Quando NÃO usar: para inventar capa "da cabeça" sem referência. O curso manda modelar "até você conseguir desenvolver suas próprias thumbs sem se basear em nada" [03-03 02:12], e "Não tire essas informações da própria cabeça. Nunca tire no escuro." [01-02 01:04].

## Entradas
1. **Título do vídeo** já decidido. Na aula, a capa vem depois do título e do roteiro: "Eu já tenho aqui minha thumbnail. Eu já tenho aqui meu título. E eu já tenho o roteiro narrado" [03-03 17:23].
2. **Capa(s) de referência validadas**: o arquivo baixado ou um print, com views e idade do vídeo (ex.: "Italianos esperavam monstros nazistas… 4 dias, 62 mil visualizações" [03-03 03:09]). Pode ser de outro canal ou de outro nicho, desde que combine com o título [03-03 01:36].
3. **Para mudar uma capa que já existe usando outra como modelo:** confirme qual é a capa a mudar e qual é o modelo, olhe as duas e anexe a imagem do modelo ao gerador (arquivo ou thumbnail original). Descrever o modelo em texto não substitui a imagem. Compare o resultado lado a lado com o modelo antes de trocar o arquivo final.
4. **Tipo de capa**: simples (uma foto/cena só) ou complexa (vários elementos sobrepostos). Ver Passo 2.
5. **Identidade do canal da pessoa**: personagem, cor de fundo, estética fixa. O professor não aparece no canal dele, então "inventei um personagem, criei uma identidade… o mago de anime" [03-03 00:40].
6. (Opcional) As outras capas do canal da pessoa, para manter o mesmo padrão visual [04-03 06:59], [04-03 20:29].

## Passo a passo

### Parte A: escolher o que modelar
1. **Ache uma capa que deu certo.** "Não só para fazer os vídeos e os títulos, as thumbs também têm que ser de algo que deu certo" [03-03 01:29]. No exemplo, o professor abre o canal FORÇA BRASIL na aba "Em alta" (tela [03-03 03:12]) e escolhe a capa do vídeo de 62 mil views em 4 dias [03-03 03:09].
2. **A capa pode vir de outro canal ou nicho.** "Você pode achar um nicho e modelar um título de um canal desse mesmo nicho e a thumb de outro que combina com esse título… às vezes… em outros nichos uma [thumb que] deu certo em outro nicho e que faz sentido trazer pro seu nicho" [03-03 01:36]–[01:58]. A capa do Mago é modelada numa capa do "Tucci", que "faz vídeo sobre shorts" [03-03 00:16]–[00:23].
3. **Para o canal novo, a capa segue a do canal modelado.** Na 04-03 a regra é a de copiar a estrutura elemento por elemento: "Aqui tem thumbs em preto e branco, eu vou fazer thumbs em preto e branco" [04-03 00:17]. Pode pôr a sua estética, "desde que você esteja modelando um canal que deu certo… e você não esteja alterando totalmente a estrutura dele, porque senão vai virar outra coisa" [04-03 00:29]–[00:42].
4. **Classifique a capa** (decide o resto do processo) [03-03 22:29]–[23:14]:
   - **Simples**: uma imagem só, sem montagem (ex.: foto P&B de guerra). Processo = baixar a capa e mandar a IA refazer trocando elementos.
   - **Complexa**: vários elementos com design (ex.: a do Mago: personagem + cartão + fundo). Processo = gerar cada elemento separado e juntar no editor. "Isso de juntar vários elementos… é só em thumbnail que é mais complicada" [03-03 15:50].

### Parte B: pegar a capa de referência
5. **Baixe a capa** ou tire um print [03-03 03:26]:
   - Pelo script desta skill (não é do curso): `python scripts/baixar_capa.py <link do vídeo> --saida capas/`. Com o link de um canal, ele baixa as capas dos vídeos mais vistos e monta uma folha para ler o estilo de uma vez.
   - Com a extensão NexLev: "só você clicar aqui e ele já baixa" [03-03 05:12].
   - Sem extensão: pesquise "baixar thumbnail", entre no site e cole a URL do vídeo [03-03 05:16]–[05:20]. Na tela: `youtube-thumbnail-grabber.com`, "Download Youtube Thumbnail", campo "Enter the youtube URL here", botão "Get Thumbnail Images" (tela [03-03 05:21]). A 04-03 repete: "você pode pesquisar aqui: baixar thumbnail" [04-03 10:01].
   - Ou print de várias capas juntas para a IA ler o estilo do canal [03-03 03:26], [04-03 06:40].

### Parte C: capa SIMPLES (refazer a imagem inteira)
6. **Peça a análise do estilo.** Mande a(s) capa(s) e escreva "analise o estilo gráfico dessa thumbnails" (tela, Gemini [03-03 03:37]). Na tela, o Gemini responde com "Documental Cinematográfico Minimalista": "Estética Monocromática (Preto e Branco)", "Ausência de Texto na Imagem (Clean Design)" (tela [03-03 03:37]). Na 04-03 o ChatGPT resume o canal de música como "Fotografia em preto e branco + rosto feminino dramático + tipografia gigante branca + vibe emocional + composição minimalista", com "Composição 80% foto — 20% texto" (tela [04-03 07:00]).
7. **Peça a imagem no estilo, em 16:9, com o título e a cena.** Literal na tela: "Gera uma imagem na proporção 16:9 nesse estilo gráfico das thumbnails acima ilustrando esse titulo Você não acreditaria no que aconteceu quando italianas conheceram os Soldados do Brasil em 1945 …" (tela [03-03 04:37]). Falado: "quero que esteja os soldados brasileiros chegando na Itália, próximo às mulheres italianas… quero que seja em preto e branco… ele já analisou o estilo gráfico, mas eu vou reforçar… e que pareça… uma foto… em 1945" [03-03 03:59]–[04:29]. Ou seja: estilo + 16:9 + título + descrição da cena + reforço do que é essencial (P&B, época).
8. **Julgue e refine.** A primeira saiu "muito suja, tem muita informação na imagem" comparada às do modelo, que são "bem mais limpo[s]" [03-03 04:37]–[04:46]. Refino sugerido: "deixar menos pessoas… deixar só três mulheres, três soldados" [03-03 04:53]–[04:59].
9. **Caminho alternativo (o que deu a capa final): mandar a própria capa modelo e pedir para trocar as pessoas.** Literal na tela, Gemini: "Refaz essa imagem, mas troca a aparência das mulheres e dos homens" (tela [03-03 05:50]). O Gemini "refez, ele não trocou" [03-03 05:44], e bateu o limite: "Você chegou ao limite do Nano Banana Pro" (tela [03-03 05:50]). Então o mesmo pedido vai ao ChatGPT ("ChatGPT 5.1 Instant" na tela): "Refaz essa imagem, mas muda a aparência dos homens e das mulheres" (tela [03-03 06:19]). Ele "colocou homens de vestido no lugar das mulheres" [03-03 06:15]–[06:20]; correção literal: "É pra ser mulheres na esquerda" (tela [03-03 06:19]). Resultado: duas italianas à esquerda, dois soldados de capacete à direita, rua de cidade e barracas ao fundo, P&B (tela [03-03 06:32]).
10. **Pode mudar mais do que a pessoa.** "Você pode pedir para ele mudar mais coisas, tá? Não muda só a pessoa, pra não ficar idêntico à thumbnail que você tá modelando. Mesmo se for de gringo" [03-03 07:57]–[08:04].
11. **Escolha a ferramenta pelo resultado, não por fidelidade.** ChatGPT "às vezes ele gera umas coisas muito boas, às vezes ele parece que eu estou falando com uma porta" [03-03 05:49]. Para capa mais realista: "eu aconselho o Gemini, você vai ficar refinando ali nele" ou o ImageFX [03-03 06:50]–[06:59]. Na 04-03, o ImageFX "não está tendo a referência, ele está só com o texto" e "eu não uso o ImageFX para ter referência, eu uso o ChatGPT ou o Gemini"; o Whisk aceita referência [04-03 08:28]–[08:41]. Lá, o Gemini acertou mais [04-03 11:16].

### Parte D: capa COMPLEXA (gerar elementos separados e montar)
12. **Recorte só o elemento que vai ser refeito.** O professor usa a ferramenta de recorte do Windows sobre a capa aberta no Paint (tela [03-03 08:50]). "Se eu mandar a imagem inteira… o ChatGPT é meio burrinho… sempre recorta o que tu quer que ele refaz assim certinho, que aí é melhor" [03-03 10:29]–[10:44].
13. **Personagem, com fundo chroma key.** Literal na tela: "refaz esse personagem, com as mesmas características físicas, o mesmo estilo de anime e a mesma roupa / porém, não quero ele fazendo o xiu com a boca, quero ele surpreso com um chapéu de natal / faça o fundo inteiramente verde chroma key" (tela [03-03 09:42]–[10:06]). "Eu sempre peço… faça o fundo inteiramente verde chroma key" [03-03 09:32]–[09:40], porque depois "você vai retirar o fundo e você vai ter a imagem" [03-03 09:45]. Resultado na tela: menino de anime, gorro vermelho de Natal, moletom escuro, boca aberta de surpresa, fundo verde (tela [03-03 10:06]).
14. **Cartão de números (prova social), com fundo chroma key.** Recorte o cartão do modelo ("Shark Shorts / 36k inscritos / Receita estimada R$ 3.490,50") e mande junto com a imagem do avatar. Literal na tela: "Refaz essa imagem com o fundo totalmente verde chroma key , quero que mude o nome do canal para Torne-se um Mago com 400k inscritos e uma receita estimada de R$ 6.347,05 e a foto do canal, quero que seja a segunda imagem" (tela [03-03 12:06]–[12:38]). Nome curto de propósito: "Torne-se um Mago, senão vai ficar muito grande" [03-03 11:29]. Resultado: cartão branco "Torne-se um Mago / 400k inscritos / Receita estimada ⓘ / ↑ R$ 6.347,05" com o emoji de mago, fundo verde (tela [03-03 13:18]). Ele aceitou o emoji no lugar da bolinha de perfil; se quiser igual ao modelo, "é só você refinar" [03-03 12:31]–[12:40]. Dá para pedir o cartão "mais 3D assim pro lado" [03-03 12:45].
15. **Fundo.** Literal na tela: "Gera um quarto de anime na proporção 16:9, quero que seja um quarto escuro puxado pro azul/roxo" (tela [03-03 13:45]). O azul vem do padrão atual das capas dele (canal Mago do Algoritmo na tela [03-03 13:33]). Saiu escuro demais; dá para pedir mais claro, mas ele preferiu "aumentar o brilho no CapCut" [03-03 13:45]–[13:53].

### Parte E: montar e exportar no CapCut
16. **Use o editor que já tem.** "Você faz até a thumbnail no CapCut. Não precisa ter Photoshop… Ou pode fazer no Canva também… eu não gosto muito do Canva" [03-03 08:23]–[08:37].
17. **Proporção do projeto 16:9.** "Vocês têm que vir aqui na proporção, colocar 16 por 9" [03-03 14:15].
18. **Encaixe a imagem AUMENTANDO, nunca esticando.** "Você tem que esticar ela. Não esticar… tem que aumentar ela… porque se esticar ela vai ficar deformada… vai cortar um pouquinho… e deixar centralizada" [03-03 07:20]–[07:29]. Na tela: Escala 124%, posição 0/0, sem borda preta (tela [03-03 14:40]). Motivo: a imagem do ChatGPT veio 1536 × 1024 px (tela do Paint [03-03 17:23]), não 16:9, e pedir a proporção não adianta: "Você pode pedir para ele… gera nessa proporção. Ele não gera. Ele não sabe o que é isso" [03-03 14:28]–[14:31]. O Gemini já entrega em 16:9: "já tá na proporção certa, porque foi o Gemini que gerou" [04-03 11:41].
19. **Espelhe se quiser ficar mais diferente.** "Pode inverter o lado para ficar diferente da que você está modelando" [03-03 14:55]. Na tela, a versão espelhada fica com soldados à esquerda e mulheres à direita, posição X −82 (tela [03-03 15:03]).
20. **Proteja o canto inferior direito (minutagem).** "Aqui vai ficar a minutagem… então não bota informação importante aqui" [03-03 15:07]–[15:10]. No exemplo, "as mulheres chamam mais atenção do que os soldados, porque é as mulheres que reagiram"; se elas ficassem no canto direito "ia comer metade aqui delas", então ficam do lado onde "não faz mal comer" [03-03 15:12]–[15:29]. Regra prática: o elemento principal fica longe do canto inferior direito.
21. **Capa complexa: tire o fundo verde e empilhe as camadas.** Ordem na tela: fundo (quarto azul) embaixo, personagem no meio, cartão em cima (tela [03-03 16:48]). Em "Remover plano de fundo" dá para usar "Remoção automática" ou "Chroma key" [03-03 16:14]. No personagem a remoção automática "deixou aqui meio verde, então vou usar o chroma key, aumentar a intensidade" [03-03 16:21]; no cartão a automática "já ficou bom" [03-03 16:34]. Composição final na tela: cartão à esquerda, personagem grande à direita cortado na altura do peito, quarto escuro azul ao fundo (tela [03-03 16:48]). Ajuste o brilho do fundo [03-03 15:48].
22. **Exporte como quadro parado.** "Você não vai renderizar aqui, porque aqui você renderiza vídeo. Você vai vir aqui, exportar quadro parado" [03-03 17:10]–[17:18]. Janela na tela: "Exportar quadros parados", Resolução 1080P, Formato PNG (tela [03-03 17:18]). A 04-03 repete: "exportar quadros parados e você vai salvar a sua thumbnail" [04-03 13:39].

### Parte F: acabamento quando a capa tem texto ou marca d'água (04-03)
23. **Gerar sem o texto e escrever o texto à mão.** Literal falado: "gera um prompt em inglês de uma thumbnail nesse estilo sem o texto, porque o texto eu vou colocar manualmente; quero que seja uma mulher próxima da câmera… com a imagem totalmente em preto e branco" [04-03 07:29]–[07:49]. No Gemini, direto (sem prompt): "Gera uma imagem nesse estilo sem o texto. Quero que seja uma mulher próxima da câmera com a imagem totalmente em preto e branco" [04-03 09:13]–[09:19].
24. **Se nenhuma IA acertar, mande a capa em si.** "Nenhuma das IA fez uma foto boa. Então… eu vou copiar a thumbnail e vou mandar ele analisar a thumbnail em si" [04-03 09:47]–[09:57]. Literal na tela, Gemini: "gera uma imagem igual à essa mas troca a aparência da mulher e tira o texto em baixo" (tela [04-03 10:39]).
25. **Esconda a marca do Gemini.** Máscara retangular sobre a marca + efeito de desfoque: "vou criar uma máscara quadrada… e vou jogar um efeito de desfoque… pra ficar… um pouco mais escondido… ninguém vai reparar isso" [04-03 12:02]–[12:24]. Na tela: Máscara "Retângulo", posição X 470 / Y −250, tamanho 46 × 45, no canto inferior direito (tela [04-03 12:18]).
26. **Texto grande, onde o modelo põe.** "Colocar um texto grande… basicamente ele joga mesmo na cara da mulher" [04-03 12:48]–[12:59]. É opcional: "Não preciso colocar… podia… deixar sem o texto" [04-03 12:35]; pode até mudar de lugar "desde que não seja uma coisa que fuja muito do canal que você tá modelando" [04-03 13:10]–[13:17]. No modelo, o texto é uma palavra só, gigante, branca, na faixa de baixo (EMOTIONAL, DEEP HOUSE, FEELINGS, EMOTIONS) (tela [04-03 06:40]).
27. **Ajuste final de cor.** "Mudar um pouco as cores, aumentar o contraste… vou aumentar a exposição" [04-03 13:17]–[13:29]. Depois, "Exportar quadros parados" [04-03 13:39].

### Parte G: conferir
28. **Compare com o modelo e decida se o canal compensa.** "Você vai analisar… se está parecido com o canal que você está modelando, tanto o vídeo, quanto a thumbnail, quanto o título" [03-03 22:08]–[22:19]. Se não sai capa boa, não faça o canal: "já aconteceu comigo… eu não consigo fazer uma thumbnail legal… E aí eu nem faço, não vale a pena você fazer se não estiver bom" [04-03 09:32]–[09:43].
29. **Passe o checklist** abaixo. Com gerador de imagem disponível no agente (ferramenta ou conector), gere A e B, confira cada uma e mostre as duas na resposta, identificadas. Sem gerador, entregue os prompts prontos para colar no ChatGPT ou no Gemini, junto da capa de referência que deve ser anexada, e confira as imagens quando a pessoa mandar de volta. Não diga que a capa está pronta antes de olhar a imagem.

## Regras e números (segundo o curso)
- **Proporção:** 16:9, "1.280 por 720, e 1.920 por 1080" [03-03 03:40]–[03:49]. Exportação na tela: 1080P, PNG (tela [03-03 17:18]).
- **ChatGPT não entrega 16:9** [03-03 07:11]; a imagem vem 1536 × 1024 (tela [03-03 17:23]). Corrija aumentando a escala e cortando as bordas, sem esticar [03-03 07:20]–[07:29]. Gemini já entrega em 16:9 [04-03 11:41].
- **Canto inferior direito = minutagem**: nada importante ali [03-03 15:07]. Vale também para a marca d'água, que fica justamente ali (tela [04-03 12:18]).
- **Limpa vence suja:** menos gente, menos informação; o modelo P&B é "bem mais limpo" [03-03 04:43]–[04:46]. Na análise do Gemini, o estilo do canal é "Ausência de Texto na Imagem (Clean Design)" (tela [03-03 03:37]).
- **Texto:** só se o modelo usa. FORÇA BRASIL não tem texto na capa (tela [03-03 03:12]); o canal de música usa uma palavra gigante branca (tela [04-03 06:40]); a capa do Mago usa cartão com número de receita e selo de dias (tela [03-03 00:00]).
- **Contraste:** o curso só diz "aumentar o contraste" e "aumentar a exposição" no acabamento [04-03 13:24]–[13:29] e "aumentar o brilho" do fundo escuro [03-03 13:53], [03-03 15:48]. Não dá números.
- **Parecido pode, igual não:** "Não tem problema de ficar parecido, tá? Só não seja a mesma coisa" [03-03 08:07]–[08:11]. Mude pessoas, troque o personagem pelo seu, espelhe [03-03 08:01], [14:55].
- **Artificial pode ser melhor que realista** neste nicho de guerra: "essas thumbnails… meio artificiais vão até melhor do que as que são muito realistas" [03-03 06:40]–[06:46].
- **Padrão visual fixo:** o ChatGPT chamou de "consistência algorítmica, o YouTube entende como uma série… é muito importante você manter um padrão visual no seu canal o tempo todo" [04-03 06:59]. O canal modelo mudou a estética e caiu para "600… oitocentos" views [04-03 20:16]–[20:22]; "Mesmo se for pouquinha coisa, tenta manter a mesma estética, o mesmo padrão de thumbnail" [04-03 20:29].
- **Em canal de música, a capa pesa mais que o título:** "ele é muito focado na thumbnail. E menos nos títulos" [04-03 19:29]–[19:41].
- **Não precisa saber design:** "Você só precisa gerar os elementos e juntar eles… de acordo com a thumbnail que você está modelando" [03-03 16:59].
- **Use a cabeça:** "Você tem que usar a sua cabeça, não adianta você ficar dependendo só de ChatGPT" [04-03 10:59]–[11:04].

## Exemplos do curso (resumo; detalhe em `references/exemplos-de-capa.md`)
- **Tucci × Mago** (tela [03-03 00:00]). Tucci: o youtuber ao centro com fone vermelho, segurando notas; no topo, bolinhas de dias 1, 2, 3 (vermelhas) até 29, 30 (verdes); cartão esquerdo "Novo Usuário / 0 inscritos / Receita estimada R$ 0"; cartão direito "Shark Shorts / 36k inscritos / Receita estimada R$ 3.490,50". Mago: cartão branco à esquerda com selo verde "22 DIAS", ícone de claquete, "Resumo de Filmes / 75,4k seguidores / Receita estimada ↑ R$ 6.313,50"; à direita o mago de anime de chapéu de bruxo fazendo "shhh"; fundo de floresta. Ele depois trocou o fundo: "eu não coloco mais fundo assim de floresta" [03-03 01:23].
- **Canal Mago do Algoritmo hoje** (tela [03-03 13:33]): o mesmo personagem em toda capa, fundo azul escuro, um cartão ou número à esquerda (ex.: "Transferência recebida R$4.513,53"; "Saldo em conta R$ 16.339,00"; "Receita estimada R$1.000"; "Mc Maguinho 63,5k ouvintes / Receita estimada R$34.641,06") e 2–3 palavras em faixa ("ADEUS CLT!", "GRANA TODO DIA!", "DIA 1 / DIA 2").
- **Capa simples de guerra** (tela [03-03 06:32], [14:40]): foto P&B estilo 1945, duas italianas à esquerda e dois soldados brasileiros à direita, cidade com barracas ao fundo, sem texto.
- **Capa complexa refeita na aula** (tela [03-03 16:48]): quarto de anime azul escuro, cartão "Torne-se um Mago / 400k inscritos / Receita estimada R$ 6.347,05" à esquerda, menino de anime surpreso com gorro de Natal à direita.
- **Canal de música 3:33 AM Drive** (tela [04-03 06:40]): rosto de mulher bem perto da câmera, P&B, uma palavra gigante branca embaixo (EMOTIONAL, DEEP HOUSE, FEELINGS, EMOTIONS). A versão da aula: close de mulher P&B do Gemini, sem texto embaixo (tela [04-03 10:39]).

## Prompts (literais; lista completa em `references/prompts.md`)
- Análise: `analise o estilo gráfico dessa thumbnails` (tela [03-03 03:37]) / "Analisa o estilo gráfico dessas thumbnails" [04-03 08:52].
- Capa nova no estilo: `Gera uma imagem na proporção 16:9 nesse estilo gráfico das thumbnails acima ilustrando esse titulo <TÍTULO> …` + cena + reforço (tela [03-03 04:37]).
- Refazer trocando pessoas: `Refaz essa imagem, mas troca a aparência das mulheres e dos homens` (Gemini, tela [03-03 05:50]) / `Refaz essa imagem, mas muda a aparência dos homens e das mulheres` (ChatGPT, tela [03-03 06:19]) / `É pra ser mulheres na esquerda` (tela [03-03 06:19]).
- Personagem: `refaz esse personagem, com as mesmas características físicas, o mesmo estilo de anime e a mesma roupa` / `porém, não quero ele fazendo o xiu com a boca, quero ele surpreso com um chapéu de natal` / `faça o fundo inteiramente verde chroma key` (tela [03-03 10:06]).
- Cartão: `Refaz essa imagem com o fundo totalmente verde chroma key , quero que mude o nome do canal para Torne-se um Mago com 400k inscritos e uma receita estimada de R$ 6.347,05 e a foto do canal, quero que seja a segunda imagem` (tela [03-03 12:38]).
- Fundo: `Gera um quarto de anime na proporção 16:9, quero que seja um quarto escuro puxado pro azul/roxo` (tela [03-03 13:45]).
- Sem texto (04-03): "gera um prompt em inglês de uma thumbnail nesse estilo sem o texto… uma mulher próxima da câmera… com a imagem totalmente em preto e branco" [04-03 07:29]; `gera uma imagem igual à essa mas troca a aparência da mulher e tira o texto em baixo` (tela [04-03 10:39]).

## Erros comuns (do curso)
- **Inventar a capa do zero** em vez de modelar uma que deu certo [03-03 00:50]–[01:02], [01-02 01:04].
- **Copiar idêntica.** Só trocar a pessoa não basta; "Tenta dar uma mudada" [03-03 08:01]–[08:11]. (O mesmo vale para capa gringa: "Mesmo se for de gringo" [03-03 08:04].)
- **Mandar a capa inteira quando quer refazer só uma parte**: o ChatGPT refaz a parte errada. Recorte [03-03 10:35]–[10:44].
- **Esticar a imagem para 16:9**: deforma. Aumente e corte [03-03 07:20]–[07:26].
- **Achar que o ChatGPT obedece a "16:9"**: não obedece [03-03 14:28]–[14:31].
- **Pôr o elemento principal no canto inferior direito**: a minutagem cobre. "Eu vejo canais gigantes que fazem umas burrices que não dá pra acreditar" [03-03 14:59]–[15:10].
- **Imagem suja, cheia de gente** quando o modelo é limpo [03-03 04:37]–[04:46].
- **Aceitar o primeiro resultado da IA**: saíram "homens de vestido" [03-03 06:20], "a mulher tá chorando… não tem nada a ver" [04-03 10:57]. Compare com o modelo e peça de novo.
- **Usar o ImageFX para copiar uma capa**: ele não recebe imagem de referência, só texto [04-03 08:28]–[08:33].
- **Renderizar a capa como vídeo** no CapCut em vez de "Exportar quadro parado" [03-03 17:10]–[17:18].
- **Trocar a estética do canal no meio do caminho**: as views do canal modelo caíram depois da troca [04-03 20:16]–[20:29].

## Checklist para conferir uma capa pronta
- [ ] Existe uma capa de referência validada (views altas e recentes), anotada com link/views/idade? [03-03 03:09], [01-02 05:50]
- [ ] Combina com o título do vídeo (mesmo que venha de outro nicho)? [03-03 01:36]
- [ ] Está parecida no estilo, mas não igual (pessoas, personagem ou lado trocados)? [03-03 08:07]
- [ ] É 16:9 (1280×720 ou 1920×1080), sem borda preta e sem deformação? [03-03 03:40], [07:20], [14:15]
- [ ] Nada importante no canto inferior direito (minutagem)? O foco da história está do outro lado? [03-03 15:07]–[15:29]
- [ ] Está limpa, com poucos elementos, como o modelo? [03-03 04:43]
- [ ] Texto: só se o modelo usa; quando usa, grande e no mesmo lugar do modelo? [04-03 12:48]–[13:17]
- [ ] Sem marca d'água visível da IA (máscara + desfoque)? [04-03 12:02]–[12:24]
- [ ] Brilho, contraste e exposição ajustados (fundo não escuro demais)? [03-03 13:53], [04-03 13:24]
- [ ] Segue o padrão visual das outras capas do canal da pessoa (personagem, cor, estilo)? [04-03 06:59], [20:29]
- [ ] Exportada como quadro parado (PNG 1080P)? [03-03 17:18]

## Saída esperada
Um `capas.json` na pasta do vídeo, com duas opções (A e B). Cada opção descreve a capa para quem vai gerar e montar:

```json
{
  "titulo": "<título final do vídeo>",
  "referencia": {
    "url": "<link do vídeo modelado>",
    "canal": "<canal>",
    "views": "<ex.: 62 mil>",
    "idade": "<ex.: 4 dias>",
    "tipo": "simples | complexa",
    "estilo_analisado": "<resumo da análise de estilo gráfico da IA>"
  },
  "proporcao": "16:9",
  "exportar": "CapCut > Exportar quadros parados > 1080P > PNG",
  "opcoes": [
    {
      "id": "A",
      "conceito": "<a cena/ideia em uma frase e o que muda em relação ao modelo>",
      "texto_grande": "<texto da capa, ou \"sem texto\" se o modelo não usa>",
      "posicao_texto": "<onde fica, igual ao modelo>",
      "posicao_personagem": "<esquerda|direita|centro; nunca o foco no canto inferior direito>",
      "elementos": [
        {"nome": "fundo", "prompt": "<prompt literal>", "fundo_chroma_key": false},
        {"nome": "personagem", "prompt": "<prompt literal>", "fundo_chroma_key": true}
      ],
      "prompt": "<prompt principal literal (capa simples) ou o do elemento principal>",
      "ferramenta": "ChatGPT | Gemini | ImageFX",
      "montagem": "<escala/espelhar/ordem das camadas/brilho, contraste, exposição>",
      "checklist_ok": true
    },
    {
      "id": "B",
      "conceito": "...",
      "texto_grande": "...",
      "posicao_texto": "...",
      "posicao_personagem": "...",
      "elementos": [],
      "prompt": "...",
      "ferramenta": "...",
      "montagem": "...",
      "checklist_ok": true
    }
  ]
}
```

A diferença entre A e B não vem do curso (ver Opinião). Salve as imagens ao lado do JSON. Esta skill não publica nada.

## Opinião (não é do curso)
- **A/B:** o curso não fala em teste A/B de capa. Sugiro que A seja a modelagem mais fiel (mesma cena, pessoas trocadas) e B a mesma ideia com uma variação só (lado espelhado, outro momento da cena ou outro texto), para dar para comparar pela CTR, que o curso usa como termômetro de título + capa (notas da 01-04).
- **Modelos de IA mudam rápido:** o curso usou ChatGPT 5.1 Instant, Gemini (Nano Banana Pro) e ImageFX com Imagen 4 (telas). Se a pessoa usa outra ferramenta, siga o mesmo método (analisar estilo → gerar → refinar → montar).
- **Contraste e leitura em miniatura:** o curso não dá números. Na minha opinião, vale conferir a capa reduzida (uns 300 px de largura) antes de exportar.
- **Prompts em inglês** para geradores de imagem costumam render melhor; o curso só faz isso para o ImageFX (prompts das imagens do vídeo e o prompt da 04-03).

## Fontes
- 03-03 Como modelar thumbnails e imagens virais (24:20). Aula vista inteira (00:00–24:17). Telas conferidas.
- 04-03 Criando um canal de música da forma correta (23:44). Aula vista inteira; capa em [05:33]–[13:44] e [19:29]–[20:36]. Telas conferidas.
- 01-02 O que ninguém fala sobre modelagem no YouTube (13:53). Aula vista inteira; não fala de capa, só do princípio de modelar o que deu certo e é recente [01:04], [01:25], [05:50], [11:05]. As capas dos canais mostrados estão nas notas `../professor-youtube/references/aulas/01-02.md`.
- Notas: `../professor-youtube/references/aulas/03-03.md`, `04-03.md`, `01-02.md`.
