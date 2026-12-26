---
name: professor-musica
description: >-
  Planeja, monta ou revisa um canal de música com IA no YouTube e a distribuição no Spotify: nicho, gerador, prompts, capa, vídeo e distribuidora (módulo 04 do curso). Use ao pedir "quero um canal de música", "Suno ou Mureka?", "faz o prompt dessa música" ou "como coloco no Spotify".
---

# Professor de Música: canal de música com IA no YouTube e no Spotify (módulo 04)

> Os caminhos `scripts/`, `references/` e `../` partem da pasta desta skill. Rode os scripts pelo caminho completo e salve os resultados na pasta de trabalho da pessoa. No Mac e no Linux, use `python3`.

Reproduz o que ensinam as aulas 04-01 a 04-09 do curso "Torne-se um Mago do YouTube" (professor do canal/Instagram "Mago do Algoritmo"). Cada afirmação traz a aula e o minuto: `04-05 [15:16]` quer dizer módulo 04, aula 05, minuto 15:16. Nas telas, o minuto aproximado vem com `tela`. O que não está no curso fica na seção **Opinião (não é do curso)**. Quando o curso não fala de algo, diga isso.

Notas de cada aula: `../professor-youtube/references/aulas/04-0N.md`.

Extras desta skill:
- `references/canal-youtube.md`: minerar o nicho, fazer a engenharia reversa, capa, título, montagem no CapCut e o visualizer animado (VEO3).
- `references/geradores.md`: Suno, Mureka e os concorrentes testados na live, com planos, preços, direitos e o veredito; mais como comparar geradores com um teste justo (não é do curso).
- `references/prompts.md`: todos os prompts e pedidos mostrados na tela, copiados ao pé da letra.
- `references/spotify.md`: distribuidoras, o passo a passo da ONErpm, o painel Spotify for Artists e a monetização.

## Quando usar
- A pessoa quer abrir, modelar ou revisar um canal de música no YouTube, inclusive decidir entre faixas próprias, faixas geradas e curadoria de terceiros.
- A pessoa quer levar as músicas desse canal para o Spotify e as outras lojas, pegar o painel de artista ou entender quanto isso paga.
- A pessoa quer escolher um gerador de música (Suno, Mureka etc.) ou montar prompts de estilo e letra pelo método do curso.
- Para vídeo narrado, use a skill `professor-youtube`.

## Entradas
- O gênero ou nicho desejado, ou um canal de referência (link).
- O idioma do canal e o idioma do público.
- Se já existe canal com views: isso decide se é hora de ir para o Spotify (04-03 [21:41]; 04-05 [00:00]).
- O gerador e o plano que a pessoa já tem (Suno, Mureka), porque o plano muda o formato de download e os direitos.

## Passo a passo — YouTube (canal de música)
1. **Conta nova para treinar o algoritmo.** Pesquise a palavra-chave do gênero (exemplo: "EDM") e filtre por "Esta semana". Abra uns 5 vídeos do nicho, deixe tocando 5 a 10 min, feche e volte à página inicial (04-02 [00:00]–[02:01]).
2. **Cace canais recentes que estejam dando certo**: poucos vídeos, pouco tempo de vida, muitas views (04-02 [02:09]–[04:10], [05:11], [07:25]). Use `professor-minerar-nicho` para validar idade, tamanho e desempenho. Busque em duas rodadas: termos da cena no idioma local para achar o som exato; gênero vizinho + situação de escuta (treino, rave, foco etc.) para achar formatos. Não agrupe gêneros só pela grafia nem trate um set antigo com muitas views como canal novo estourado. Identifique separadamente a referência sonora e a referência de formato. Canal de música por IA pode ter o aviso "conteúdo sintético alterado" (04-02 [01:09]).
3. **Escolha como diferenciar**: microniche o modelo (exemplo do curso: "música eletrônica gospel") ou leve para outro idioma. No mesmo idioma, o curso recomenda um modelo bem recente; para ele, dois meses "já é um pouco antigo" (04-02 [06:11], [08:07]–[09:29]). **Aplicação (não é do curso):** sem modelo no gênero exato, procure um formato recente com a mesma função para o ouvinte. Mantenha essa promessa e teste o som próprio num piloto; a tração do estilo vizinho valida o formato de origem, não o novo som. Para público amplo, use um guarda-chuva fiel no título/capa (ex.: mix pesado pra treino), ponha os subgêneros na descrição/tracklist e ordene as faixas por progressão de energia. Não venda toda a mistura como um gênero específico se não for.
4. **Engenharia reversa, elemento por elemento**: duração (1 h → 1 h), capa (P&B → P&B), imagem do vídeo, espectro, gênero. Você pode pôr a sua estética, mas sem mudar a estrutura (04-03 [00:00]–[00:37]).
5. **Teste antes de criar o canal**: faça as músicas, a capa, o título e o vídeo. Se não sair bom, pule para o próximo nicho (04-03 [01:09], [09:25]–[09:45]). **Decisão operacional (não é do curso):** se o objetivo é construir público para um catálogo próprio, teste com esse catálogo desde o piloto. Antes de montar o mix inteiro, ouça algumas faixas lado a lado com a referência e confira os elementos que definem o gênero (timbre, andamento, viradas e energia). Use a duração dos mixes que performaram; não estique o primeiro vídeo só para bater uma meta de horas.
6. **Gere as músicas** no serviço que a pessoa pediu; Suno e Mureka são exemplos do curso. Para comparar geradores ou estilos, siga o teste de `references/geradores.md`. Login e pagamento são sempre da pessoa. Só diga que gerou quando o arquivo de áudio existir. A letra sai do ChatGPT e o estilo vai no campo Style. Faça músicas suficientes para a duração: cerca de 20 para 1 h, 8 a 10 para 20–30 min (04-03 [01:25]–[04:10]; 04-09 [07:00]).
   **Cuidados (não é do curso):** quem julga o som é o ouvido da pessoa, então mostre 1 ou 2 faixas nomeadas pela variante antes de fazer o lote. Confira o limite de downloads e o direito comercial do plano: gerador com teto baixo de downloads não sustenta canal, mesmo que soe bem.
7. **Faça a capa** a partir de prints das capas do modelo, analisados no ChatGPT/Gemini e depois gerados. Ajuste no CapCut e exporte com "Exportar quadro parado" (04-03 [06:21]–[13:44]; detalhes em `references/canal-youtube.md`).
8. **Monte o vídeo** no CapCut: imagem + movimento (espectro em chroma key, efeito pêndulo, CD girando ou visualizer animado), com as músicas em sequência. Isso vira o template do canal (04-03 [15:07]–[18:58]; 04-04).
9. **Faça o título**: "Analisa esses títulos e me gera sugestões de títulos no mesmo estilo". Depois confira em "Em alta" os gatilhos dos vídeos que deram certo e troque palavras (04-03 [19:08]–[21:48]).
10. **Crie o canal** na mesma conta que você usou para treinar o algoritmo. Gere descrição e tags no ChatGPT e poste todo dia, ou dois por dia, até pegar views (04-03 [21:48]–[22:40]).
11. **Responda os comentários**: isso cria comunidade, a pessoa volta ao vídeo e você ganha feedback. Uma crítica fez o professor voltar à capa antiga, que performou melhor (04-08 [43:30]–[44:30]).

## Passo a passo — Spotify (e demais lojas)
1. **Só depois que o canal pegar views.** "Você não vai criar o Spotify logo no começo, porque pode ser que esse canal seu não pegue view" (04-03 [22:44]).
2. **Escolha a distribuidora.** Ele indica a ONErpm para quem começa, porque é grátis. Contou a experiência dele com DistroKid e Symphonic (04-05 [00:30]–[06:30]; veja `references/spotify.md`).
3. **Crie a conta de artista na ONErpm** com o MESMO nome do canal do YouTube e ligue o YouTube e o Instagram. Canal com views ajuda na aprovação (04-05 [07:00]–[08:00]).
4. **Suba a faixa**: WAV, nome da música (sem nome genérico), artista = nome do canal (na 1ª vez, perfil novo no Spotify e na Apple; depois, sempre o mesmo), gênero primário e secundário, idioma, label, código gerado pela distribuidora, letra, capa 3000×3000, mundo todo, data, prévia do TikTok no refrão, todas as lojas, e então "Distribute" (04-05 [08:30]–[15:16]).
5. **Espere**: cerca de 7 dias de revisão (se aprovar de primeira) e mais uns 3 dias até o Spotify, ou seja, ~10 dias (04-05 [15:16]–[16:00]).
6. **Ponha o link do Spotify em tudo**: descrição do canal, descrição dos vídeos, comentários, respostas a quem pede a música (04-05 [16:00]–[16:30]; 04-07 [01:30]–[02:00]).
7. **Reivindique o painel** em artists.spotify.com: Get Access › artista › conta comum do Spotify › escolher o perfil criado pela distribuidora › provar a posse com o canal do YouTube (04-06 [00:00]–[01:00]).
8. **Acompanhe as playlists algorítmicas** (Rádio, Mixes, Smart Shuffle) no painel. Elas só recomendam quando você alimenta o Spotify com público (04-07 [00:00]–[02:00]).

## Prompts (resumo; texto integral em `references/prompts.md`)
- Letra: "Faça uma letra de Deep House em inglês". Depois, "faz outra letra", que pode ter tema: triste, feliz, verão, praia, Natal, "igual a letra de tal artista" (04-03 [01:28]–[04:52]).
- Estilo no Suno, no exemplo dele: só `deep house` (04-03 [03:01], tela). "Você pode detalhar o máximo possível" e misturar palavras-chave para variar (04-03 [03:01], [14:08]).
- Método atual, para qualquer gênero: cole o título do vídeo modelado + "faz um prompt e uma letra de uma música nesse estilo. quero que seja um jazz animado com letras cristãs em pt-br" + "quero o prompt em inglês e a letra em ptbr". Se o prompt ficar grande: "prompt ta mt grande, quero mais resumido" (04-09 [05:00]–[06:30], tela).
- Para lapidar: "ficou muito animado, muito instrumentos, muita confusão e muito rápido. melhor isso, quero um pouquinho mais calmo" (04-09 [09:30], tela). Para seguir no mesmo padrão: "Faz outra" (04-09 [07:30]).
- Opcional (ele não usa): "faz um prompt geral pra eu te mandar toda vez que eu quiser uma musica nesse mesmos padrões" (04-09 [11:00], tela).
- Capa: "Analisa o estilo gráfico dessas thumbnails". Depois: "gera uma imagem nesse estilo (sem o texto) quero que seja uma mulher próxima da camera com a imagem totalmente em preto e branco". Se não sair bom, mande a capa modelo baixada com "faz essa imagem, mas troca a aparência da mulher" (04-03 [06:46]–[10:21]).
- Visualizer: "Faça uma imagem de uma mulher com um set de dj na frente dela tocando em uma varanda de um prédio em Nova York, faça a câmera de frente pra ela, na proporção 16:9". Depois, "Gere essa imagem em outro ângulo, como por exemplo, com um close próximo do rosto da mulher". Para animar no Veo 3: "faça a mulher dançando enquanto toca o aparelho de DJ, quero que a câmera fique fixa" (04-04 [01:30]–[08:30]).

## Regras e números
- **Duração e quantidade**: uma música de IA tem ~3 min, então 1 h ≈ 20 músicas (ele chega a dizer 30 em [00:59] e corrige para 20 em [03:48]); 20 min ≈ 8–10; 30 min ≈ 8–10 (04-03 [03:40]–[04:05]; 04-09 [07:00]). Na prática ele faz ~10 por vídeo de ~1 h (04-09 [08:00]). Cada geração dá 2 faixas (04-03 [03:27]; 04-09 [07:00]).
- **Prompts por vídeo**: 5 a 6 prompts para 10 a 15 músicas, repetindo um ou outro (04-08 [48:00]–[48:30]).
- **Repetição**: nunca as mesmas músicas em todo vídeo só trocando a ordem ("conteúdo repetitivo, conteúdo com pouco esforço"). Monte um pacote (~200; até 500 por mês num canal só) e alterne com músicas novas (04-02 [06:28]–[07:23]; 04-03 [02:20]–[02:57]). Reusar só 50–70 músicas "não dá problema por enquanto", mas cansa o público fiel (04-08 [51:00]–[52:00]).
- **Mesma letra ou músicas parecidas**: separe as duas, uma no começo e outra no fim. Num vídeo de 1 h–1h30 ninguém lembra; num de 34 min é problemático (04-08 [47:30]–[48:00]; 04-09 [12:30]–[13:30]). Se as duas versões saem parecidas, ele escolhe uma (04-08 [47:30]).
- **Imagem nunca 100% estática**: "Eu só não recomendo você deixar uma imagem fixa" (04-03 [06:14]). Em 28/04 a imagem fixa com música ainda monetizava, mas canais de HISTÓRIA com imagem fixa caíam por "conteúdo falso" (04-04 [02:30]–[03:00]).
- **A estética manda mais que o título** em canal de música. Mantenha o padrão visual (a "consistência algorítmica"). O canal modelo mudou a estética e caiu para ~600–800 views (04-03 [06:59], [19:27]–[20:36]).
- **Formato de download**: MP3 serve para o YouTube; WAV para distribuir (04-03 [14:19]–[14:37]; 04-05 [09:00]). No Mureka de US$ 10 só sai MP3 (04-09 [12:00]).
- **Spotify paga** ~US$ 1 por 1.000 streams "pra música brasileira" (04-01 [01:29]–[01:46]).
- **Prazos**: revisão da ONErpm ~7 dias + ~3 dias até o Spotify ≈ 10 dias (04-05 [15:30]–[16:00]). Prazo de pagamento e saque: o curso não fala.
- **Meta**: com 20–30 mil ouvintes mensais, no mínimo, a renda do Spotify é "muito mais constante que o YouTube" (04-07 [02:00]).
- **RPM no YouTube**: vídeo curto de música paga pouco. Vídeo longo (1 h) com público gringo, americano ou europeu, paga bem e "dá pra viver só com o canal" (04-01 [00:22]; 04-02 [02:46]–[02:58]; 04-03 [23:21]–[23:35]).
- **Direitos e licença**:
  - Suno sem Pro não pode monetizar no YouTube nem no Spotify (04-03 [02:06]).
  - No Suno, os direitos vêm no DOWNLOAD, não na geração. Baixar por extensão ou gravar a tela não dá direitos (04-08 [70:00]–[70:30]).
  - Gerador sem direito comercial não serve (04-08 [20:00], [32:30]).

## Ferramentas comparadas (detalhes em `references/geradores.md`)
| Ferramenta | Preço visto na aula | Músicas | Direitos comerciais | Veredito do professor |
|---|---|---|---|---|
| Suno Pro (nov/2025) | R$ 24/mês (cobrança anual; R$ 40 riscado) | 2.500 créditos ≈ 500 | Sim, para as músicas feitas no plano | Usado até mudar (04-03 [02:14], tela) |
| Suno depois da mudança | ~R$ 50/mês | só 20 downloads/mês | Vêm no download | "Inutilizável" para canal de música (04-09 [00:00]) |
| Suno Studio | ~R$ 150/mês | — | — | Alternativa cara, a confirmar (04-08 [69:30]–[71:00]) |
| **Mureka Pro** | US$ 10/mês (anual US$ 8, que ele não recomenda) | 5.000 Gold ≈ 500 | Sim, "Full commercial rights" | O escolhido; vocal estilo Gorillaz melhor que o do Suno (04-08 [15:00], [22:00], [33:00], [52:30]; 04-09) |
| MusicFul | R$ 69,98 (sem direitos) / R$ 134,99 / R$ 269,99 | 3.200 créditos ≈ 200 (15 créditos/música) | Só a partir de R$ 134,99 | Caro, descartado (04-08 [20:00]–[21:30]) |
| EasyMusic.ai (provável; tela [32:18]) | R$ 70 | 1.000 créditos, até 200 | Só no anual/premium (R$ 160) | Caro, descartado (04-08 [32:00]–[32:30]) |
| Google Flow Music | US$ 8/mês | 3.000 créditos ≈ 600 | Nenhum plano fala; ele "acredita" que sim | Ruim com vocal e "timbres que não existem"; descartado (04-08 [34:00]–[35:00], [57:30]) |
| Stable Audio | — | — | — | "Terrível", descartado (04-08 [10:00]) |
| Mozart AI | — | — | — | Citado, não testado (04-09 [00:30]) |

O Suno soa mais "real" no jazz instrumental, por causa do ruído. O Mureka é "limpo demais", mais "cara de IA" (04-08 [58:00]–[64:30]).

## Erros comuns (segundo o curso)
- Criar o canal com o primeiro modelo que achou, sem estudar o nicho: "o canal não entrega e você desiste" (04-02 [04:10]).
- Modelar canal antigo no mesmo idioma (04-02 [09:05]–[09:29]).
- Mudar a estética das capas no meio do caminho (04-03 [20:16]–[20:36]).
- Repetir as mesmas músicas em todos os vídeos (04-02 [06:39]; 04-03 [02:37]).
- Deixar a imagem totalmente parada (04-03 [06:14]).
- Gerar o vídeo direto do prompt de texto. O certo é gerar primeiro a imagem e depois animar (04-04 [04:50]–[05:00]).
- Usar prompts gigantes "de influencer": prompt pequeno resolve (04-04 [07:30]–[08:00]; 04-09 [08:30]).
- Depender só do ChatGPT: "você tem que usar a sua cabeça" (04-03 [10:59]).
- Abrir o Spotify antes de o canal ter público (04-03 [22:44]).
- Subir a música e não divulgar: "ela vai continuar lá zerada" (04-01 [05:52]).
- Na ONErpm: título todo em minúsculas ou todo em maiúsculas, capa com pessoa estranha ("um maluco na capa") e gêneros que ela não aceita. Uma recusa custa uma semana (04-05 [03:00]–[03:30]).
- Escolher distribuidora sem suporte. Ele perdeu dinheiro na DistroKid (04-05 [01:00]–[02:30]).
- Baixar música do Suno por extensão ou gravação de tela: fica sem direitos (04-08 [70:00]).
- Pagar plano anual de gerador: a ferramenta pode mudar (04-08 [33:00], [34:00]).

## O que o módulo prometeu e NÃO ensinou nas aulas 04-01 a 04-09
Na 04-01 [07:36]–[08:25] ele anuncia: selo de verificado, rádio, como entrar em playlists oficiais e playlists pagas de terceiros ("dependendo do valor, vale a pena pagar"). As aulas 04-02 a 04-09 não ensinam nenhum passo disso; só a rádio aparece no painel (04-07). Também não há aula sobre saque, impostos ou o prazo de pagamento das distribuidoras. Se a pessoa perguntar, diga que o curso não cobre.

## Opinião (não é do curso)
- O professor mostra um canal marcado "conteúdo sintético alterado" (04-02 [01:10]), mas não ensina a marcar. A declaração de conteúdo sintético é uma regra do YouTube. Confira as políticas atuais do YouTube e da distribuidora sobre música de IA antes de publicar.
- **Direitos e monetização são checagens separadas:** confirme o direito comercial das faixas no plano exato. Para compilados de terceiros, confira também [Content ID](https://support.google.com/youtube/answer/6364458) e [conteúdo reutilizado no Programa de Parcerias](https://support.google.com/youtube/answer/1311392): autorização não garante monetização de coletâneas, e uma reivindicação pode bloquear o vídeo ou direcionar a receita ao titular. Não use hits de terceiros para validar se o público voltaria pelo catálogo próprio. Não conte com trocar o catálogo depois de bater a meta: a revisão considera o canal, e horas de vídeos privados, não listados ou apagados não contam para entrada no programa. Confira os [requisitos vigentes](https://support.google.com/youtube/answer/72851?hl=pt-BR) antes de recomendar essa estratégia.
- Preços e limites dos geradores mudam rápido: o próprio Suno mudou entre as aulas 04-03 e 04-09. Confira o plano na página antes de assinar e leia os termos de licença do plano exato. A tela do Mureka mostra um item "Download commercial license" (04-09 [12:20], tela).
- A tática de comentar em canais parecidos para associar públicos (04-08 [36:30]–[42:00]) o professor NÃO testou. Trate como hipótese.

## Fontes
- 04-01 O que você precisa saber sobre o Spotify (08:36)
- 04-02 Como minerar nichos de música (09:55)
- 04-03 Criando um canal de música da forma correta (23:44)
- 04-04 Como criar vídeos animados de músicas com I.A (VEO3) (12:12)
- 04-05 Criando um perfil no Spotify (17:09)
- 04-06 Conseguindo acesso ao painel de artista do Spotify (01:20)
- 04-07 Como monetizar suas músicas no Spotify (02:59)
- 04-08 Analisando concorrentes da Suno, LIVE de 18/08/2026 (73:18)
- 04-09 Nova plataforma pra gerar músicas (Mureka) + como produzo minhas músicas (14:35)
