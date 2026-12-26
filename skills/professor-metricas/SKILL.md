---
name: professor-metricas
description: >-
  Lê os números do YouTube Studio (impressões, CTR, retenção, duração média, tempo real) e diz o que fazer, pelo método do curso. Use ao pedir "está bom esse CTR?", "por que meu vídeo não entrega?", "troco a capa?", "continuo com esse canal?" ou quando a pessoa mandar um print do Studio.
---

# Professor Métricas: como o curso "Torne-se um Mago do YouTube" lê o YouTube Studio

> Os caminhos `scripts/`, `references/` e `../` partem da pasta desta skill. Rode os scripts pelo caminho completo e salve os resultados na pasta de trabalho da pessoa. No Mac e no Linux, use `python3`.

Esta skill reproduz o que as aulas **01-04** (Quais são as métricas que realmente importam?), **03-07** (Conclusão do módulo: o vídeo de teste com impressão em 6 h), **06-03** (Primeira semana do canal), **06-04** (Segunda semana e primeira entrega) e **06-05** (4 mil horas com 1 mês) ensinam. Os trechos de 06-06, 06-07 e 06-08 que falam de métrica (CTR "baixíssima" do vídeo campeão, "a única métrica é visualização") também entram. O carimbo `[aula mm:ss]` é o minuto da aula. Os números lidos nos quadros do Studio, tela por tela, estão em `references/telas-studio.md`, e as citações literais estão em `references/citacoes.md`.

## Quando usar
- A pessoa cola ou descreve números do Studio (impressões, CTR, views, duração média, % visualizada, inscritos, tempo real 48 h) e pergunta "está bom?", "por que não entrega?", "troco a capa?".
- Um vídeo novo não tem impressão, ou tem impressão e não converte, ou entregou e caiu, ou virou outlier.
- A pessoa quer decidir se continua um canal novo (prazo, número de vídeos).
- A pessoa quer comparar as capas e os títulos do próprio canal para descobrir o que funciona (aba Em alta).

Quando NÃO usar: requisitos de monetização, AdSense, RPM em reais, quanto um canal pagou → `professor-monetizacao`. Escrever um título → `professor-titulo`.

## Entradas
1. **Nível**: vídeo (Análises do vídeo → Visão geral / Alcance) ou canal (Estatísticas do canal → Visão geral / Conteúdo / Público).
2. **Período e idade**: horas ou dias desde a publicação; período do painel (48 h, 28, 90 dias).
3. **Números**: impressões, CTR ("taxa de cliques de impressões"), views, duração média e % visualizada, inscritos ganhos, views das últimas 48 h, posição "X de N" no Painel, likes.
4. **Contexto do canal**: nicho, duração típica dos vídeos, quantos vídeos já tem, há quantos dias posta, qual canal está modelando, a CTR média que o canal costuma ter.
5. (Opcional) A lista do canal ordenada por **Em alta** com as capas, para achar padrão.

Se faltar a média do próprio canal, diga que a CTR não dá para julgar sem ela [01-04 01:35].

## As métricas, na ordem em que o curso olha
1. **Impressões** — o YouTube "imprime a thumbnail e o título do seu vídeo, seja na página inicial ou ali nos vídeos sugeridos", na tela de alguém, para a pessoa escolher [01-04 00:14]. É o primeiro sinal de que o canal entrega: "para você saber se o seu canal está entregando ou não, ele precisa ter impressões" [01-04 01:09]. "Impressão é o mais importante que você tenha no começo do canal" [03-07 04:53].
2. **CTR (taxa de cliques)** — a % de quem viu a capa e clicou [01-04 00:29]. Mede "se seu título e a thumb está de acordo com aquele público" [01-04 02:23]. É termômetro, não sentença.
3. **Views** — views = impressões × CTR. Ele fala "dividida", mas a conta da tela é 23,3 mil × 3,5% ≈ 1,2 mil [01-04 00:35]. É a métrica que paga e a que decide o que repetir: "a única métrica que você deve se importar é visualizações" [06-07 02:38].
4. **Retenção = duração média da visualização** (não a %) — "o que realmente importa é, na minha opinião, a retenção" [01-04 03:40]. Olhe o **tempo médio**, porque "um vídeo de quatro minutos pode ter uma porcentagem muito alta" e ainda ser médio [01-04 03:53]. A duração média também "vai moldar seu RPM, porque quanto mais tempo a pessoa passa assistindo os vídeos mais anúncio ela vê" [01-04 10:12].
5. **Inscritos e likes** — no começo, mais inscritos que vídeos é um bom sinal (métrica pessoal dele) [06-03 00:43]. Likes em todos os vídeos são "números reais" de gente que gostou [06-03 05:36].
6. **Sinais de engrenagem no Studio** — views das últimas 48 h maiores que as do último dia fechado [06-03 04:17]; vídeo de 2 dias com a curva "bem ascendente" e 20 views na última hora [06-03 04:44]–[04:57]; posição "2 de 9" no Painel [06-03 07:04]; inscritos/dia disparando [06-04 00:50].

**Hierarquia resumida:** views decidem o que repetir → retenção (duração média) decide se o YouTube continua entregando e quanto paga → CTR diz se título, capa e tema estão certos para aquele público → impressões dizem se o algoritmo entendeu o canal. "Não fique louco nesses gráficos [...] É só fazer um bom conteúdo que tenha quem assista" [01-04 14:44].

## Passo a passo do diagnóstico
1. **Tem impressão?**
   - Não (0 impressões depois de dias): o conteúdo não está "bem direcionado"; o algoritmo não sabe qual é o público. Confira se a modelagem pegou **todos** os elementos de um canal recente que está entregando (capa, título, estética, formato, duração), "não só fazer só uma thumb parecida, só um título" [03-07 04:41]. Se a modelagem está certa, **continue**: "Não tá tendo impressão? Continua" [03-07 07:09]. Começar a entregar pode levar "dois dias, quatro dias, seis dias"; entregar logo é exceção [01-04 13:27].
   - Sim, mesmo com views baixas: o canal "já começou bem, porque ele já está entregando" [03-07 05:48]. Exemplo: o vídeo de teste sem capa teve 322 impressões e 3 views em menos de 2 dias, com CTR de 0,6% (tela [03-07 00:55]).
2. **A CTR está muito baixa?** Abaixo de ~1% a 1,5% "pode ser que você está fazendo alguma coisa de errado" — e "não necessariamente na thumbnail": pode ser o tema ou o título [01-04 01:14]–[01:38]. Sem capa a CTR despenca (0,6% no teste; ele esperaria ~3% com uma capa normal) [03-07 01:16]–[01:29].
3. **Compare a CTR com a média do SEU nicho e do SEU canal**, nunca com um número universal: "não dá para eu falar que uma CTR boa é 5%" [01-04 01:59]. Depois de meses no canal você aprende a média; se o vídeo novo sair abaixo dela (no canal dele, abaixo de 5%), **troque título ou capa logo no começo** [01-04 05:04]–[05:17].
4. **Leia a retenção pela duração média**, comparada à duração do vídeo e ao nicho. Em vídeo de ~1 h, ~12 min (~20%) é "um pouco baixa, mas ok"; o ideal seria 30% ou mais [06-04 03:29]–[03:47]. Não infle a duração média com vídeo gigante que a pessoa não assiste nem 15% [01-04 12:25].
5. **Decida pelo número de views**, não pela CTR: "Deu certo? Faz de novo. Não deu certo? Faz de novo para ver [...]. Não funcionou de novo? Então não faz isso. Parte para a próxima" [06-07 02:47].
6. **Procure padrão no canal**: ordene por Em alta e veja o que separa os vídeos de cima dos de baixo (no curso, a cor do fundo: vermelho em cima, preto/marrom embaixo) [06-04 01:46]–[02:22]. Teste **uma variável por vez** (personagem, cor, fonte) "sem sair do padrão estético que você definiu" [06-03 09:14]–[09:22].
7. **Achou o vencedor? Micronicho.** Faça os próximos vídeos parecidos com o que entregou, "para o algoritmo entender que é um vídeo parecido, para ele entregar para um público parecido" [06-04 06:04]–[06:16]. Repetir o mesmo título do vídeo que deu certo fez o seguinte viralizar [06-06 06:37].
8. **Confira o público** (Público → idade, países) para prever o RPM: EUA em 1º com 15% → "provavelmente esse canal, quando eu monetizar, [...] vai ter um bom RPM" [06-04 03:06]–[03:17].

## Cenários e o que fazer
| Cenário | Leitura do curso | Ação |
|---|---|---|
| **0 impressão** nos primeiros vídeos | Normal; "é normal se você postar ali os primeiros vídeos e tiver com a zero impressão" [03-07 06:18]. Ou a modelagem não está indicando o público. | Revisar se modelou tudo de um canal recente e validado; manter o prazo (45–60 dias no 1º canal) [03-07 07:14]. |
| **Tem impressão, CTR < 1–1,5%** | Algo errado no tema, no título ou na capa [01-04 01:14]. | Trocar capa/título; conferir o tema. |
| **CTR abaixo da média do canal** num vídeo novo | Título/capa fracos para o público do canal [01-04 05:08]. | Trocar logo no começo [01-04 05:17]. |
| **CTR alta e o vídeo não entrega** | O painel mostra a MÉDIA das camadas de público. Ex.: 100 pessoas do público consolidado a 20% + 100 de público novo a 5% → painel mostra 12,5%, mas o vídeo já falhou na camada nova e parou [01-04 07:34]–[08:45]. Ou retenção baixa: a pessoa clica e sai [01-04 05:59]. | Não confie na CTR; veja a duração média e as views. |
| **CTR baixa e o vídeo explode** | Quando o YouTube manda para público genérico, a CTR CAI enquanto as views sobem [06-04 05:25]–[05:52]. Vídeo campeão: 3,6% de CTR, 16 mil views, ~200 inscritos [06-07 02:22]–[03:05]. | Siga as views. "CTR alta não é garantia de que o vídeo vai explodir. Assim como CTR baixa não é garantia que o vídeo vai flopar" [06-04 05:52]. |
| **CTR e retenção baixas no começo do canal** | Normal: o YouTube testa com público que não é o seu; sobe quando ele entende o público [06-04 03:47]–[04:18]. 1º vídeo com 2,3% × vencedor com mais que o dobro [06-04 04:20]–[04:56]. | Continuar postando. |
| **Vídeo entrega e depois cai** | Canal de música "dá uma caída, ele pode subir de novo, ele pode simplesmente continuar caindo" [06-08 03:50]. Quando falhou dias de postagem, o canal caiu e voltou a subir quando ele "pegou firme de novo" [06-05 05:43]. | Voltar a postar com constância; repetir o formato vencedor; se o título repetido começa a cair, variar [06-06 07:01]. |
| **Outlier** (um vídeo muito acima da média) | "Ainda é só um vídeo que tá realmente entregando bem" [06-04 00:29]; quem assistiu, curtiu e se inscreveu puxa os outros vídeos parecidos [06-04 01:37]–[01:46]. "Uns 3 ou 4 vídeos" monetizaram o canal [06-07 03:50]. | Micronichar no vencedor; modelar também o outlier de canais pequenos do mesmo nicho [06-05 09:44]–[10:11]. |
| **Canal cresce devagar** | Tipo (b): cresce gradualmente e monetiza em 2–3 meses ou mais; é o mais comum e "passa muito longe de ser um canal flopado" [06-05 04:22]–[06:39]. | Não mudar o conteúdo com menos de 3–4 meses [06-05 03:50]. |
| **Canal estoura rápido** | Tipo (a): o algoritmo entende o público e dá uma entrega grande que monetiza em 10–20 dias; "geralmente ele não faz isso de novo" [06-05 01:51]–[03:39]. | Aproveitar; não mudar o conteúdo para tentar uma 2ª onda. |
| **10 vídeos e "não entrega"** | "O que você imaginava que aconteceria postando 10 vídeos?" [06-03 01:36]. Com 10 vídeos o canal está "começando a fazer o algoritmo entender" [06-03 01:59]. | Mínimo de 45 vídeos em 45 dias antes de julgar [06-03 03:29]. |

## Regras e números (com fonte)
- **CTR "muito baixa"**: < ~1% a 1,5% [01-04 01:14]–[01:38].
- **CTR "normal" depende do nicho**: 3,5% normal num nicho; noutro canal, < 7% "está indo muito mal" [01-04 01:49]–[01:59]; nicho de música com 2% e vídeos de 200–300 mil views [01-04 02:46]–[02:52].
- **Limite de troca de capa no canal antigo dele**: < 5% [01-04 05:08].
- **CTR "boa para começo de canal"**: 3,6% [06-03 05:11]. Ideal no canal de jazz: "uns 5%" [06-04 03:29].
- **Retenção em vídeo de ~1 h**: ~20% (12 min) é "ok"; ideal 30%+ [06-04 03:35]–[03:47].
- **Vídeo que a pessoa não assiste nem 15%** não ajuda [01-04 12:29].
- **Retenção × RPM**: RPM ~R$ 8 com ~8 min de duração média → intro melhor, imagens animadas, vídeo um pouco maior → ~16 min e RPM ~R$ 15–16, "praticamente dobrei meu RPM" [01-04 10:48]–[11:33]. Cuidado: vídeo grande em nicho de vídeo curto entrega menos [01-04 11:45]–[11:57].
- **Tempo para entregar**: 2, 4, 6 dias; logo de cara é exceção [01-04 13:27]. Teste no módulo 03: impressão em 6 h [03-07 00:53]. Canal do módulo 06: impressão e 7 views em menos de 1 h, "isso não é normal", foi sorte [06-02 06:38]–[06:57].
- **Prazo antes de desistir**: 1º canal, 45–60 dias (ele, com experiência, 10–15 dias) [03-07 07:14]–[07:29]; pelo menos 45 vídeos em 45 dias [06-03 03:29]; "perto" = ~600 inscritos + 4.000 horas com 45 vídeos [06-03 03:40]; marca dos 60 vídeos para abandonar se estiver "muito longe de monetizar" [06-06 03:35], [06-07 04:33].
- **Mais inscritos que vídeos** nos primeiros 10, 15, 20 vídeos (métrica dele, "não é uma regra") [06-03 00:43]–[01:08].
- **Canal de música** pega horas fácil e inscritos devagar [06-03 04:06]; bateu 4.000 h com 32 vídeos e 298 inscritos [06-05 00:20]–[00:39].
- **1º vídeo** "geralmente [...] entrega mais" [06-03 07:43].
- **Teste de capa**: muda-se uma coisa e repete-se antes de concluir. "Significa que é por causa do pinguim? Não, porque é só um teste, é só um vídeo" [06-03 08:05]. Coringa × Batman ao longo de dezenas de vídeos: o Batman venceu, e ele segue retestando o Coringa de vez em quando [06-05 07:45]–[08:45].

## Como ler cada tela do Studio (o que o curso mostra)
- **Estatísticas do canal → Visão geral**: views, horas de exibição, inscritos do período, gráfico diário (passe o mouse no ponto para ver o dia), e o quadro **Em tempo real** (inscritos agora + views das últimas 48 h). Leitura: se as 48 h somam bem mais que o último dia fechado, o dia seguinte será maior [06-03 04:17]–[04:35]. Ex.: último dia 89, 48 h com 262–264 → no dia seguinte, 686 [06-04 00:09].
- **Seu conteúdo principal no período**: ranking de vídeos com duração média e % visualizada; é onde se acha o vídeo que está "puxando" [06-04 tela [00:15]].
- **Conteúdo mais recente** (canto direito): views, CTR e duração média do último vídeo nas primeiras horas ("Outras métricas ficam disponíveis três horas depois da publicação", tela [06-03 02:30]).
- **Painel do canal → Desempenho do vídeo mais recente**: "Classificação por visualizações 2 de 9" compara o vídeo novo com os últimos N no mesmo tempo de vida [06-03 07:04].
- **Análises do vídeo → Visão geral**: curva de views desde a publicação; "bem ascendente" = está entregando [06-03 04:48], [06-05 08:50]. Origem de tráfego: no canal de jazz quase tudo vem de recomendações (Página inicial + Próximo), não de busca (telas [06-03 04:55], [06-07 02:16]).
- **Análises do vídeo → Alcance**: impressões, CTR, views, espectadores únicos e o funil "Impressões e como elas influenciaram o tempo de exibição" (impressões → % recomendada pelo YouTube → CTR → views de impressões → duração média → horas) (telas [06-04 04:56], [06-07 02:25]).
- **Estatísticas do canal → Conteúdo**: impressões, CTR e duração média do canal inteiro + "Momentos importantes da retenção de público" (% que ainda assiste aos 0:30) (tela [06-04 03:22]).
- **Estatísticas do canal → Público**: idade, gênero, países, dispositivo. Usado para prever RPM (EUA) [06-04 02:59], [06-05 06:49].
- **Página do canal → aba Em alta**: compara capas de mais e menos vistos [06-04 01:46].

## Linha do tempo do canal da aula (Gotham's Lounge, jazz noir, vídeos de ~1 h)
| Data (aula) | Vídeos | Inscritos | Views / horas | Leitura de métrica do professor |
|---|---|---|---|---|
| 20/04 (06-02) | 1 | 0 | 7 views em < 1 h | Impressão na 1ª hora "não é normal", sorte [06:52]. Vídeo aparece como relacionado ao da referência = bom sinal [02:08]. |
| 28/04 (06-03) | 9 | 11 | 770 views e 163,6 h em 28 d; 89 no último dia; 262–264 nas 48 h | Começando a engrenar: 48 h > dia; vídeo de 2 dias com 20 views na última hora; o de hoje está "2 de 9"; CTR 3,6% "boa para começo" [04:17]–[07:04]. |
| 29–30/04 (06-04) | 10 | 56 | 686 e 815 views/dia; 2.268 views e 452,1 h em 28 d; 44,6 mil impressões, CTR 3,6%, duração média 11:57 | 1ª entrega, puxada por 1 vídeo (1,3 mil views, CTR 5,3%). Capas vermelhas no topo, pretas embaixo → micronicho [00:09]–[06:58]. |
| 28/05 (06-05) | 32 | 298 | 17.321 views e 4,1 mil h em 28 d; pico de 1.500/dia | 4.000 h batidas; crescimento tipo (b), "não é flopado"; Batman > Coringa na capa; EUA 28% [00:20]–[08:45]. |
| 08/06 (06-06) | 43 | 546–547 | 36.362 views e 8,1 mil h em 90 d; dias de 2.500/2.000/1.900 | ~30 inscritos/dia; repetir o título vencedor fez viralizar (6,3 mil) [00:22]–[06:57]. |
| 15/06 (06-07) | 50 | 1.033 | 48.652 views e 11,7 mil h em 28 d; pico 5.785 em 14/06 | Vídeo campeão com CTR 3,6% e 16 mil views: "a única métrica [...] é visualizações" [02:28]–[02:38]. |
Linha completa, até o pagamento: `professor-monetizacao`.

## Erros comuns (segundo o curso)
- Achar que CTR baixa = capa ruim; "às vezes é o tema. Às vezes é o título" [01-04 01:24]–[01:29].
- Comparar a CTR com um número universal ou com outro nicho [01-04 01:59], [02:41].
- Achar que CTR alta garante viralização [01-04 05:37]–[05:55]; [06-04 05:52].
- Julgar retenção pela % e não pela duração média [01-04 03:53].
- Aumentar a duração do vídeo sem testar, num nicho de vídeo curto [01-04 11:41]–[12:00].
- Prometer na capa/título o que o vídeo não entrega → retenção baixa [01-04 14:19]–[14:27].
- Desistir com 10 vídeos [06-03 01:29]–[01:59]; ver números "de forma totalmente inflacionada por causa da internet" [06-03 05:36].
- Concluir um teste de capa com um vídeo só [06-03 08:05]; mudar o padrão estético inteiro em vez de uma variável [06-03 09:22].
- Mudar o conteúdo de um canal com menos de 3–4 meses para buscar uma "2ª entrega" [06-05 03:50].
- Postar sem constância: o canal caiu nos dias em que ele falhou [06-05 05:08]–[05:47].
- Modelar só a capa ou só o título → zero impressão por muito tempo [03-07 02:07], [04:41].

## Opinião (não é do curso)
- A "CTR alta que não entrega" na conta das camadas é a explicação do professor; o YouTube não mostra CTR por camada. Na prática, olhar a CTR das primeiras horas (público consolidado) e depois a do vídeo inteiro ajuda a ver essa queda.
- Para vídeos narrados (e não compilações de 1 h), as referências de retenção do jazz (20–30% de 1 h) não se transferem; use a média do próprio canal, como o curso manda fazer com a CTR.
- Os quadros têm baixa resolução; números marcados "lido na tela" em `references/telas-studio.md` podem ter um dígito de erro.

## Fontes
- Aulas: 01-04 (00:00–14:54, inteira), 03-07 (00:00–07:44, inteira), 06-03 (00:00–10:54, inteira), 06-04 (00:00–07:16, inteira), 06-05 (00:00–11:05, inteira); trechos de métrica de 06-02 [06:34]–[07:23], 06-06 [06:26]–[07:23], 06-07 [02:10]–[03:54], 06-08 [03:29]–[04:45].
- Notas: `../professor-youtube/references/aulas/<aula>.md`.
- Telas lidas: `references/telas-studio.md`.
