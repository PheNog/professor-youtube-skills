---
name: professor-minerar-nicho
description: >-
  Acha nicho e canal para modelar no YouTube: busca canais recentes, com poucos vídeos e muito resultado, mede cada um por script e entrega links, títulos e veredito (aulas 01-01, 01-02, 03-01 e 05-05). Use ao pedir "acha um nicho para mim", "vale modelar esse canal?", "quais nichos estão bombando" ou "quero um canal de Shorts".
---

# Minerar nicho e canal para modelar (método "Torne-se um Mago do YouTube")

> Os caminhos `scripts/`, `references/` e `../` partem da pasta desta skill. Rode os scripts pelo caminho completo e salve os resultados na pasta de trabalho da pessoa. No Mac e no Linux, use `python3`.

Reproduz o que as aulas 01-01, 01-02, 03-01 e os trechos de mineração da live 05-05 ensinam:
achar um nicho/subnicho com **demanda agora** e um **canal recente, com poucos vídeos e muito
resultado** para modelar, sem copiar. Citações no formato `[aula mm:ss]` (live 05-05 em `[05-05 mmm:ss]`).

Detalhes que não cabem aqui:
- `references/ferramentas-e-telas.md` — Nexlev, Dark Planner, Niche Finder próprio, URL do filtro de data, o que aparece em cada tela.
- `references/exemplos-do-curso.md` — todos os canais, números e títulos citados nas aulas.
- `scripts/minerar_canais.py` — busca por palavra-chave com filtro de data e mede canais (CSV). Testado.
- `scripts/varrer_nichos.py` — varredura ampla de muitos nichos e idiomas numa rodada (passo 31). Testado.
- `scripts/varrer_leve.py` — varredura por nicho, com pausas, retomável, para sozinha se o YouTube pedir verificação (passo 31).
- `scripts/minerar_shorts.py` + `references/shorts-e-afiliado.md` — canal de Shorts e funil para grupo/afiliado (passo 33).
- `references/ranking-de-nichos-do-mago.md` — nota de cada nicho no vídeo do Mago e o motivo, com minuto. Leia antes de defender um nicho.
- `references/exemplo_saida.csv` — saída real do teste ("Nietzsche" + "Segunda Guerra Mundial", 15/12/2026).

## Quando usar

- A pessoa quer criar um canal novo e não sabe o nicho, ou tem só o tema genérico ("documentário de bicho") [05-05 171:08].
- A pessoa achou um canal e quer saber se vale modelar (aplicar o fluxograma "É recente?") [01-02 04:48].
- A pessoa quer levar um nicho que deu certo para outro idioma/país [03-01 12:16].
- A pessoa manda um vídeo com lista de nichos e quer o melhor canal de cada um (passo 32).

Não usar para: escrever roteiro, fazer capa ou publicar. Esta skill entrega só a mineração.

## Entradas

1. **Nicho genérico** ou tema que a pessoa gosta, ou que "você acha que vai ter um RPM bom" [03-01 22:41].
   Se não houver nenhum: pedir nichos genéricos ao ChatGPT/agente [03-01 23:29].
2. **Idioma/país de destino** do canal da pessoa (padrão do curso para o 1º canal: trazer um canal gringo
   para o Brasil [03-01 12:16]).
3. **Habilidade da pessoa** (edita bem? é especialista em algo?), porque define o quanto o canal-modelo pode ser
   antigo [01-02 09:17].
4. Opcional: acesso a ferramenta paga (Nexlev ≈ R$ 80/mês [03-01 01:22]; Dark Planner R$ 100/mês [05-05 10:29]).
   Não é necessário [03-01 01:20].

## Princípios (a parte teórica, 01-01 e 01-02)

- O algoritmo só leva o conteúdo a quem quer vê-lo; "você não tem que agradar o algoritmo, você tem que
  agradar o público" [01-01 04:40]. "Não existe segredo do algoritmo, não existe configuração secreta do
  canal" [01-01 05:19].
- Aprende-se "na prática e da modelagem" como um idioma [01-01 06:22]–[07:49]: pegar um canal, modelar,
  fazer, ver resultado; sem resultado, criar outro [01-01 07:29]–[07:38].
- Canal é empresa, não renda passiva de 10 min por dia [01-01 08:07]–[08:56]; pode perder o canal ou ele
  "começar a morrer" a qualquer momento [01-01 09:31].
- **Nunca tire o nicho da cabeça** ("vou fazer oração porque muita gente gosta de oração") [01-02 00:56]–[01:15]:
  "Não tire essas informações da própria cabeça. Nunca tire no escuro." [01-02 01:04]
- Canal recente com bom resultado = **demanda**; conteúdo específico/especializado = **pouca oferta**;
  "se tem pouca oferta e muita demanda, um bom negócio para você se você consegue ofertar" [01-02 13:27].
- Modelar canal recente não é o objetivo, é o **melhor jeito de descobrir demanda**: "você não precisa
  modelar canal recente, você precisa fazer um conteúdo com demanda" [05-05 170:04].
- Exceção: quando **você mesmo é a demanda** (ex.: animar mangá que não tem anime) [05-05 183:16]–[183:36].
- Com IA, todo mundo edita bem; quem se destaca "sabe encontrar demandas, sabe fazer bons títulos, sabe
  fazer bons temas" [05-05 90:05]–[90:32]; "quem se destacar é quem consegue encontrar essas demandas" [05-05 173:20].

## Passo a passo

**Varredura por script não é o método do curso, é só a semente.** A pessoa espera o caminho da aula: conta vazia → busca → clicar → parecidos na barra lateral → deixar tocando → página inicial treinada (Fase 2, passos 6–10). Por isso:
- No começo do pedido, pergunte uma vez qual perfil vazio do Chrome usar (criar conta é com ele) e já rode a varredura enquanto ele responde.
- Com o perfil em mãos, abra ~4 vídeos fortes por nicho e siga a barra lateral, um nicho de cada vez, porque misturar nichos embaralha as recomendações.
- Sem o perfil, entregue o resultado como **triagem** e diga logo na primeira resposta que os passos 8–10 não foram feitos.

### Fase 0 — antes de tudo
1. **Não crie o canal ainda.** Crie uma **conta separada** (qualquer nome) só para estudar nicho e treinar o
   algoritmo [03-01 00:42]–[00:50], [22:11]–[22:20]. Conta nova = "algoritmo limpo", mostra "bastante coisa boa" [03-01 06:52].
   Se for e-mail novo, vale "aquecer": passar um tempo assistindo vídeos do nicho [05-05 138:01]–[138:06], [139:12].
2. Regra de ouro do professor: descobrir **antes** de criar o canal se você consegue fazer "aquele tipo de
   título e ficar bom, aquele tipo de thumb, aquele tipo de vídeo"; "Primeiro, título e thumb. Depois do
   vídeo." [03-01 00:14]–[01:01]. Não ficou bom → próximo nicho [03-01 00:34]–[00:39], [01:09]–[01:11].

### Fase 1 — nicho genérico → palavras-chave
3. Escolha um **nicho genérico** (tema abrangente): filosofia, história, música, finanças, histórias para
   dormir [03-01 22:20]–[22:41]. Prefira algo que você goste de falar [03-01 04:18]–[04:25], [09:51].
4. Liste **palavras-chave dentro do nicho** — "O que eu recomendo é pesquisar por palavras-chave dentro
   daquele nicho" [03-01 04:59]:
   - filosofia → Maquiavel ("muito manjado"), Nietzsche, Aristóteles [03-01 05:09]–[05:26]
   - história → Segunda Guerra Mundial, nazismo, uma figura, Napoleão Bonaparte [03-01 06:15]–[07:06]
   - finanças → Taxa Selic [03-01 07:26]
   - música → jazz, blues, reggae [03-01 09:05]
   Termo genérico sozinho ("história") traz canal grande e nada de dark [03-01 05:54]–[06:11].
5. Sem ideias? Prompt do curso para o ChatGPT [03-01 23:06]–[23:27]:
   > Escolhi tal nicho e quero palavras-chave pra pesquisar no YouTube sobre esse nicho.
   > Por exemplo, em filosofia uma palavra-chave seria Nietzsche.

   Sem nicho também: pedir nichos genéricos e depois as palavras-chave deles [03-01 23:29]–[23:35].

### Fase 2 — buscar com filtro de data e treinar o algoritmo
6. Pesquise cada palavra-chave no YouTube e **filtre "Esta semana"** (Filtros → Data de envio) "pra ver os
   canais recentes" [03-01 04:38]–[04:42]; no resumo: "filtrar últimos sete dias" [03-01 23:35]–[23:46].
   A URL fica `...results?search_query=filosofia&sp=EgIIAw%253D%253D` (tela [03-01 04:39]).
7. Nos resultados, procure **canais dark** (sem rosto, voz de IA ou narrador) — inclusive gringos
   [03-01 05:34]–[05:46], [06:41]–[06:48]. Finanças é nicho com mais gente mostrando a cara, dark é mais
   difícil de achar [03-01 07:40]–[07:44].
8. Neste ponto **não escolha ainda**: "Aqui é só pra você começar a treinar seu algoritmo" [03-01 07:15]–[07:19].
   Clique nos canais e use a coluna de recomendados ao lado para achar outros [03-01 07:59]–[08:20], [09:29].
9. **Treinar o algoritmo:** abra "uns 4 vídeos" dos canais que fazem sentido e deixe tocando "por 10
   minutos, 8 minutos"; os parecidos que aparecerem ao lado e fizerem sentido, abra e deixe tocando também
   [03-01 15:59]–[16:38]. "Isso daqui vai moldar o teu algoritmo" [03-01 16:38].
10. Volte à **página inicial**: ela vira "uma máquina de te recomendar o conteúdo que você quer"
    [03-01 03:56]–[03:59], [16:50]–[17:26]. Agora sim, cace o canal a modelar [03-01 24:36]–[24:44].

### Fase 3 — escolher o canal-modelo (o filtro)
11. Critério do curso: **"canal recente, com poucos vídeos e bastante resultado"** [03-01 24:44]–[24:51].
    Também: "canais recentes com bastante view ou com bastante inscrito" [03-01 10:12]; "bastante view em
    pouco tempo" [03-01 11:19].
12. Aplique o fluxograma [01-02 04:48]–[06:18]: **Canal com bons resultados → É recente? → SIM: MODELA! /
    NÃO: NÃO MODELA!** ("ignora, tá? não faz esse canal" [01-02 06:12]).
13. Calibre "recente" pela dificuldade de replicar (ver **Regras e números**). Para ver a idade: aba
    Vídeos → ordenar **"Mais antigo"** (tela [01-02 03:11]); para o vídeo que puxa o canal: **"Em alta"**
    (tela [01-02 01:41], [03-01 12:34]).
14. Meça o outlier (ver abaixo), mas verifique também a mediana e os outros vídeos recentes do formato pedido. Um pico isolado, views acumuladas ou um campeão de outro assunto não mostram que o canal está estourando naquele recorte. Confirme o vídeo mais antigo visível e a contagem de vídeos no canal; se a amostra estiver truncada ou a idade não estiver confirmada, marque como parcial, sem promover a modelo validado.
15. Analise como empresa: "se tem muita concorrência, se é fácil de fazer, se tem gente fazendo, se dá pra
    fazer melhor" [01-02 07:24]–[07:42].
16. Teste de execução: "eu consigo fazer isso? Faz sentido isso daqui pra mim?" até achar algo que "eu
    consigo fazer, é simples, é um nicho que eu gosto de fazer, que eu não vou enjoar em uma semana"
    [03-01 15:24]–[15:39]. Edição muito elaborada é "o melhor tipo de conteúdo", mas difícil [03-01 15:03]–[15:21].
17. Gostou também da estética: "tá com um tipo de thumb aqui que eu achei legal, que eu quero fazer"
    [03-01 11:21]–[11:24]; "vai achar a estética massa, vai achar um assunto legal, vai achar fácil de fazer,
    ou até mais complicado, mas que você consiga fazer" [03-01 21:43]–[21:53].

### Fase 4 — idioma/país (achar o "buraco")
18. 1º canal: "é bom achar um canal gringo [...] com bons resultados em pouco tempo e trazer para o Brasil"
    [03-01 12:16]. Se o modelo já é brasileiro, levar para o **espanhol** [03-01 12:24]–[12:29].
19. Como checar se o nicho está livre no idioma de destino [03-01 12:34]–[13:22], [24:53]–[25:10]:
    1. abra o vídeo **em alta** do canal-modelo e copie o título;
    2. traduza para o idioma de destino (Google Tradutor na tela [03-01 13:25]);
    3. pesquise o título traduzido no YouTube;
    4. "pesquisa, pesquisa, pesquisa, não achou nada → provavelmente não tem esse tipo de canal nesse idioma,
       você leva o canal para lá".
    Na aula a busca achou concorrentes (Historia de las Simples Cosas, Coisas Simples e Curiosas), ou seja,
    o idioma já estava ocupado [03-01 13:22]–[13:48].
20. Adapte o recorte ao país: canal brasileiro de "Brasil na 2ª Guerra" (A Cobra Fumou) → "você vai modelar
    para Alemanha? [...] não é uma boa", mas para a Polônia, faça a Polônia na 2ª Guerra [03-01 18:08]–[18:26].
    E veja se o tema combina com o público: guerra "não combina tão bem assim com o Brasil" [05-05 31:11]–[31:34].
21. Ressalva do próprio professor: "Se você quiser criar um canal gringo, não recomendo você começar com um
    canal gringo" [03-01 17:58].
22. Mesmo idioma também dá ("eu já monetizei canal modelando canais do próprio idioma"), mas **nunca copie**
    [03-01 19:51]–[20:10].

### Fase 5 — o que salvar das referências
23. Copie **todos os títulos** do canal-modelo, mande ao ChatGPT analisar e fazer títulos parecidos com o seu
    recorte (ex.: Polônia na 2ª Guerra) [03-01 18:26]–[18:47], [20:15]–[20:20].
24. Não use nem o título do ChatGPT cru: "nunca copia só o título que o chat GPT criar [...] você vai pegar a
    ideia", assistir uns vídeos, "ver como que ele faz", e **juntar títulos de canais diferentes**
    [03-01 20:20]–[20:43].
25. Registre por canal: nome/URL, inscritos, nº de vídeos, idade (vídeo mais antigo), vídeo em alta (título,
    views, dias), tipo de thumb, tipo de voz/edição, idioma, e se dá para fazer (tabela em **Saída esperada**).
26. Sem pressa: "Faz uma pesquisa intensa, estuda mesmo [...] deixa uma conta separada só pra isso [...] não
    precisa ter pressa de pegar o primeiro que você vê" [03-01 21:13]–[21:29]. Em 30 min gravando ele achou
    "um monte de canal que dá pra modelar" [03-01 21:05]–[21:11].

### Atalhos (opcionais) — ferramentas
27. **Nexlev** (pago, R$ 80/mês): Niche Finder "vai mostrar canais recentes que [estão] pegando muita view"
    [03-01 01:46]–[01:55]; Similar Channels mostra canais parecidos; mostra "o RPM da conta, o tanto que ele
    já fez no mês" [03-01 03:29]–[03:43]. Ele mesmo "nunca usei ela [...] para modelar um canal" [03-01 02:46];
    o Niche Finder "vai recomendar nichos aleatórios", o método grátis é "mais direcionado" [03-01 03:05]–[03:12].
28. **Niche Finder do Dark Planner**: "isso daqui aparece pra um monte de gente. Todo mundo [que] tem o Dark
    Planner vê os mesmos canais" — serve "pra estudar" [05-05 12:54]–[13:00].
29. **Niche Finder próprio (agente)**, prompt da live [05-05 04:59]–[05:46]:
    > Use a skill de Niche Finder para encontrar para mim canais performando bem nos idiomas português,
    > francês, alemão, inglês e espanhol, com o primeiro vídeo do canal postado há uma semana ou menos e com o
    > canal já performando muito acima da média.

    Variações: "canais criados há duas semanas que já estão monetizados"; "canais do nicho de música criados
    há uma semana que já estão monetizados" [05-05 107:03]–[107:20]. Separe longos de shorts (o 1º resultado
    "pegou shorts") [05-05 29:25]–[29:27]. A primeira busca dele "veio com muito lixo" e demorou
    [05-05 27:29], [29:29]–[30:33]. Pesquisa automatizada: navegador **sem conta logada** [05-05 123:13]–[123:23].
    Fluxo dele hoje: "Os dois, mas principalmente no NicheFinder", sobretudo sem ideia; depois abre o canal
    achado e deixa o algoritmo recomendar organicamente [05-05 170:58]–[171:37].
30. **Script desta skill** (equivalente grátis da busca filtrada, não é do curso):
    ```bash
    python scripts/minerar_canais.py \
      "Nietzsche" "Segunda Guerra Mundial" --periodo semana --por-busca 25 -o canais.csv
    ```
    Gera triagem; a decisão final continua sendo a do passo 16 (olhar thumb, edição, "consigo fazer?").

31. **Varredura ampla** (a pessoa sem nicho definido, "acha os 3 melhores"): `python scripts/varrer_nichos.py saida.json palavras.txt [min_views]`, uma palavra-chave por linha, ~50-70 por arquivo, em vários nichos e idiomas. Só abre canal que teve vídeo de 8 min+ com views na semana; lê títulos em inglês para não falsear contagens ("163 mil" virava 163).
    - A idade da listagem é arredondada ("1 month ago" pode ser 58 dias): abra o vídeo mais antigo de cada finalista e use a `upload_date`.
    - Prefira canal de até 1 mês, no máximo 2 se valer muito. Entregue 3 canais por nicho, com link do canal e dos 3 melhores vídeos.
    - Título original: `https://www.youtube.com/oembed?format=json&url=<video>`. A listagem traduz sozinha.
    - Depois da checagem do título traduzido, **meça os canais que apareceram no idioma de destino**: é aí que surge o melhor modelo ou a prova de que o nicho está cheio de cópias sem views.
    - Salve em `mineracao/nichos_<data>.md`, na pasta de trabalho da pessoa, e leia os anteriores antes de começar. Guarde o JSON bruto na mesma pasta: ele responde o próximo pedido de nicho sem nova varredura.
    - Nichos já definidos: use `python scripts/varrer_leve.py nichos.json estado.json [segundos] [min_views]` (nichos.json = `{"NICHO": ["palavra", ...]}`, ~13 palavras por nicho em pt, es e en). Lê um canal por vez, com pausa, e encerra no aviso de robô. Leva ~10 s por canal: rode em background com aviso no fim, diga à pessoa quantos canais faltam e retome com o mesmo estado.json. Nicho que voltar fraco ganha uma segunda rodada com outras palavras e `min_views` menor antes de ser declarado fraco.
    - Confira se o canal é mesmo do nicho pela lista de títulos, não pela palavra que o achou: a busca de "para dormir" traz terror e a de "viagem" traz natureza. Se entrar um vizinho por falta de opção, diga isso ao lado do nome.
    - Busque palavras do próprio nicho em vez de só filtrar um JSON antigo por título: o filtro traz canal vizinho (guerra em "viagem", dinossauro em "vida animal") e esconde os bons que a busca antiga não procurou.
    - Dose o volume: primeiro abra os vídeos que a pessoa indicou e os finalistas, depois varra. Centenas de leituras seguidas podem fazer o YouTube pedir verificação de robô na rede inteira, e aí nem um vídeo só abre. Se pedir, pare: não resolva CAPTCHA nem use cookies de conta. As listas de canal podem continuar abrindo com o download barrado, então lista que abre não prova que liberou. Siga com o JSON salvo e diga o que ficou sem conferir.
32. **Lista de nichos vinda de um vídeo que a pessoa mandou:** a ordem e a nota dos nichos costumam estar só na tela, e o motivo só na fala. Use a skill `watch`, que traz os dois (`../watch/SKILL.md`).
    - Extraia o motivo de cada nota (RPM, concorrência, idioma, duração), não só a posição: é o motivo que diz qual canal combina com a pessoa. Sem a fala, diga logo que o motivo está em aberto.
    - Se o YouTube barrar o download, peça o arquivo do vídeo (a `watch` aceita arquivo do computador) ou um print da lista. Nunca troque por uma lista parecida achada na busca.
    - Depois procure cada nicho no JSON salvo, complete com busca pequena e entregue os canais pelo filtro da Fase 3 (3 por nicho, salvo se a pessoa pedir outro número).
33. **Canal de Shorts:** a busca de longos descarta shorts, então use `scripts/minerar_shorts.py` e siga `references/shorts-e-afiliado.md`. Mesmo filtro de idade e mesma entrega (link do canal e dos 3 melhores).
    - Recorte: se a conversa partiu de uma lista de nichos (vídeo do Mago, primeira fileira), busque shorts **nesses nichos**, não só no tema da última mensagem.
    - Régua antes de recomendar: ritmo em 90 dias (views ÷ dias de vida × 90) contra a meta de Shorts vigente em `professor-monetizacao`. Só chame de bom, estourado ou favorito quem passa com folga; mediana de centenas de milhares parece ótima e ainda assim pode não monetizar. Nicho sem aprovado sai como "nenhum", sem prêmio de consolação.
34. **"Vale fazer em outro país?"**: responda com medição, não com teoria de RPM. Busque a fórmula do título em cada idioma (shorts: filtro do mês), veja o título original pelo oEmbed e abra os canais nativos que aparecerem (idade, nº de vídeos, mediana, ritmo). Busca em francês, alemão e italiano devolve vídeo inglês traduzido, então conte só canal do idioma. Poucos concorrentes com views baixas é demanda não provada, não buraco livre; o melhor destino tem canal novo crescendo e o título ainda vago. Piada com nome ou letra precisa ser recriada por língua. Formato simples atrai cópia: compare os imitadores recentes com o original antes de dizer que é fácil.

## Regras e números

| Regra | Número/limite | Fonte |
|---|---|---|
| Conteúdo fácil de replicar (imagem estática + áudio, oração) | recente = ~1 mês ou menos; "passou muito de um mês? já não é tão recente assim" | [01-02 05:47]–[05:56], [07:05]–[07:09], [10:31]–[10:59] |
| Conteúdo difícil/especializado (documentário, edição, moto, especialista) | pode ser mais antigo, "no máximo aí vai seis meses" | [01-02 09:17]–[09:46] |
| Nunca | canal fazendo o mesmo há 1–2 anos ("é o que as pessoas queriam ver dois anos atrás") | [01-02 09:41]–[09:51] |
| Nicho fácil com 6 meses | "já é um nicho que está morto" | [01-02 03:37] |
| Canal grande consolidado (MrBeast) | não é referência: público de anos atrás | [01-02 03:52]–[04:21] |
| Regra inversa | "quanto mais fácil é de replicar [...] mais interessante é que ele seja recente, bem recente" | [01-02 09:09] |
| Filtro da busca | "Esta semana" / últimos 7 dias | [03-01 04:38], [23:35] |
| Treino do algoritmo | ~4 vídeos tocando 8–10 min | [03-01 15:59]–[16:22] |
| Idiomas do Niche Finder | pt, fr, de, en, es; fora disso vêm "conteúdos indianos esquisitos" | [05-05 05:10]–[05:31] |
| Niche Finder (agente) | 1º vídeo há ≤ 1 semana + "muito acima da média" | [05-05 05:37]–[05:46] |
| Receita estimada pelo professor | ~1 milhão de views no 1º mês ≈ "pelo menos uns 5 mil reais"; ~700 mil views em 13 vídeos ≈ 5 mil reais | [03-01 10:29]–[10:39], [11:48]–[11:57] |
| Duração × RPM | documentário com roteiro 20–40 min; música 1 h+; < 8 min "não compensa"; 11 min "diminui muito o RPM"; "20 minutos pra cima tem um RPM melhor" | [05-05 82:22]–[82:47], [83:07], [84:49]–[84:51] |
| Duração depende do nicho | "não tem um nicho que permite vídeo de 20 minutos, nicho que permite vídeo de 1 hora [...] depende muito" | [05-05 80:49]–[81:05] |

### Outlier (vídeo que se destacou × média do canal)

- O que o curso mostra: a extensão (Nexlev) põe sob cada vídeo um selo de **VPH** (views por hora) e um
  multiplicador colorido (ex.: "1.5x", "6.4x", "26.1x", "11.2x") — o desempenho do vídeo em relação ao
  canal (telas [01-02 01:41], [03-01 02:20], [03-01 11:43], [03-01 13:25]). O painel do Nexlev lista
  "Recently Added Outlier Channels" com 81.63x, 53.87x, 18.12x e tem "Faceless Outliers" (tela [03-01 01:50]).
- O professor não define fórmula em voz; o critério falado é "todos os vídeos dele estão com muita view"
  [01-02 01:47] e "performando muito acima da média" [05-05 05:46].
- No script: `outlier_top_mediana = views do vídeo top ÷ mediana de views do canal` (definição desta skill).

### Saturado × não saturado (sinais citados)

- **Saturado / morto:** canal-modelo com ~6 meses em conteúdo fácil [01-02 03:19]–[03:39]; "passou muito de
  um mês [...] já tem muita gente fazendo, já está um nicho que está começando a saturar" [01-02 05:50]–[05:56];
  "encontrei aqui uma maravilha. Muito provavelmente, muitas pessoas já encontraram" [01-02 06:33]–[06:44];
  aparece no Niche Finder do Dark Planner (todos veem) [05-05 12:54]; foi mostrado na aula ("se todo mundo
  [...] pegar o nicho vai saturar") [03-01 20:51]–[20:59]; busca do título traduzido já acha canais no idioma
  de destino [03-01 13:22].
- **Não saturado:** recente com resultado (demanda) + conteúdo específico/especializado que "não todo mundo
  sabe fazer" (pouca oferta) [01-02 11:47]–[13:47]; subnicho "bem específico, bem direcionado" (navio e
  submarino) [03-01 12:07]–[12:12]; título traduzido não acha nada no idioma de destino [03-01 25:05].
- Futuro: quanto mais fácil produzir (IA), "mais concorrência" [05-05 89:59]–[90:02].

### RPM e qualidade antes de recomendar um canal

- O formato do canal tem que bater com o **motivo** de o nicho ser bom. Se o nicho paga por ser documentário longo, lista de 10 min com muita view não serve de modelo; se paga por público comprador, canal de corrida ou de fofoca de marca também não. Confira isso antes de eleger o favorito.
- Views altas não provam RPM nem monetização: o RPM só aparece no painel do dono do canal. Diga "não dá para saber" e avalie pelos sinais do curso: país do público (EUA paga bem [06-05 06:49]), duração (linha acima) e duração média assistida [01-04 03:40]. Ponha uma linha de RPM em cada canal recomendado.
- Modelo em inglês refeito em português não herda o RPM do público gringo. Pergunte ou declare o idioma de destino ao escolher o favorito.
- Veja pelo menos um vídeo do favorito antes de recomendá-lo. Título e números não mostram vídeo mal feito; sem ver, recomende só como fonte de tema e título e diga que a qualidade não foi conferida.
- Risco de "conteúdo repetitivo": repetir a fórmula do título e o template pode; vídeos idênticos entre si, com as mesmas imagens e o mesmo texto, não [05-05 61:01], [03-04 05:25]. Avise isso em formato de lista ("10 animais que...").

### Critérios de descarte

- Canal antigo ou com muitos vídeos e só resultado acumulado [01-02 02:22]–[02:26] ("Ele teve bons resultados quando?").
- Canal grande consolidado [01-02 03:52]; [03-01 17:06] "canal grande, pega canal novo".
- Não dá para você fazer igual (edição acima do seu nível) [03-01 15:17]–[15:29].
- Você enjoaria em uma semana [03-01 15:34].
- Título/thumb de teste não ficou nos padrões do canal [03-01 00:31]–[00:39], [01:01]–[01:11].
- Tema não combina com o público do país de destino [05-05 31:11]; país "errado" no recorte (Alemanha) [03-01 18:14].
- Canais mostrados nas aulas [03-01 20:51]–[21:01].
- Assunto sensível pode dar problema (nazismo — "pode dar problema, por ser um assunto sensível") [03-01 14:27]–[14:29].

## Exemplos do curso (resumo; lista completa em `references/exemplos-do-curso.md`)

- **Bom para modelar:** Not Satoshi (Clash Royale) — 11 vídeos, 6,86 mil inscritos, ~1 mês [01-02 01:41]–[01:47].
- **Não modelar:** Boring History — 64 vídeos (fala: "só 60"), 88,8 mil inscritos, 6 meses [01-02 02:58]–[03:39].
- **Exceção por dificuldade:** Build Maker — 6 vídeos, ~18 mil inscritos, mais antigo de 3 meses [01-02 06:56]–[07:03];
  Pixel to Publish (documentário de videogame) — 2 vídeos, ~1 mês [01-02 08:11]; WindBlast (motos) [01-02 10:11]–[10:31].
- **Achados no método grátis:** canal de 2ª Guerra com 1 mês, monetizado, 2 mil inscritos, ~1 milhão de views
  [03-01 10:24]–[10:32]; Fathom (navios e submarinos, voz robótica, edição simples com IA) — 3 semanas, 13
  vídeos, 5 mil inscritos, 700 mil views, vídeo em alta de 500 mil em 13 dias [03-01 11:42]–[12:55];
  Legado Esquecido (Brasil na 2ª Guerra, feito por IA) — 20 vídeos, 6 mil inscritos, 3 semanas, vídeo de 170 mil
  em 2 semanas [03-01 17:32]–[17:47].
- **Via Niche Finder (Nexlev):** Before America — 3 vídeos de 50/35/15 mil views há 1 mês (talvez canal
  resetado) [03-01 02:10]–[02:22]; resumo de mangá — 1 mês, 5 mil inscritos, vídeos de 60/40/40/30 mil
  [03-01 02:33]–[02:42] (na tela de [03:35] aparece o canal de manhwa Anderr, 5,11 mil inscritos, 53 vídeos).
- **Live 05-05:** vídeo de 5 dias com 1 milhão de views ("por que eu não pensei nisso antes desse cara?")
  [05-05 28:59]–[29:05].

## Erros comuns (avisos do professor)

- Tirar o nicho da cabeça / "atirar no escuro" → frustração: "isso é um erro que você vai se frustrar"
  [01-02 01:04], [11:21]–[11:29].
- Modelar canal com bons resultados mas antigo [01-02 02:22]–[03:39], [05:44]–[05:47].
- Achar que achou uma mina: "muito provavelmente, muitas pessoas já encontraram" [01-02 06:35].
- Pesquisar só o termo genérico ("história") [03-01 05:54]–[06:11].
- Escolher o primeiro canal que aparece na busca: a busca é para treinar o algoritmo [03-01 07:15], [24:07]–[24:23].
- Criar o canal antes de testar título e thumb [03-01 00:14]–[00:50].
- Copiar título (do canal ou do ChatGPT) ou traduzir o vídeo do gringo [03-01 20:05]–[20:25].
- Pegar os canais mostrados na aula [03-01 20:51].
- Ter pressa [03-01 21:24]–[21:36].
- Achar que documentário sai sozinho com IA: precisa saber estruturar e editar [01-02 08:19]–[08:47].

## Saída esperada

**No chat**, curto: diga qual você faria primeiro e, por nicho, os canais (3, salvo outro pedido) com link do canal **e links dos 3 melhores vídeos para modelar**, com o título inteiro e as views, idade, nº de vídeos, mediana, e um cuidado. Para o favorito, acrescente um título-teste e a linha de RPM. Mande uma imagem com as capas. Diga o que não foi feito (assistir, treinar a página inicial). Triagem, reprovados e motivos ficam no arquivo.

Arquivo `nicho_<tema>_<AAAA-MM-DD>.md` no lugar que a pessoa indicar, com:

1. Nicho genérico + lista de palavras-chave usadas e período do filtro.
2. Tabela de triagem (pode vir do CSV do script):

| canal | url | idioma | inscritos | nº vídeos | idade (dias) | mediana views | vídeo top (views, dias) | outlier top/mediana | tipo de thumb | voz/edição | consigo fazer? | veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

   Abra pelo veredito: **MODELA** só quando houver canal recente, poucos vídeos e tração verificável no recorte pedido. Se ninguém passar, diga **nenhum modelo validado nesta rodada**. Separe **referência de conteúdo** (estética, som, técnica) de **referência de formato vizinho** (outra proposta de público); nenhuma substitui evidência de demanda atual no recorte. Informe por que os mais próximos ficaram fora.
   Sempre com o **link do canal** (`https://www.youtube.com/channel/<UC…>`), não só o do vídeo: a pessoa pede o canal para abrir e estudar. Guarde o ID `UC…` no arquivo da mineração, porque o vídeo-referência pode sumir (privado ou removido) e aí o ID é o único jeito de reachar o canal.
   Canais com o mesmo nome (a marca tem um canal antigo grande e um novo): identifique pelo ID e diga qual é qual. O novo, com poucos vídeos e mediana alta, é o que o curso manda modelar [03-01 24:44]; o antigo grande não é referência [01-02 03:52].
3. Para o canal escolhido: vídeo em alta, títulos copiados, checagem do título traduzido no idioma de
   destino (o que achou), recorte adaptado ao país, e 3–5 títulos-teste + 1 rascunho de thumb (passo 2).
4. Lista de canais que treinaram o algoritmo (para continuar a busca depois).

CSV do script (`scripts/minerar_canais.py`), colunas: `palavras_chave, canal, url_canal, inscritos,
n_videos, n_videos_e_parcial, idade_dias, data_video_mais_antigo, views_totais, mediana_views, media_views,
top_views, outlier_top_mediana, top_titulo, top_url, hits_na_busca, veredito`. Ordenado: CANDIDATO →
"só se especializado" → "olhar" → "fraco" → DESCARTAR.

Teste real (15/12/2026, `--por-busca 15`, 25 s): 29 canais; 2 CANDIDATOS — El Lado Prohibido (28 vídeos,
28 dias, mediana 23 mil, top 109 mil, outlier 4.7) e É Difícil Acreditar (2 vídeos, 6 dias, mediana 1,2 mil);
BattleHUB em "olhar" (43 vídeos, 91 dias, mediana 4,6 mil, top 148 mil, 32.2x); Yarnhub, Der Legionär Español
etc. descartados como antigos. Arquivo: `references/exemplo_saida.csv`.

## Opinião (não é do curso)

- O `outlier = top ÷ mediana` e o corte `--min-mediana 1000` são critérios desta skill, para automatizar a triagem;
  o curso só diz "muita view", "muito acima da média". Ajuste o corte ao nicho (música e oração têm medianas
  diferentes de documentário).
- `--poucos-videos 30` também é desta skill: os exemplos "bons" do curso vão de 2 a 28 vídeos.
- O script usa datas **aproximadas** ("há 3 semanas" → data), então a idade tem erro de dias/semanas. Se a amostra atingir `--max-videos` (padrão 100) sem mostrar o vídeo mais antigo, trate a idade como **não confirmada**. O rótulo automático "DESCARTAR: canal antigo" nesse caso é triagem, não prova de que o canal é antigo; confira a aba Vídeos por "Mais antigo" antes de tirar essa conclusão.
- `inscritos` às vezes vem vazio (o YouTube nem sempre manda o número na aba Vídeos); confira no navegador.
- Os títulos podem vir traduzidos automaticamente para o inglês pelo YouTube; confira o título original no navegador.
- Abrir vídeos um a um pelo yt-dlp dispara "Sign in to confirm you're not a bot"; por isso o script só lê a
  busca e a aba Vídeos (fluxo leve). Não usa cookies nem login, coerente com [05-05 123:13].
- O script não substitui o treino do algoritmo nem o "consigo fazer?". Use-o para achar sementes e depois siga
  as Fases 2–4 no navegador.

## Fontes

- 01-01 — Introdução: público > algoritmo, aprender modelando (transcrição inteira, 00:00–11:05).
- 01-02 — "O que ninguém fala sobre modelagem no YouTube" (transcrição inteira, 00:00–13:47; quadros 01:41, 03:11).
- 03-01 — "Como REALMENTE minerar os melhores nichos" (transcrição inteira, 00:00–25:38; quadros 01:50, 02:20,
  03:35, 04:39, 11:43, 13:25, 14:51).
- 05-05 — Live de documentários com agente (trechos de mineração: 03:27–34:29, 80:49–85:00, 88:34–91:01,
  100:56–107:27, 121:58–124:28, 137:42–141:12, 167:46–174:00, 182:25–184:44; quadro do Niche Finder do Dark Planner).
- Notas: `../professor-youtube/references/aulas/{01-01,01-02,03-01,05-05}.md`.
