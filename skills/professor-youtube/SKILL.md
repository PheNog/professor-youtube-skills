---
name: professor-youtube
description: >-
  Porta de entrada do método do curso "Torne-se um Mago do YouTube" (36 aulas): resume tudo, cita a aula e o minuto e indica a skill professor-* certa para cada etapa. Use ao planejar, criar, titular, modelar ou revisar canal e vídeo do YouTube, ou quando a pessoa perguntar "o que o curso diz sobre X" e "por onde eu começo".
---

# Mago do YouTube — o método do curso

> Os caminhos `scripts/`, `references/` e `../` partem da pasta desta skill. Rode os scripts pelo caminho completo e salve os resultados na pasta de trabalho da pessoa. No Mac e no Linux, use `python3`.

Curso "Torne-se um Mago do YouTube" (professor do canal Mago do Algoritmo; 36 aulas, 6 módulos). Cada afirmação abaixo traz a aula e o minuto: `03-02 [16:43]` = módulo 03, aula 02, minuto 16:43. Detalhes, números e citações em `references/aulas/<aula>.md`.

Ao responder: diga a aula e o minuto; quando o curso não falar do assunto, diga isso e separe a sua opinião.

## Skills detalhadas por etapa (sob demanda)
Cada etapa do curso tem uma skill própria, com o passo a passo completo, os prompts copiados da tela e os números de cada aula. Este arquivo é o resumo e o índice: abra a skill da etapa antes de executar aquela etapa. Elas ficam nas pastas vizinhas (`../professor-<etapa>/SKILL.md`).

| Skill | Aulas | Para quê |
|---|---|---|
| `professor-minerar-nicho` | 01-01, 01-02, 03-01, 05-05 | Achar nicho e canal para modelar (tem script `minerar_canais.py`) |
| `professor-titulo` | 02-01, 02-02, 02-03 | Tema, subtema e estrutura; modelagem 1.0 e 2.0; A/B |
| `professor-capa` | 03-03, 04-03 | Modelar a capa: prompts, CapCut e checklist |
| `professor-roteiro` | 03-02, 03-05 | Engenharia reversa e roteiro narrado (tem script `baixar_transcricao.py`) |
| `professor-edicao` | 03-04, 04-04 | Template no CapCut, efeitos e visualizer com VEO3 |
| `professor-canal-setup` | 01-03, 03-06, 05-01 | Criar e configurar o canal; reset ou canal novo |
| `professor-contingencia` | 05-03, 05-05 | VPN, multilogin, e-mails e AdSense separados |
| `professor-metricas` | 01-04, 03-07, 06-03, 06-04, 06-05 | Ler o Studio e decidir o próximo passo |
| `professor-monetizacao` | 06-01 a 06-08 | Do zero à monetização, com a linha do tempo real |
| `professor-musica` | 04-01 a 04-09 | Canal de música, Suno/Mureka e Spotify |
| `professor-infoproduto` | 05-02 | Ebook, landing page e Kiwify num canal dark |
| `professor-automacao` | 05-04, 05-05 | Automações e documentário com agente de IA |
| `professor-revisor` | todas | Checklist final antes de publicar |

### Por onde começar
- **Não tem canal:** `professor-minerar-nicho` → `professor-titulo` → `professor-capa` → `professor-roteiro` → `professor-edicao` → `professor-canal-setup` → `professor-revisor`. O curso manda testar título, capa e vídeo antes de criar o canal.
- **Já tem canal:** peça o link e os números do Studio e comece por `professor-metricas`.
- **Vídeo pronto para postar:** `professor-revisor`.

### Ver um vídeo de referência
Use a skill `watch` (`../watch/SKILL.md`): ela mostra a tela e a fala com o minuto. Serve para ler capa, cortes, letreiros, ritmo e gancho do canal modelo. Só a fala, sem baixar o vídeo: `python ../professor-roteiro/scripts/baixar_transcricao.py <link>`.

## Revisar ou propor títulos para um canal
1. Leia os títulos atuais do canal com as views e o título inteiro da referência.
2. O desempenho real do canal pesa mais que a leitura da regra: antes de mandar mudar, veja se títulos parecidos com a referência já entregaram ali.
3. Modelagem 1.0 só existe quando a referência está em outro idioma; referência no mesmo idioma pede 2.0 (mesmo subtema, tema equivalente) (02-02 [00:32]; 02-03 [00:31]).
4. Busque no YouTube se o par tema + subtema já existe no idioma de destino e descarte os que existem; diga quais não foram checados (02-02 [09:29]).
5. Conte os caracteres com código, até ~70 (03-02 [16:43]).
6. Responda em tabela: título da referência inteiro, título proposto e motivo curto. Trocar o tema exige roteiro novo, porque o roteiro nasce do título (03-02 [20:09]).

## 0. A tese
- Esqueça o algoritmo: ele só entrega ao público o que o público quer, porque a plataforma quer prender gente. Agrade o público (01-01 [04:40]).
- Aprende-se praticando e MODELANDO o que já funciona, como quem aprende um idioma; canal é empresa, não renda passiva (01-01 [06:22], [08:18]).
- Com a produção ficando fácil (IA), quem se destaca é quem acha DEMANDA e faz bons títulos e capas: "thumb e título é o principal" (05-05 [90:05]–[90:32], [151:25], [167:28]).
- Não existe configuração secreta (01-01 [05:19]; 03-06 [19:29]). SEO/tags só importam em conteúdo de busca; o dark vive de página inicial e sugeridos (03-06 [02:05]).

## 1. Título: tema, subtema e estrutura (02-01)
O título é "a coisa mais importante para um vídeo viralizar", mais que a capa (02-01 [00:00]).
- **Tema**: a parte mais genérica ("Deus grego", "Gran Turismo 4", "Idade Média"). Puxa público, mas sozinho é genérico.
- **Subtema**: o ângulo novo que está VALIDADO e faz entregar ("Como morreu cada…", "Zerei … usando só carro barato", "Iceberg"). Canal que estoura repete o subtema e troca o tema (02-01 [03:40]–[04:29]).
- **Estrutura**: o resto ("O bizarro", "(Parte 1)", "15", emoji).
- O YouTube só "lê" tema + subtema; trocar só a estrutura ("Esses são os 8 recordes mais bizarros…") é o mesmo vídeo para ele e "provavelmente" não entrega se já existe (02-02 [05:16]–[06:38]). Peso certo dessa regra: é a experiência dele, dita no contexto da 1.0 (traduzir algo já feito no idioma); mesmo idioma funciona com modelo muito recente ("você seja o segundo canal", 04-02 [09:12]–[09:29]); no próprio canal repetir o título vencedor viralizou (06-06 [06:37]). Não venda como certeza: na prática (não é do curso), título bem próximo da referência também pode entregar, pelos vídeos sugeridos ao lado do vídeo grande.
- Até ~70 caracteres: depois disso o título é cortado na tela (03-02 [16:43]).
- Cada nicho tem o seu tipo de título; analise os que viralizaram no SEU nicho (03-02 [14:43]).

## 2. Modelagem 1.0 e 2.0
- **1.0 (a mais fácil e assertiva)**: título validado em outro país/idioma → traduzir e ADAPTAR o tema à cultura, sem tocar no subtema (futebol espanhol → brasileiro; máfia/Yakuza → crime organizado) (02-02 [00:32]–[04:29]). Pode-se polir a redação (fatos → hábitos) (02-02 [07:29]).
- **2.0**: quando a 1.0 já foi feita, manter o subtema e trocar o tema por um EQUIVALENTE da mesma categoria (futebol → Fórmula 1; Gran Turismo → Need for Speed; Idade Média → Ufologia "na bizarrice") (02-03 [00:31], [06:29]).
- Tema fora da categoria (atleta, Elden Ring "sem usar armas") só depois de validar com um vídeo; iniciante muda o mínimo (02-03 [02:36], [04:38]).
- Sempre pesquise se o par tema+subtema já existe no idioma de destino (02-02 [09:29]).
- Título novo = gatilhos de 2 títulos virais do nicho + ideia do ChatGPT; o ChatGPT dá ideias, nunca o título final (03-02 [16:03]–[17:25]).
- Só modele título NOVO performando agora (02-02 [06:59]; 02-03 [03:06]).
- No próprio canal: repetir o título/subtema do vídeo que viralizou fez o seguinte viralizar; quando cair, varie (06-06 [06:37]–[07:09]).

## 3. Mineração de nicho (01-02, 03-01, 04-02)
- Canal bom para modelar = RECENTE + POUCOS VÍDEOS + MUITO RESULTADO. Canal velho mostra a demanda de antes ("o nicho já está morto"); conteúdo difícil aceita canal mais velho, até ~6 meses (01-02; 03-01 [24:17]).
- Conta separada só para estudar: nicho genérico → palavras-chave (Nietzsche, Segunda Guerra, Taxa Selic, blues) → busca com filtro "Esta semana" → abrir ~4 vídeos e deixar tocando 8–10 min → a página inicial passa a recomendar canais do nicho (03-01 [04:56]–[17:18]).
- Primeiro canal: ache um gringo com resultado recente e traga para o seu idioma; confirme buscando o título traduzido (03-01 [11:48], [24:57]). Mesmo idioma só com modelo muito recente (04-02 [09:16]).
- Pergunte: eu consigo fazer igual ou melhor? não vou enjoar em uma semana? (03-01 [15:15]). Micronichar o modelo é recomendado (04-02 [06:11]).
- Atalho pago: Nexlev (Niche Finder, ~R$ 80/mês), opcional (03-01 [01:22]).
- Não use canais mostrados em aula/publicamente: o nicho satura (03-01 [20:45]).
- O VÍDEO a modelar é o que se destacou muito acima da média do canal, de preferência num canal pequeno; ao modelar um canal, aparecem vizinhos do mesmo nicho para modelar também (06-05 [09:37]–[10:04]).
- Canal recente é o melhor SINAL de demanda, não um fim: "você precisa fazer um conteúdo que tem demanda" — mesmo nicho e estilo, ângulo diferente ou outro país. Exceção: quando você mesmo é a demanda (05-05 [169:44]–[170:32], [183:28]).
- Mineração automatizada (sem conta logada): use os scripts da `professor-minerar-nicho` (`minerar_canais.py`, `varrer_nichos.py`, `varrer_leve.py`, `minerar_shorts.py`). Entregue sempre o link do canal (`/channel/<id>`) e o nome exato, idade, nº de vídeos, inscritos, mediana e o vídeo que estourou com o título inteiro; existem canais com o mesmo nome. Os títulos podem vir traduzidos: confira o original na página antes de citar. Antes de modelar, confira se o vídeo ainda está no ar.
- Buscar um ESTILO VISUAL (não um tema): rode buscas com e sem filtro de data, baixe `https://i.ytimg.com/vi/<id>/mqdefault.jpg` dos vídeos com views relevantes, monte folhas de contato numeradas (PIL, 6×5 de 320×180) e varra com visão; depois leia só os canais dos números que batem. Se nenhum canal recente usa o estilo, diga isso e proponha modelar título/capa de um canal validado com o estilo como diferencial (opinião, o curso não trata).
- Nicho infantil: o curso só diz para marcar "conteúdo para crianças" apenas quando o vídeo é só para criança (03-06 [10:10]–[10:43]); que "para crianças" desliga comentários e anúncios personalizados (RPM menor) é opinião, não do curso. Palavras-chave em pt, en e es (historinha, histórias para dormir, música infantil, bíblica, cores, animais, dinossauros, bedtime stories, nursery rhymes, cuentos); filtre ≥ 3 min (músicas infantis são curtas) e descarte estúdios grandes (Pinkfong, RooRoo).
- Niche Finder próprio (agente): "primeiro vídeo do canal há ≤ 1 semana e performando muito acima da média", em pt/fr/de/en/es; ou "canais criados há duas semanas já monetizados" (05-05 [04:59]–[05:46], [106:58]).

## 4. Engenharia reversa + roteiro (03-02, 03-05)
- Antes de criar o canal, refaça 1+ vídeo completo (título, capa, roteiro, edição) e veja se fica no nível do modelo (03-02 [00:45]).
- Liste TODOS os elementos do canal modelo: estilo de capa, duração, voz, efeitos, cadência de imagens, música, legenda — e reproduza tudo, mirando fazer melhor (03-02 [02:46]–[10:19]). Modelar todos os elementos faz o algoritmo achar o público cedo (03-07 [04:08]).
- No começo, a duração do modelo; nada "tirado da cabeça" até ter feeling (03-02 [03:29]–[04:10]).
- Ordem: TÍTULO → CAPA → ROTEIRO → VÍDEO; o roteiro nasce do título (03-02 [20:09]).
- Roteiro: transcrição de um vídeo do modelo → "Analisa o estilo narrativo desse roteiro" → "Faça um roteiro com esse estilo narrativo acima, sobre esse tema: <título>. Quero que tenha N mil caracteres dividido em partes de 5000 … não divida em seções, capítulos ou subtítulos … Comece com uma introdução de 600 caracteres que instigue a pessoa a continuar assistindo" (03-02 [20:09]–[22:49]; 03-05 [00:47]).
- ~1.000 caracteres ≈ 1 min de narração (10 mil ≈ 10 min; 20 mil ≈ 20–24 min) (03-05 [01:37]).
- Leia o roteiro enquanto copia, só para pegar absurdos (03-04 [11:56]).
- Narração: SRT → CapCut "texto em fala" → Audacity "truncar silêncio" (03-02 [24:17]–[26:23]). Vozes melhores: ElevenLabs (~R$ 15/vídeo de 20 min), Minimax (~R$ 5), Dark Planner (ilimitada) (05-05 [16:49]–[18:44]).
- Duração: documentário com roteiro 20–40 min; música 1 h+; < 8 min "não compensa"; 11 min já baixa o RPM (05-05 [80:49]–[84:51]).
- Gancho estilo dossiê (05-05 [131:00]–[132:09]): data + lugar + hora → cena física tensa → mistério → virada paradoxal ("não foi uma bala, foi um livro de contabilidade") → nome → promessa. CTA de inscrição no meio e fecho de série ("o próximo dossiê já está sendo aberto") (05-05 [189:38]–[194:21]).

## 5. Capa (03-03, 04-03)
- Modele uma capa que deu certo (pode ser de outro canal do nicho, que combine com o título), mudando pessoas/elementos: "pode ficar parecido, só não seja a mesma coisa" (03-03 [01:36], [07:55]).
- Simples: "analise o estilo gráfico dessas thumbnails" → "gera uma imagem 16:9 nesse estilo, com este título, esta cena"; refinar (menos gente, mais limpa) (03-03 [03:09]–[04:46]).
- Complexa: cada elemento com fundo verde (personagem, cartão com números, fundo) e montagem no editor (03-03 [08:41]–[16:34]).
- Canto inferior direito fica sob a minutagem: nada importante ali (03-03 [14:59]).
- O estilo gráfico pode mudar; o que se modela é a composição e os elementos: ele refez a capa do Tucci (youtuber real com notas) em ANIME com outro personagem (03-03 [00:00]–[00:49]). Para canal com estilo próprio (ex.: giz de cera), modele a fórmula da capa vencedora (enquadramento, emoção, presença/ausência de texto) desenhada no estilo do canal.
- Teste de capa para canal novo: A/B do MESMO episódio com dois modelos diferentes (um por canal-fonte), para comparar só a modelagem. Personagem fixo: gere primeiro uma folha com ele de frente, de lado e de perto, e anexe essa folha em toda capa e cena; é o que mantém a mesma cara.
- Mantenha o mesmo padrão visual sempre; o canal que mudou a estética caiu (04-03 [06:21], [20:22]). Teste uma variável por vez dentro do padrão (06-03; 06-05).

## 6. Edição e template (03-04, 04-03, 04-04)
- Reproduza os elementos do modelo (fundo desfocado, zoom lento, filme antigo, música baixa em loop) e salve um TEMPLATE; nos próximos só troque narração e imagens (03-04 [04:39]–[06:16]).
- Repetir imagem dentro do vídeo pode; repetir imagens/músicas entre vídeos, não (conteúdo repetitivo) (03-04 [05:25]; 04-02 [06:11]).
- Dark simples: o público liga para roteiro/tema, não para edição cara; "o mais simples possível dentro do que o público quer ver" (03-04 [13:29]–[14:15]). Mas mais valor agregado = vida útil maior (03-04 [13:29]; 04-04 [02:34]).
- Animação com IA: primeiro a imagem, depois os ângulos, depois animar com prompt curto e câmera fixa (04-04).
- Canal de história com imagem fixa estava caindo por "conteúdo falso" (04-04 [02:34]). Nunca imagem 100% parada (01-03 [08:13]).
- Intro bem mais editada (ex.: 40% de motion graphics), resto mais simples (10–20%) (05-05 [120:28]–[122:02], [133:28]).
- Estética fixa, mas NENHUM vídeo idêntico ao outro: "o problema que o YouTube tem com canal feito com IA é que todos os vídeos são exatamente a mesma coisa" (05-05 [61:01]–[62:07]). Fontes/créditos e a pasta do processo ajudam na contestação (05-05 [162:02]).
- Agente editor (Hermes/Claude): referências (link + prints + explicação) → "disseque o estilo, não faça nada ainda, só guarde" → lapidar; o agente divide o roteiro em blocos e escolhe a mídia (IA, Pexels, YouTube via yt-dlp, foto do Google, Remotion) e confere imagem × fala (05-05 [40:59]–[76:35]).
- Vídeo de terceiros só se você adiciona algo (react, documentário montado) (05-05 [46:34]; 01-03 [25:27]).

## 7. Métricas (01-04, 03-07, 06-xx)
- views = impressões × CTR. Primeiro sinal de vida: impressões (01-04 [00:35]; 03-07 [04:08]).
- CTR depende do nicho (3,5% normal num, < 7% ruim noutro); muito baixa = < ~1–1,5% → olhe tema, título e capa; abaixo da média do canal → troque título/capa no começo (01-04 [01:35], [04:42]).
- CTR alta não garante entrega: o painel mostra a média de camadas de público (01-04 [06:14]–[08:29]). O vídeo que mais trouxe inscritos tinha CTR 3,6% (06-07).
- A métrica que mais importa depois das views é a DURAÇÃO MÉDIA (não a %): é o que a plataforma quer e sobe o RPM (ele foi de ~8 para ~16 min e de R$ 8 para R$ 15–16 de RPM) (01-04 [03:40], [10:29]).
- O conteúdo tem de entregar o que título e capa prometem, senão a retenção cai (01-04 [14:06]).
- A métrica que decide é VISUALIZAÇÃO; CTR cai quando o vídeo vai ao público geral (06-07 [02:22]–[03:27]; 06-04 [05:19]–[05:57]).
- Sinais de que engrenou: views das últimas 48 h maiores que as do dia anterior, vídeo novo sobe na 1ª hora, inscritos > nº de vídeos nos primeiros 10–20 (06-03).
- Oscilação é normal (10 mil → 4 mil num dia); vídeo que zera em 24 h pode ser teste em ondas; avalie por retenção e CTR, não por curtidas (05-05 [149:34], [153:28]–[157:49]).

## 8. Do zero à monetização (03-06, 03-07, 06-01…06-08)
- Use a conta de estudo como canal; nome que diga o subnicho; verifique o telefone (sem isso não entrega direito nem aceita capa) (03-06).
- Comece já na frequência que vai manter (03-06 [17:28]). Teste com ~30 vídeos (03-06 [04:07]); 45 vídeos em 45 dias antes de julgar (06-03); 60 vídeos longe de monetizar → pode abandonar (06-06).
- Zero impressões no começo é normal; primeiro canal: 45–60 dias (03-07 [06:13]–[07:14]).
- Deu certo, repita (mesmo título/subtema do vencedor fez o próximo viralizar); não deu, tente mais uma vez; falhou de novo, abandone (06-06; 06-07). Micronichar no vencedor (06-04).
- Não mude o conteúdo de um canal com menos de 3–4 meses (06-05). Nunca revele seu canal dark: público errado mata o algoritmo (06-01; 06-07).
- Canal de IA simples costuma render ~6 meses e cair → abrir outro nicho (03-04 [12:43]).
- Dois tipos de crescimento: (a) grande entrega que monetiza em 10–20 dias (em geral uma vez só); (b) devagar, 2–3 meses — o mais comum e "não é flopado" (06-05 [01:44]–[06:39]).
- Requisitos: 500 inscritos + ~3 mil h → 1ª monetização (membros, Supers; já cria o AdSense); 1.000 + 4.000 h → anúncios (06-06 [00:59]–[01:37]). AdSense ≈ 3 dias úteis + análise 2–3 dias + PIN pelo correio (06-06 [04:50]–[06:04]).
- Recusa por "conteúdo reutilizado" acontece em 2 de cada 3 canais na 1ª tentativa: conteste com vídeo mostrando o processo (01-03 [03:36]–[05:39]; 05-05 [63:11]–[64:53]).
- Canal com público errado ou desmonetizado: quase sempre criar canal novo; resetar só canal monetizado/abandonado ou para remonetizar (mover para conta de marca de teste zera os dados demográficos; antigos não listados; desligar "notificar inscritos"; 1 semana consumindo o nicho novo) (05-01).
- Renda além do AdSense: ebook low ticket (R$ 27,90 + 2 order bumps) vendido no próprio canal dark, com nome na mesma estrutura dos títulos do canal e texto na linguagem do roteiro; CTA orgânico no roteiro + link na descrição/fixado; vende desde o 1º viral, sem monetizar (05-02).
- Contingência: VPN paga com IP no Brasil (risco ≤ 4 no Scamalytics), um perfil de navegador antidetecção por rede, contas novas por chip/4G, máx. 2 canais por e-mail, ~3 canais por AdSense; 3º canal monetizado → AdSense novo (MEI/parente). Um canal punido derruba o alcance dos irmãos de AdSense (05-03; 05-02 [25:02]).
- Música: Suno ficou inviável para canal (20 downloads/mês); Mureka (US$ 10, 500 músicas, direito comercial) para vocal; prompt e letra pelo ChatGPT a partir do título do canal modelado, lapidados na conversa; 30 min ≈ 8–10 músicas (04-08; 04-09).
- Responder comentários: a pessoa volta ao vídeo e dá feedback (um comentário sobre a capa fez voltar à capa antiga, que performou melhor) (04-08 [41:26]–[43:57]).
- Automação: dissecar o processo e ensinar o agente parte por parte (músicas, montagem, postagem) até virar uma skill; título e capa continuam com o humano; usar API quando for barata, navegador quando for cara; programar no máximo 5–10 vídeos por vez. Desmonetização vem de conteúdo sem valor, não de automação (05-04 [40:28], [94:15], [143:49]).
- Mineração com ferramenta: hoje ele usa um Niche Finder (API do YouTube) para canais recentes acima da média e para pesquisar os títulos de um canal bom em vários idiomas; ferramentas que muita gente assina (Dark Planner) servem para estudar, não para modelar (05-04 [164:52]; 05-02 [55:34]).
- Caso real do curso: canal de jazz noir (Gotham's Lounge), modelado num canal de 12 dias/12 vídeos: 10 vídeos/56 inscritos → 32 vídeos/298 inscritos/4.000 h (28/05) → 50 vídeos/1.033 inscritos (~55 dias) → R$ 6.103 em ~2 meses, RPM ~R$ 15 (06-03…06-08).

## Checklist de revisão
Título
- [ ] Tem tema e subtema identificáveis? O SUBTEMA é de um título validado e recente do nicho? (02-01)
- [ ] O par tema+subtema ainda não existe no idioma? Se a diferença for só de estrutura, o YouTube lê como o mesmo vídeo (02-02 [05:29]) — é risco, não certeza; confira o desempenho real de títulos parecidos no canal antes de mandar mudar.
- [ ] Mudança é a mínima: 1.0 (adaptar à cultura) ou 2.0 (tema equivalente)? (02-03 [04:38])
- [ ] Cabe em ~70 caracteres? (03-02 [16:43])
- [ ] Veio de um vídeo recente que performou muito acima da média do canal dele? (06-05 [10:04])
- [ ] Se o canal já tem um título vencedor, este repete o subtema dele? (06-06 [06:37])
- [ ] Usa os gatilhos que viralizam NESTE nicho? (03-02 [13:19]–[14:43])
Capa
- [ ] Modelada de uma capa vencedora, com elementos trocados (não idêntica)? (03-03 [07:55])
- [ ] Mesmo padrão visual do canal? (04-03 [20:22])
- [ ] Nada importante no canto inferior direito? (03-03 [14:59])
- [ ] Ilustra o título; 16:9 sem bordas? (03-03 [07:07])
Roteiro e vídeo
- [ ] Nasceu do título e entrega o que título e capa prometem? (03-02 [20:09]; 01-04 [14:06])
- [ ] Intro curta que instiga a continuar (~600 caracteres)? (03-02 [22:09])
- [ ] Duração e elementos iguais aos do canal modelo (ou melhores)? (03-02 [03:29], [05:33])
- [ ] Sem imagens/músicas repetidas de outros vídeos? (03-04 [05:25])
- [ ] Gancho concreto (data, lugar, cena, mistério, virada) e intro com a edição mais caprichada? (05-05 [131:00], [133:28])
- [ ] Não é idêntico aos anteriores do canal (estrutura, edição)? (05-05 [61:25])
Depois de publicar
- [ ] Teve impressões? CTR na média do nicho? Duração média subindo? (01-04)
- [ ] Repetir o que deu certo; descartar o que falhou duas vezes (06-07)

## Índice das aulas (references/aulas/)
Módulo 01 — Comece por aqui
- 01-01 Qual é a abordagem do curso? · 01-02 O que ninguém fala sobre modelagem · 01-03 Tudo antes de começar (FAQ) · 01-04 Métricas que importam
Módulo 02 — Método Mago do YouTube
- 02-01 Tema, subtema e estrutura · 02-02 Modelagem 1.0 · 02-03 Modelagem 2.0
Módulo 03 — Criando um canal do zero
- 03-01 Minerar nichos · 03-02 Engenharia reversa + roteiro · 03-03 Thumbnails e imagens · 03-04 Edição + template · 03-05 Recapitulação · 03-06 Criação e configuração do canal · 03-07 Conclusão
Módulo 04 — Canal de música e Spotify
- 04-01 Spotify · 04-02 Minerar nichos de música · 04-03 Canal de música · 04-04 Vídeos animados (Veo 3) · 04-05 Perfil no Spotify · 04-06 Painel de artista · 04-07 Monetizar no Spotify · 04-08 Concorrentes da Suno (live) · 04-09 Mureka
Módulo 05 — Avançado
- 05-01 Resetar canal e mudar nicho · 05-02 Ebook, landing page, infoproduto (live) · 05-03 Contingência (VPN, multilogin, AdSenses) · 05-04 Automações com IA: agente, bot de música, Niche Finder (live) · 05-05 Documentários com automação e agente (live)
Módulo 06 — Do zero até a monetização
- 06-01 Novo projeto · 06-02 Canal e 1º vídeo · 06-03 1ª semana · 06-04 2ª semana · 06-05 4 mil horas · 06-06 1ª monetização · 06-07 Monetizado · 06-08 Quanto pagou
