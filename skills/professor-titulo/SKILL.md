---
name: professor-titulo
description: >-
  Modela o título de um vídeo que já deu certo: separa tema, subtema e estrutura e entrega opções A e B pela modelagem 1.0 ou 2.0 (módulo 02 do curso). Use ao pedir "modela esse título", "me dá opções de título", "esse título está bom?" ou ao mandar o link de um vídeo para adaptar.
---

# Professor Título: modelagem 1.0 e 2.0 do curso "Torne-se um Mago do YouTube"

> Os caminhos `scripts/`, `references/` e `../` partem da pasta desta skill. Rode os scripts pelo caminho completo e salve os resultados na pasta de trabalho da pessoa. No Mac e no Linux, use `python3`.

Esta skill segue o que as aulas 02-01 (Tema, subtema e estrutura de título), 02-02 (Modelagem 1.0) e 02-03 (Modelagem 2.0) ensinam, mais o que a 01-02 (O que ninguém fala sobre modelagem) diz sobre modelar. Os carimbos `[aula mm:ss]` apontam para a transcrição. A lista de exemplos decompostos está em `references/exemplos.md`, e as citações literais estão em `references/citacoes.md`.

## Quando usar
- A pessoa traz um título que está performando (em qualquer idioma) e quer a própria versão.
- A pessoa quer conferir se um título que já tem está "modelado direito" (checklist abaixo).
- A pessoa pede opções A/B de título para um vídeo baseado numa referência.

Quando NÃO usar: para tirar título "da cabeça" sem referência. O curso manda não fazer isso: "Não tire essas informações da própria cabeça. Nunca tire no escuro." [01-02 01:04]

## Entradas
1. **Título de referência inteiro**, copiado como está (com número, parênteses e emoji).
2. **Prova de que está validado:** views e idade do vídeo/canal. O curso só modela o que está performando agora (ver "Regras e números").
3. **Idioma/país do título** e **idioma/país de destino** (padrão: português/Brasil).
4. **Resultado da busca** no YouTube do destino por tema + subtema (se a pessoa não trouxer, a skill faz ou pede).
5. (Opcional) O tema que a pessoa quer usar, se já tiver um em mente.

## Passo a passo

### Parte A: decompor o título (aula 02-01)
1. **Confirme que é um título validado.** Os três elementos aparecem "em praticamente todo o título validado, todo o título que está entregando" [02-01 00:00]. Existem exceções, como canais que pegam view sem título, mas "na grande maioria" a regra vale [02-01 00:10]. Título velho não serve: o exemplo em inglês da aula "é um título bem velho, tá? Não adianta modelar esse daqui" [02-02 07:20].
2. **Ache o TEMA primeiro**, porque "ele é o mais simples" [02-01 05:07]. É "sempre a parte mais genérica, mais abrangente do título" [02-01 01:23]. Pergunta de teste: "sobre o que é a história?" ("A história é sobre esses deuses gregos" [02-01 02:29]).
3. **Ache o SUBTEMA:** "ele é o que de fato é validado. Ele é o que de fato está fazendo esse vídeo performar bem" [02-01 03:37]. Dica: nos vídeos que funcionam de um mesmo canal, o subtema "repete em todos. Por que ele repete? Porque ele está funcionando" [02-01 03:49]. Ele pode estar partido em volta do tema ("Zerei … usando só carro barato") [02-01 04:24].
4. **O resto é ESTRUTURA:** palavras "para complementar o título", como "O bizarro", "(Parte 1)" e "(Eles deveriam ser imortais)" [02-01 04:38–04:48]. Número, artigo, preposição e emoji também são estrutura: "15 é estrutura … esse castelinho aqui, obviamente, também é estrutura" [02-02 08:49–08:53]; "os" e "do" o YouTube "não vai ler" [02-02 05:29].
5. **Treine.** "É uma prática aí que vocês têm que fazer, começar a pegar esses títulos e tentar identificar o tema" [02-01 02:59].

### Parte B: escolher a modelagem
6. **Tente sempre a 1.0 primeiro.** Ela é "a mais fácil e é a mais assertiva … a que mais você tem chance de conseguir viralizar" [02-02 00:12–00:19], e "eu recomendo sempre você tentar" [02-02 00:27].
7. **Passe para a 2.0 só se a 1.0 já foi feita** no idioma de destino: "se todo vídeo recente performando bem que você tá encontrando, você tá traduzindo e alguém já fez, você pode tentar fazer a modelagem 2.0" [02-03 06:59].

### Parte C: Modelagem 1.0 (traduzir e adaptar à cultura, aula 02-02)
8. **Defina o objetivo:** "pegar um conteúdo que existe em um país e levar para outro país da forma correta" [02-02 00:36].
9. **Traduza sem mudar a estrutura** [02-02 01:29]. Pode usar ChatGPT ou Claude ("joga para o Cloud, para o chat de EPT") [02-02 07:07] ou o Google Tradutor [02-02 07:52]. No exemplo da aula, os três deram a mesma tradução [02-02 07:59–08:14].
10. **Adapte o TEMA à cultura do país de destino** quando o tema original é local: "você não vai só traduzir literalmente, você vai adaptar, adaptar para a cultura" [02-02 02:28]. Futebol espanhol vira futebol brasileiro [02-02 01:44], e "a máfia"/"a Yakuza" vira "o crime organizado" [02-02 04:05]. O mesmo vale para cidades e bairros [02-02 04:15]. A adaptação tem de fazer sentido: troque por algo que seja "basicamente a mesma coisa" na cultura de destino [02-02 04:21–04:27].
11. **Não toque no SUBTEMA:** "o subtema que você não pode trocar, porque é isso que está funcionando" [02-02 03:04].
12. **Polir a redação é permitido**, desde que o subtema continue o mesmo. Na aula, "fatos" virou "hábitos" e entrou um "mais" [02-02 07:34, 09:01–09:09]: "eu só estou escrevendo o título melhor, sem mudar o que já está validado" [02-02 09:11]. Isso "vai de feeling" [02-02 08:19]. **Na dúvida, "você deixa 100% do que já está funcionando no outro idioma"** [02-02 08:21].
13. **Pesquise no destino se tema + subtema já existem:** "você sempre tem que fazer a pesquisa pra ver se esse título traduzido, adaptado pra esse outro país, já não foi feito. Porque se já foi feito, o YouTube não vai entregar" [02-02 09:49]. Lembre que o YouTube só compara tema + subtema [02-02 05:16] (ver "Regras e números").
14. **Multiplique por idiomas:** se o título não existe em português, faça; teste também "espanhol … italiano … polonês … francês … alemão" [02-02 09:59–10:11]. "São infinitas possibilidades quando você encontra um título validado sem inventar moda" [02-02 10:13].

### Parte D: Modelagem 2.0 (manter subtema, trocar tema por equivalente, aula 02-03)
15. **Mantenha o subtema**, que "você não pode mudar nem nesse caso aqui da modelagem 2.0" [02-03 00:23].
16. **Ache a categoria do tema** e troque por outro "tema da mesma categoria" [02-03 00:37]. Exemplos: futebol "é um esporte" [02-03 01:20], logo Fórmula 1, basquete, tênis ou xadrez [02-03 01:33–01:58]. Gran Turismo "é um jogo, e ele é um jogo de corrida" [02-03 03:51], logo Need for Speed Underground 2 ou outra edição (Gran Turismo 3, 5, 6, 7) [02-03 03:54–04:08].
17. **A equivalência é medida pelo que o subtema explora**, não pelo rótulo do tema. "Bizarro iceberg da Idade Moderna? Não faz tanto sentido" [02-03 06:19], porque o vídeo "não é um documentário histórico sobre a Idade Média. Ele é um iceberg de coisas bizarras" [02-03 06:23]. Daí "da ufologia": "equivalente na Idade Média, na bizarrice. Ele não é equivalente no sentido de ser uma idade histórica" [02-03 06:36–06:44].
18. **Teste de sentido:** troque o tema e leia em voz alta. "Rio de Janeiro. Não vai fazer sentido, né?" [02-03 02:04]
19. **Tema fora da categoria** (ex.: um atleta no lugar de um esporte) pode fazer sentido, mas "obviamente eu teria que validar isso". Isso significa "postar o vídeo e ver se performa bem antes de sair fazendo um monte de vídeos sobre atletas", ou "pesquisar e ver alguém fazendo a mesma coisa e funcionando" [02-03 02:39–02:52]. Só depois vira série (Neymar, CR7, Messi) [02-03 02:53–03:06]. Cuidado: a mesma troca aplicada a outros títulos do canal "pode ser que não faça sentido" [02-03 02:25–02:32].
20. **Mude o mínimo possível:** "Eu indico você tentar mudar o menos possível, principalmente no começo" [02-03 04:39], e de novo "para você que está iniciando, eu indico que você mude o menos possível" [02-03 06:05].
21. **Pode reescrever e cortar estrutura dispensável:** "(Eles deveriam ser imortais)" é estrutura, "então eu posso apagar" [02-03 05:27]. "Como morreu cada" pode virar "Assim morreu cada" e "vai manter mais ou menos a mesma ideia que já está validada" [02-03 05:57–06:01].
22. **Pesquise** se o novo tema + subtema já existem. Vale a mesma regra do banco de dados da 1.0 [02-02 05:29]; na própria aula, "Bizarro Iceberg da Ufologia" leva a ressalva "deve ter um monte de vídeo assim" [02-03 06:53].

### Parte E: gerar opções A/B e validar
23. Gere duas opções que preservem tema + subtema (para a 1.0) ou o subtema (para a 2.0). O curso mostra os pares abaixo, e a escolha fica no "feeling" [02-02 08:15–08:19]:
    - **A = literal/fiel** (100% do que funcionou, só traduzido/adaptado), por exemplo "15 fatos repugnantes de higiene na Idade Média" [02-02 08:26].
    - **B = redação polida** com o mesmo subtema, por exemplo "Os hábitos mais repugnantes de higiene da Idade Média" [02-02 09:19]. Na 2.0, B pode ser outro tema equivalente ou uma reescrita do tipo "Assim morreu cada…".
24. Passe as duas no **checklist** abaixo e entregue `titulos.json`.

## Regras e números
- O título é "a coisa mais importante para um vídeo viralizar … mais do que Thumbnail, mais do que qualquer outra coisa" [02-01 00:23–00:31].
- O tema puxa público ("ele abrange muita gente"), mas sozinho dá um "vídeo genérico" ("A história dos deuses gregos") [02-01 05:25–05:47]. "O que de fato faz entregar é o subtema" [02-01 05:49].
- O subtema "é o que de fato faz as pessoas clicarem e o YouTube entregar como uma coisa diferente, uma coisa nova" [02-01 05:59].
- **O YouTube só lê tema + subtema** [02-02 05:16]. Ele busca "no banco de dados dele e ver que existe um vídeo igual ele não vai entregar" [02-02 05:29]. Trocar só a estrutura não cria vídeo novo aos olhos dele [02-02 06:07–06:41].
- **Risco de repetir tema + subtema:** se já existe "recordes mais bizarros + futebol brasileiro" em português, "não adianta você adicionar mais coisas" [02-02 06:38–06:41]. Um ângulo diferente sobre a mesma coisa "já não seria Modelagem 1.0" [02-02 06:43–06:47].
- **Pode trocar:** na 1.0, a tradução, o tema adaptado à cultura e a redação/estrutura (sinônimo, "mais", artigo). Na 2.0, o tema por um equivalente e a estrutura (cortar parênteses, "Como"→"Assim").
- **Não pode trocar:** o subtema, em nenhuma das duas [02-03 00:23]. Na 1.0 também não se troca o tema; no máximo se adapta à cultura [02-03 00:29–00:33].
- Só modele o que está performando **agora**: canal recente, até ~1 mês para conteúdo fácil de replicar [01-02 05:50; 07:05] e no máximo ~6 meses para conteúdo especializado [01-02 09:34–09:46]. Canal com 6 meses em conteúdo fácil: "já é um nicho que está morto" [01-02 03:37]. (A mineração de títulos fica em aula posterior [02-02 09:33].)
- Modelar é fazer "exatamente aquele conteúdo, do seu jeito, sem copiar" [01-02 11:05]. É o caminho até "aprender o idioma do YouTube" [01-02 01:29].
- Chance: modelar dá "uma chance desse vídeo viralizar muito, muito, muito maior do que um título que você cria 100% da sua cabeça" [02-03 06:59].
- Exemplo real da aula: canal de aluno do Grimório com 259 mil visualizações em dois dias [02-01 01:03].

## Diferença 1.0 × 2.0
| | Modelagem 1.0 | Modelagem 2.0 |
|---|---|---|
| O que faz | Traduz e adapta à cultura | Troca o tema por outro equivalente |
| Subtema | Intocado | Intocado |
| Tema | Igual, no máximo adaptado à cultura (futebol espanhol→brasileiro) | Trocado (futebol→Fórmula 1) |
| Idioma | Muda (outro país) | Pode ser o mesmo |
| Risco | Menor: "a mais fácil e a mais assertiva" [02-02 00:12] | Maior; sobe quanto mais longe da categoria |
| Quando | Sempre primeiro | Quando a 1.0 "alguém já fez" [02-03 06:59] |

Detalhe que o curso marca: futebol espanhol → futebol italiano/alemão ainda é **1.0** (só outra cultura), e futebol → Fórmula 1 é **2.0** [02-03 01:21–01:33].

## Exemplos do curso (títulos inteiros, como na tela)
Decomposição completa e tela de cada um em `references/exemplos.md`.
- "Como Morreu Cada Deus Grego (Eles Deveriam Ser Imortais)", "Como Morreu Cada Herói Nórdico" e "Como Morreu Cada Grande Vilão Grego (Parte 1)" [02-01 tela 06:53]
- "Zerei Gran Turismo 4 usando só carro barato" [02-01 02:42]
- "O Bizarro Iceberg da Idade Média" [02-01 03:10]
- "As melhores cidades dos Estados Unidos" (só para achar o tema) [02-01 01:29]
- 1.0: "Los récords más absurdos del fútbol español" → "Os recordes mais absurdos do futebol brasileiro" [02-02 00:49–01:47]
- 1.0: "Estados italianos que são dominados pela máfia" / "Estados japoneses que são dominados pela Yakuza" → "Estados brasileiros que são dominados pelo crime organizado" [02-02 03:19–04:08]
- 1.0: "15 REPUGNANT facts about hygiene in the Middle Ages 🏰" → "15 fatos repugnantes de higiene na Idade Média" → "OS HÁBITOS MAIS REPUGNANTES DE HIGIENE NA IDADE MÉDIA 🏰" (na tela; na fala, "…da Idade Média") [02-02 06:59–09:31]
- Contraexemplo: "Esses são os 8 recordes mais bizarros do Futebol Brasileiro" [02-02 06:07]
- 2.0: "Os 8 recordes mais bizarros do Fórmula 1" (sic, na tela) [02-03 tela 07:30]; fora da categoria: "Os 8 recordes mais bizarros do Ayrton Senna" [02-03 02:13]
- 2.0: "Zerei Need for Speed Underground 2 usando só carro barato"; mudança grande demais: "Zerei Elden Ring sem usar armas" [02-03 03:54; 04:47]
- 2.0: "Assim Morreu Cada Inimigo do Goku" [02-03 05:57]
- 2.0: "O Bizarro Iceberg da Ufologia" (descartado: "…da Idade Moderna") [02-03 06:19–06:36]

## Como aplicar num caso (exemplo trabalhado do curso: higiene na Idade Média, 02-02)
1. **Referência:** "15 REPUGNANT facts about hygiene in the Middle Ages 🏰", em inglês. O professor finge que é título "novo, performando muito bem, que ninguém fez" [02-02 07:22]. No caso real, confira views e idade (passo 1).
2. **Decompor:** tema = "Idade Média"; subtema = "fatos repugnantes de higiene"; estrutura = "15", "sobre/na" e o castelinho 🏰 [02-02 08:43–08:53].
3. **Escolher a modelagem:** é de outro idioma e ainda não existe no destino, então **1.0** [02-02 00:27].
4. **Traduzir:** manual, Google Tradutor e Claude deram "15 fatos repugnantes sobre a higiene na Idade Média" [02-02 07:59–08:14].
5. **Adaptar à cultura?** Idade Média não é tema local, então nada a adaptar (compare com futebol espanhol → brasileiro).
6. **Polir sem mexer no subtema:** "fatos" → "hábitos" ("uma palavra que talvez faça mais sentido para a gente") [02-02 07:37]; "15" sai e entra "mais": "Os hábitos mais repugnantes de higiene da Idade Média". É "o mesmo subtema … e o mesmo tema também" [02-02 09:01–09:11].
7. **A/B:** A = "15 fatos repugnantes de higiene na Idade Média" (100% fiel); B = "Os hábitos mais repugnantes de higiene da Idade Média 🏰" (polido). Escolha por feeling [02-02 08:15–08:21].
8. **Pesquisar** "fatos/hábitos repugnantes higiene Idade Média" no YouTube em português. Se já existe, o YouTube "não vai entregar" [02-02 09:49]; nesse caso, vá para o passo 9.
9. **Multiplicar:** repita para espanhol, italiano, polonês, francês, alemão [02-02 09:59]. Se todos já existem, faça a **2.0**: mantenha "hábitos repugnantes de higiene" e troque o tema por outro da mesma categoria, testando se faz sentido (passos 16–19).

Saída deste caso:
```json
{"opcoes":["15 fatos repugnantes de higiene na Idade Média","Os hábitos mais repugnantes de higiene da Idade Média 🏰"],
 "referencia":"15 REPUGNANT facts about hygiene in the Middle Ages 🏰",
 "porque":"Modelagem 1.0: tradução literal (A) e redação polida com o mesmo tema+subtema (B) [02-02 08:21; 09:01-09:31]"}
```

## Checklist para validar um título
- [ ] A referência está performando **agora** (recente, com views)? [01-02 05:50] [02-02 07:20]
- [ ] Tema, subtema e estrutura estão identificados por escrito? [02-01 05:07]
- [ ] O subtema da opção é **o mesmo** da referência (só sinônimo ou "mais")? [02-02 03:04; 09:05]
- [ ] Na 1.0, o tema foi só traduzido/adaptado à cultura, sem trocar? E a adaptação faz sentido para o público de destino? [02-02 02:28; 04:19]
- [ ] Na 2.0, o tema novo é da mesma categoria **naquilo que o subtema explora**? [02-03 00:37; 06:44]
- [ ] Lido em voz alta, faz sentido? (teste "Rio de Janeiro") [02-03 02:04]
- [ ] Mudou o mínimo possível? [02-03 04:39]
- [ ] Tema fora da categoria? Se sim, está marcado "precisa validar antes de virar série" [02-03 02:39]
- [ ] Busca no destino feita: não existe vídeo com o mesmo tema + subtema? (estrutura diferente não conta) [02-02 05:29; 09:49]
- [ ] Não foi tirado da cabeça? [01-02 01:04]

## Erros comuns (do curso)
- **Traduzir literalmente o tema local:** "é aqui que muita gente erra" ("…futebol espanhol" para brasileiros) [02-02 02:07–02:25].
- **Manter um tema estrangeiro sem apelo:** "Estados italianos que são dominados pela máfia" "não tem tanto apelo assim para o brasileiro" [02-02 04:29–04:41].
- **Achar que mudar a estrutura cria título novo** ("Esses são os 8…") [02-02 06:07–06:38].
- **Trocar o subtema** ("não pode trocar") [02-02 03:04].
- **Achar equivalente pelo rótulo** (Idade Média → Idade Moderna) em vez de olhar o que o subtema explora [02-03 06:19–06:27].
- **Mudar demais** (Gran Turismo → Elden Ring "sem usar armas") [02-03 04:23–04:51].
- **Fazer série de tema fora da categoria sem validar** [02-03 02:41–02:47].
- **Modelar título velho** ou o próprio exemplo inventado da aula: "Você não vai fazer isso com esse título … eu inventei esse título pra explicar" [02-03 03:29–03:38] [02-02 07:20].
- **"Inventar moda":** "o mais importante é não inventar moda" [02-02 09:27].

## Saída esperada
Arquivo `titulos.json` (ou o bloco no chat, se a pessoa preferir):
```json
{"opcoes":["<A: fiel>","<B: polida ou tema equivalente>"],
 "referencia":"<título de referência inteiro, como está>",
 "porque":"<modelagem 1.0|2.0 + tema/subtema/estrutura + [aula mm:ss]>"}
```
Junto, em texto curto: a decomposição (tema / subtema / estrutura), o resultado da busca de duplicata e o checklist marcado. Nada é publicado.

## Opinião (não é do curso)
- O curso não fala de "teste A/B" do YouTube. As duas opções aqui seguem o par literal × polido que o professor mostra; usar o recurso de teste de títulos da plataforma é sugestão minha.
- Na busca de duplicata, vale procurar também os sinônimos do subtema ("bizarros"/"absurdos"), porque o exemplo da aula sugere que o YouTube trata os dois como o mesmo assunto. Isso é inferência minha.
- As cores de sublinhado mudam entre as aulas: na 02-01, vermelho = tema e verde = subtema; na 02-02 e na 02-03, as cores se invertem. Não dependa da cor dos prints.

## Fontes
- Aulas 02-01, 02-02, 02-03 e 01-02, vistas inteiras; notas em `../professor-youtube/references/aulas/`.
- Notas `../professor-youtube/references/aulas/02-01.md`, `02-02.md`, `02-03.md` e `01-02.md`
- Quadros: 02-01/000641 (tela final com cores), 02-02/000721, 000750 e 001095, 02-03/000795, 000856, 001442 e 002053
