---
name: professor-roteiro
description: >-
  Faz a engenharia reversa de um canal e escreve o roteiro narrado no estilo dele, a partir de um título; baixa a transcrição do vídeo modelo por script (aulas 03-02 e 03-05). Use ao pedir "faz um roteiro nesse estilo", "destrincha esse canal", "baixa a transcrição desse vídeo" ou "roteiro de 20 minutos sobre X".
---

# Professor Roteiro — engenharia reversa + roteiro narrado (curso "Torne-se um Mago do YouTube")

> Os caminhos `scripts/`, `references/` e `../` partem da pasta desta skill. Rode os scripts pelo caminho completo e salve os resultados na pasta de trabalho da pessoa. No Mac e no Linux, use `python3`.

Reproduz o que as aulas **03-02** ("Engenharia reversa + roteiro narrado", 28:57) e **03-05** ("Recapitulando a criação inteira do vídeo", 07:56) ensinam. Citação `[03-02 16:43]` = aula 03-02, minuto 16:43. As notas de cada aula estão em `../professor-youtube/references/aulas/`.

Arquivos desta skill:
- `references/prompts.md` — todos os prompts mostrados, copiados literalmente da tela.
- `references/engenharia-reversa.md` — a ficha do bloco de notas (a da aula + uma em branco).
- `scripts/baixar_transcricao.py` — baixa a transcrição de um vídeo do YouTube (substitui o "Mostrar transcrição").

Para ver o vídeo modelo inteiro (tela, cortes, letreiros e fala), use a skill `watch` (`../watch/SKILL.md`).

## Quando usar

- A pessoa escolheu um canal para modelar e quer **destrinchar** o canal antes de produzir [03-02 01:04–01:50].
- A pessoa quer um **roteiro narrado por IA** no estilo de um canal modelo, a partir de um título [03-02 19:39–23:29], [03-05 00:44–03:08].
- A pessoa quer **refazer um vídeo de teste** antes de abrir um canal: "Antes de eu criar canal, antes de qualquer coisa, eu tento refazer um vídeo primeiro." [03-02 00:45]

Não usar para: achar nicho (aula anterior, 03-01), capa e imagens em detalhe (03-03), títulos gringos traduzidos (aula futura, citada em [03-02 15:06]). Não publica nada.

## Entradas

| Entrada | Obrigatória | Observação |
|---|---|---|
| Canal modelo (URL) | sim | Um canal já escolhido na mineração de nicho [03-02 00:20]. |
| 1 vídeo do canal modelo (URL) | sim | Fonte da transcrição que ensina o estilo [03-02 19:39]. |
| Lista de títulos do canal (com views) | sim | Copiada da página de vídeos [03-02 12:29]. |
| Duração-alvo | sim | **A mesma do canal modelo** no começo [03-02 03:34–04:16]. |
| Título do vídeo | não | Se não houver, sai do passo 2. Nunca copiado [03-05 01:08–01:12]. |

## Passo a passo

### Etapa A — Engenharia reversa do canal

1. **Abra o canal e veja os números.** Na aula: Soldado Preto e Branco, 9 vídeos, último há 13 dias, quase 300 mil views, já monetizado [03-02 02:05–02:22]. Critério extra do professor: "é um assunto que eu acho legal" [02:29].
2. **Abra um bloco de notas e anote tudo** o que o canal tem — capa, título, duração, e o vídeo por dentro (voz, efeito, imagem, fundo, movimento, ritmo de troca, legenda, música) [03-02 03:05–10:40]. Ficha pronta em `references/engenharia-reversa.md`. "Tu vai destrinchar tudo, tudo que tu conseguir perceber" [01:46].
   - Como medir o ritmo: avance a barra do vídeo e veja quando a imagem muda (na aula: muda aos ~3 min, depois aos ~7 → "imagens trocam a cada três minutos", 7 imagens no total) [07:53–08:28].
   - "Tem alguma coisa a mais nesse vídeo além disso?" [08:40].
3. **Teste de capacidade item a item:** "eu consigo refazer isso?" Se não: "continua procurando" [03-02 05:15]. Itens do exemplo: capa com IA, efeito de filme antigo e desfoque no CapCut, zoom, música de guerra sem copyright [10:43–11:19].
4. **Mire em fazer melhor**, nunca pior [03-02 05:33–05:53]. Exemplo: uma imagem por minuto em vez de a cada 3 [10:11]; legenda só se combinar com a estética [09:52–10:03].
5. **Separe o que é seu do que é da IA:** capa e edição são suas; a análise de títulos e de roteiro fica com o ChatGPT [03-02 06:01–06:36].
6. **Decisão:** "É um canal que eu consigo fazer igual ou melhor" → segue [03-02 12:10]. Não pegue o canal mostrado na aula (satura) [11:29–11:58].

### Etapa B — Título (o esqueleto nasce dele)

7. **Copie a lista de títulos** do canal (com views, VPH etc., do jeito que vier) → ChatGPT: `Analisa os títulos desse canal` [03-02 12:29–12:42]. Leia os padrões; ele "não vai falar aquelas coisas que vai explodir tua cabeça" [12:45].
8. **Identifique os gatilhos do nicho.** No exemplo: "ninguém conta isso" (segredo), choque cultural, injustiça + reviravolta ("humilhado que dá a volta por cima"), orgulho nacional [03-02 12:59–13:51]. São **deste nicho** — "Você não vai criar um canal de filosofia sobre o Nietzsche foi humilhado e deu a volta por cima" [14:45].
9. **Peça ideias:** `gere 20 sugestões de títulos nesse estilo` [03-02 15:38]. Só para ideia [16:17].
10. **Monte o título:** gatilhos de **2 títulos virais** do canal + **1 ideia do ChatGPT**, mantendo a estrutura que viraliza [03-02 16:20–18:13]. Pode também juntar títulos virais de **canais diferentes do mesmo nicho** [18:29–18:46]. Economize caracteres; mire em até ~70 [16:59]. Guarde o título no bloco de notas [19:33].
11. **Ordem:** título → capa → roteiro → vídeo. "Fundamental que pra canal dark você faça primeiro o título e a thumb e depois você faz o vídeo." [03-02 20:39–21:04]. O título é o **tema** do roteiro [20:34].

### Etapa C — Roteiro narrado

12. **Pegue a transcrição de um vídeo do canal modelo:** vídeo → descrição → "Mostrar transcrição" → copiar tudo, com minutagem mesmo [03-02 19:39–19:56]. Atalho testado: `python scripts/baixar_transcricao.py <URL> --saida <pasta>` (ver "Script" abaixo).
13. **Ensine o estilo:** cole a transcrição no ChatGPT → `Analisa o estilo narrativo desse roteiro` [03-02 19:59–20:09]. A leitura da análise é opcional; o objetivo é "treinar ele com o estilo que eu quero" [20:11].
14. **Calcule o tamanho:** ~1.000 caracteres por minuto [03-05 01:59–02:08]; partes de 5.000 porque o ChatGPT "só manda 5 mil caracteres por vez" [03-02 21:11]. Tabela em "Regras e números".
15. **Peça o roteiro no mesmo chat**, com o título como tema, introdução de 600 caracteres, total em partes de 5.000, uma parte por vez, **sem seções, capítulos ou subtítulos** [03-02 20:22–22:49]. Texto literal em "Prompts do curso".
16. **Vá pedindo `continua`** e colando cada parte num bloco de notas até ter o roteiro inteiro [03-02 23:04–23:23], [03-05 02:24–02:59]. Um roteiro grande segue a mesma lógica: 100 mil caracteres = 20 partes [03-05 02:42–02:50].
17. **Confira o tamanho real:** pediu 10 mil, veio 11 mil ≈ 13 min — aceito [03-05 03:05–03:10].

### Etapa D — Narração e montagem (o que o curso faz com o roteiro)

18. **Roteiro → SRT:** abra o "Conversor de Texto para SRT" (HTML da aula), cole, "Converter para SRT", "Download SRT" [03-02 24:45–25:01]. Na tela [24:57] o conversor quebra o texto em blocos de 30 s (00:00:00,000 → 00:00:30,000; 00:00:40,000 → 00:01:10,000…).
19. **CapCut Pro:** importar o SRT → aba "Conversão de texto em fala" → escolher a voz (na 03-05: "a voz do seu canal") → "Gerar fala" → apagar os textos, ficar só o áudio [03-02 25:03–25:29], [03-05 03:29–03:51].
20. **Tirar os buracos entre os áudios:**
    - vídeo de 20–30 min: juntar à mão no CapCut, "dá para fazer aqui de boa rapidinho" [03-05 03:58–04:25];
    - vídeo longo: exportar só o áudio → **Audacity** → Ctrl+A → Efeitos › Especial › Truncar silêncio → aplicar → exportar → de volta ao CapCut [03-02 25:41–26:16].
21. **Resto do vídeo** (fora do foco desta skill): prompts de imagem no mesmo chat do roteiro, ImageFX, substituir imagens e fundo no template, esticar efeitos e música, legenda opcional [03-05 04:43–07:46]. Prompt literal em `references/prompts.md` §7.
22. **Julgue o teste:** "Se você curtiu o resultado do vídeo, aí sim você cria o canal e começa a fazer vídeo sem parar." [03-02 28:38–28:47]. A primeira vez é lenta; depois vira template que só troca imagens e áudio [28:28–28:36].

### Etapa E — Revisão

O curso **não ensina uma etapa formal de revisão do texto**. O que ele confere:
- o pedido sem seções/capítulos/subtítulos existe "porque senão fica muita coisa que você vai ter que apagar" antes da voz narrar [03-02 22:46–22:49];
- o tamanho final (10 mil pedidos → 11 mil ≈ 13 min) [03-05 03:05];
- o vídeo de teste ficou "parecido com o canal que você tá modelando" e foi fácil de fazer [03-02 28:19–28:25].
Checklist extra em "Opinião".

## Prompts do curso

Literais (tela) — texto completo e moldes em `references/prompts.md`.

1. Títulos [03-02 12:38]: `Analisa os títulos desse canal`
2. Ideias [03-02 15:38]: `gere 20 sugestões de títulos nesse estilo`
3. Estilo [03-02 20:00]: `Analisa o estilo narrativo desse roteiro` (cole a transcrição antes)
4. Roteiro — tela [03-02 22:34]:

```
Faça um roteiro com esse estilo narrativo acima, sobre esse tema:

Você não acreditaria no que aconteceu quando italianas conheceram os Soldados do Brasil em 1945

Comece com uma introdução do tema de 600 caracteres que instigue a pessoa a continuar assistindo o vídeo.

Quero que tenha 20 mil caracteres divido em 4 partes de 5000 caracteres, quero que você me mande uma parte por vez, não divida em seções, capítulos ou subtítulos eu quero apenas o roteiro.
```

5. Roteiro — versão curta da 03-05 [01:18–02:16]: título + "Quero que faça uma introdução de 600 caracteres que induza a pessoa a continuar assistindo o vídeo" + "Faça um roteiro de 10000 caracteres dividido em 2 partes de 5000 caracteres, quero que você me mande 5000 caracteres por vez, não quero que divida em seções, subtítulos ou capítulos quero apenas o roteiro."
6. Seguir [03-02 23:15]: `continua`
7. Imagens — tela [03-05 05:18]: `gera 5 prompts em ingles de imagem nesse estilo dessa foto retratando 1945 no brasil inteiro em preto e branco` (+ print anexado; na fala: "que ilustrem o roteiro que você acabou de escrever").

## Regras e números

**Estrutura do roteiro** (é tudo o que o curso define):
- **Gancho = introdução de 600 caracteres** "que instigue a pessoa a continuar assistindo o vídeo" [03-02 22:09–22:28]; "induza" na 03-05 [01:48]. "Tem uma coisa que eu gosto de fazer nos roteiros" [22:09].
- **Corpo = partes de 5.000 caracteres, texto corrido**, sem seções, capítulos ou subtítulos [03-02 21:41–22:49].
- **Tom = o do canal modelo**, aprendido da transcrição. Exemplo de análise: "Documentário épico + Realismo literário + Humanismo emocional + Filosofia histórica + Ritmo cinematográfico" [03-02 tela 22:11]; "Narrativa documental cinematográfica com ritmo literário, forte carga emocional, descrição sensorial intensa e foco humano em personagens reais submetidas ao impossível" [03-05 tela 01:16].
- **Retenção e CTA:** o curso **não** fala de blocos de retenção, ganchos no meio nem chamada para inscrição nestas aulas. A única ferramenta de retenção do roteiro é a introdução de 600 caracteres; na edição, mais imagens por minuto deixa "um pouco mais dinâmico" [03-02 10:19].

**Tamanho**

| Vídeo | Caracteres | Partes de 5.000 | Fonte |
|---|---|---|---|
| ~5–6 min | 5.000 | 1 | [03-02 21:24] |
| 10 min | 10.000 | 2 | [03-05 01:59] |
| ~13 min | 11.000 (saiu disso pedindo 10 mil) | 2 | [03-05 03:08] |
| 20 min | 20.000 ("eu dou 24") | 4–5 | [03-05 02:02–02:08] |
| 20–30 min | 20.000 | 4 | [03-02 21:28–21:41] |
| 40 min | 40.000 | 8 | [03-02 27:08–27:12] |
| — | 100.000 | 20 | [03-05 02:42–02:50] |

**Outras regras**
- Duração: igual à do canal modelo no começo. Mais duração sobe o RPM, mas "não ficar tirando essas coisas da cabeça" até ter feeling [03-02 03:34–04:40].
- Título: limite de 100 caracteres, mas "passa ali dos 70, o YouTube come e a pessoa nem lê" [03-02 16:59–17:13]; troque "Você não vai acreditar" por "Você não acreditaria" para economizar [16:48–16:57].
- O ChatGPT dá ideia, não o título: "ele não gera títulos tão bons assim" [03-02 15:55].
- Tempo de produção: roteiro "nem 10 minutos" [03-02 27:13]; vídeo de 13 min com template "não demorou nem metade disso" [03-05 07:29].
- Ferramenta de voz: CapCut Pro é "muito essencial" [03-02 23:59]; sem ele, ElevenLabs dá 10 mil créditos (≈10 mil caracteres) por conta grátis — exige ficar criando e-mails, "dá muito trabalho" [24:17–24:36].
- IA do texto: ChatGPT (03-05 mostra "ChatGPT 5.1 Instant"); "se quiser usar Claude e outras coisas não tem problema, é até melhor" [03-02 21:16].
- Imagens: 10 a 15 por vídeo conforme o nicho (4 só no exemplo) [03-05 06:09–06:14].
- Canal de rosto: o mesmo método vale; modele um canal falado, ou refaça falando um canal narrado por IA [03-02 26:47–26:54].

## Exemplos

**Ficha da aula (Soldado Preto e Branco)** — ver `references/engenharia-reversa.md`.

**Títulos virais usados como matéria-prima** (tela [03-02 13:57], [16:20]):
- "O Que Acontecia Quando Italianas Conheciam os Soldados Negros do Brasil Pela Primeira Vez." — 49 mil views, 13 dias
- "Você NÃO VAI ACREDITAR no que os Soldados Brasileiros Fizeram Quando Encontraram Órfãos de Guerra." — 23 mil, 5 dias, 191 VPH
- Ideia do ChatGPT: "Quando italianos viram soldados nordestinos pela primeira vez, e não foi como imaginavam" [17:37–17:43]

**Montagem do título, passo a passo** [03-02 16:43–19:27]:
1. "Você não acreditaria no que aconteceu quando italianas conheceram os soldados negros do Brasil pela primeira vez" (2 títulos juntos)
2. "…conheceram os soldados nordestinos do Brasil" (entra a ideia do ChatGPT)
3. Final: "Você não acreditaria no que aconteceu quando italianas conheceram os Soldados do Brasil em 1945" ("para não ficar tão grande")

**Título do 2º vídeo** [03-05 tela 01:16]: "O Brasil Disse NÃO, Elas Foram Mesmo Assim: A História Proibida das 73 Mulheres da FEB." (87 caracteres no bloco de notas, tela [01:10]).

**Introdução gerada (≈600 caracteres)** — tela [03-02 23:05], também colada no conversor [24:57]:
> "Em 1945, quando a guerra ainda queimava os últimos restos de esperança da Itália, um encontro completamente improvável começou a acontecer. As mulheres italianas haviam sido preparadas por décadas de propaganda para temer um certo tipo de inimigo — selvagem, cruel, indisciplinado. Elas esperavam monstros. Mas quando finalmente cruzaram o caminho dos soldados brasileiros, algo tão inesperado, tão profundo e tão transformador ocorreu que até hoje desafia a lógica da guerra. E essa história quase ninguém contou."

Início da Parte 1: "No início de 1945, quando o inverno recuava lentamente das colinas italianas, a guerra deixava marcas mais profundas do que crateras e ruínas. Ela alterava crenças, identidades, medos enraizados…" [tela 23:05].

Abertura do 2º vídeo: "Ninguém contou isso para você antes. Mesmo antes de partirem para a guerra, o Brasil tentou impedir que…" [03-05 07:37–07:46].

## Erros comuns (apontados no curso)

- Criar o canal antes de refazer pelo menos 1 vídeo de teste [03-02 00:29–00:59].
- Pegar o primeiro canal que achou interessante, sem minerar bastante [03-02 00:10–00:19].
- Modelar faltando elementos: o modelo tem música e o seu não; tem legenda e o seu não; tem várias imagens e o seu uma só [03-02 09:16–09:41].
- Fazer pior que o modelo: "se for pra fazer os vídeos piores, as thumbs piores, os títulos piores, não faz" [03-02 05:37].
- Inventar duração ou formato no começo em vez de copiar o que funciona [03-02 04:10–04:16].
- Usar o título do ChatGPT direto [03-02 15:53–16:17].
- Copiar o título do canal modelo [03-05 01:09].
- Levar gatilhos de um nicho para outro [03-02 14:29–14:54].
- Fazer o roteiro antes do título (e da capa) [03-02 20:39–20:52].
- Deixar o ChatGPT dividir em seções/capítulos — vira lixo para apagar antes da narração [03-02 22:46–22:49].
- Copiar o canal-exemplo da aula: satura o nicho [03-02 11:29–11:58].

## Saída esperada

Entregar à pessoa, num arquivo `.md` por vídeo:

1. **Ficha de engenharia reversa** preenchida (tabela de `references/engenharia-reversa.md`) com "consigo refazer?" e "como faço melhor" em cada linha.
2. **Análise de títulos**: gatilhos do nicho + os 2 títulos virais escolhidos (com views) + a ideia do ChatGPT + o título final e a contagem de caracteres.
3. **Análise do estilo narrativo** (resumo em uma frase, como na tela [03-05 01:16]).
4. **Roteiro**: introdução (~600 caracteres) + partes de ~5.000 em texto corrido, sem títulos internos; total de caracteres e duração estimada (~1.000 caracteres/min).
5. **Próximos passos de produção** (SRT → CapCut → Audacity se longo → imagens), sem executá-los se a pessoa não pedir.

## Opinião (não é do curso)

- **Ritmo real de narração.** Testei o script com o vídeo do canal modelo que aparece na aula ("Mulheres Italianas Esperavam Monstros", `p092bbTXJgA`): 27:16 de vídeo deram ~21.300 caracteres na legenda automática, ou ~780 caracteres/min. Bate com "20 mil caracteres ≈ 20–30 min" [03-02 21:28], mas mostra que a regra de 1.000/min pode encurtar o vídeo com vozes mais lentas. Meça a sua voz uma vez e ajuste.
- **Retenção e CTA.** Como o curso não define, sugiro uma revisão rápida antes da narração: (a) a introdução promete algo que só se paga no fim? (b) há uma virada ou pergunta nova a cada parte de 5 mil? (c) números, nomes e datas do roteiro existem de verdade (a IA inventa — confira fatos históricos)? (d) sem marcas como "Parte 2" ou "**", que a voz leria em voz alta.
- **Conferir a transcrição colada.** Legenda automática vem com erros ("deshonra") e marcações como "[música]" — o script remove as marcações; os erros não atrapalham a análise de estilo.
- **Ferramenta de IA.** Para textos longos, um modelo com resposta maior que 5 mil caracteres dispensa parte dos "continua"; mantenha mesmo assim as partes, para revisar uma por vez.

## Script

`scripts/baixar_transcricao.py` (Python 3, precisa de `yt-dlp`: `python -m pip install -U yt-dlp`; usa o Node.js se estiver instalado, o que evita bloqueio do YouTube).

```
python scripts/baixar_transcricao.py <URL> --saida <pasta>            # [mm:ss] por linha
python scripts/baixar_transcricao.py <URL> --saida <pasta> --sem-tempo # texto corrido
python scripts/baixar_transcricao.py <URL> --saida <pasta> --idioma en # vídeo gringo, na língua dele
```

- Testado em 15/12/2026 com `https://www.youtube.com/watch?v=p092bbTXJgA`: 588 linhas, ~21.326 caracteres, código de saída 0.
- Tenta `pt-orig` → `pt` → `pt-BR`, um idioma por chamada. **Não use `--sub-langs pt.*`**: casa também `pt-PT` e traduções, gera várias requisições e o YouTube devolveu HTTP 429 no teste.
- Sem runtime JS o YouTube respondeu "Sign in to confirm you're not a bot"; com `--js-runtimes node` passou.
- Se falhar: plano do curso — descrição → "Mostrar transcrição" → copiar tudo [03-02 19:44–19:56].

## Fontes

- Aula 03-02 — notas `../professor-youtube/references/aulas/03-02.md`; aula vista inteira (00:00–28:56).
- Aula 03-05 — notas `../professor-youtube/references/aulas/03-05.md`; aula vista inteira (00:00–07:51).
- Conversor SRT da aula: https://drive.google.com/file/d/1B_cY-Z0aVvcr0Q2yEMWZwweO39-SAVUk/view?usp=sharing (link registrado nas notas da 03-02).
