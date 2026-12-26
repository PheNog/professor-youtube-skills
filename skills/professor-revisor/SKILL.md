---
name: professor-revisor
description: >-
  Revisa um vídeo antes de publicar, com o checklist completo do curso: referência, título, capa, roteiro, edição e canal. Use ao pedir "revisa esse vídeo", "está pronto para postar?", "o que o curso mandaria mudar aqui?" ou quando um vídeo saiu e não entregou.
---

# Professor revisor: o checklist final do curso

> Os caminhos `scripts/`, `references/` e `../` partem da pasta desta skill. Rode os scripts pelo caminho completo e salve os resultados na pasta de trabalho da pessoa. No Mac e no Linux, use `python3`.

Junta numa revisão só os checklists e os erros comuns das skills `professor-*`. Cada item traz a aula e o minuto. Para entender o porquê de um item, abra a skill de origem.

## Quando usar
- A pessoa manda "revisa esse vídeo/título/capa/roteiro" ou "o que o curso mandaria mudar aqui?".
- Antes de publicar o 1º vídeo de um canal novo.
- Quando um vídeo saiu e não entregou, para achar a causa. Nesse caso, junte com a `professor-metricas`.

## Entradas
- A **referência** modelada: o título inteiro, a capa, o link, as views, a idade e o canal (com nº de vídeos e idade do canal).
- **O vídeo a revisar:** título (A/B), capa, roteiro ou texto narrado, e o vídeo editado ou um link, se houver.
- Opcional: os números do Studio, se o vídeo já saiu.

Se faltar a referência, o 1º apontamento é exatamente esse: "sem modelo validado, o curso manda não inventar" [01-02 01:04].

## Passo a passo
1. **Referência.** Confira se é recente e está entregando agora, e se o canal é recente, com poucos vídeos e bastante resultado [03-01 24:17]. Confira também se é um vídeo que se destacou da média do canal [06-05 10:04]. Detalhes em `professor-minerar-nicho`.
2. **Título:** aplique o checklist A.
3. **Capa:** aplique o checklist B.
4. **Roteiro:** aplique o checklist C.
5. **Edição:** aplique o checklist D.
6. **Canal e upload** (se for o 1º vídeo ou um canal novo): aplique o checklist E.
7. **Pós-publicação** (se já tem números): aplique o checklist F.
8. **Responda** no formato da "Saída esperada": primeiro o que mudar, depois o que está ok.

## A. Título (`professor-titulo`)
- [ ] A referência está performando agora (recente e com views)? [01-02 05:50] [02-02 07:20]
- [ ] Tema, subtema e estrutura da referência estão identificados por escrito? [02-01 05:07]
- [ ] O subtema é o mesmo da referência (só sinônimo ou "mais")? Trocar o subtema não pode [02-02 03:04; 09:05]
- [ ] Na modelagem 1.0, o tema só foi traduzido ou adaptado à cultura, e a adaptação tem apelo para o público do canal? [02-02 02:07–04:41]
- [ ] Na modelagem 2.0, o tema novo é da mesma categoria naquilo que o subtema explora? [02-03 00:37; 06:19–06:44]
- [ ] Lido em voz alta, faz sentido? [02-03 02:04]
- [ ] Mudou o mínimo possível? [02-03 04:39]
- [ ] Se o tema está fora da categoria, está marcado como "validar antes de virar série"? [02-03 02:39]
- [ ] Já existe no próprio canal ou no idioma de destino um vídeo com o mesmo tema + subtema? Mudar só a estrutura não conta como título novo [02-02 05:29; 06:07; 09:49]
- [ ] Não foi tirado da cabeça nem copiado de um título do ChatGPT? [01-02 01:04] [03-02 15:53]
- [ ] Não copiou o título do canal modelo palavra por palavra? [03-05 01:09]

## B. Capa (`professor-capa`)
- [ ] Existe uma capa de referência validada, com link, views e idade? [03-03 03:09]
- [ ] Combina com o título? [03-03 01:36]
- [ ] Está parecida no estilo, mas não igual (pessoa, personagem ou lado trocados)? [03-03 08:01–08:11]
- [ ] Está em 16:9, sem borda preta nem deformação, porque o ChatGPT não obedece "16:9"? [03-03 07:20; 14:28]
- [ ] O canto inferior direito está livre, por causa da minutagem? [03-03 14:59–15:29]
- [ ] Está limpa, com poucos elementos, como o modelo? [03-03 04:37–04:46]
- [ ] Tem texto só se o modelo usa, e nesse caso grande e no mesmo lugar? [04-03 12:48–13:17]
- [ ] Está sem marca d'água da IA? [04-03 12:02–12:24]
- [ ] Brilho, contraste e exposição estão ajustados? [03-03 13:53] [04-03 13:24]
- [ ] Segue o padrão visual das outras capas do canal, sem trocar de estética no meio? [04-03 20:16–20:29] [01-03 23:01]
- [ ] A IA não gerou nenhum erro (pessoa trocada, expressão errada)? Compare com o modelo [03-03 06:20] [04-03 10:57]

## C. Roteiro (`professor-roteiro`)
- [ ] O título e a capa vieram antes do roteiro? [03-02 20:39–20:52]
- [ ] O conteúdo entrega o que o título e a capa prometem? Prometer e não entregar derruba a retenção [01-04 14:19–14:27]
- [ ] A introdução modela o gancho da referência (~600 caracteres)? Detalhe em `professor-roteiro`.
- [ ] A duração e o tamanho estão iguais ao modelo, sem inventar formato? [03-02 04:10–04:16]
- [ ] Não sobrou divisão em "seções/capítulos" do ChatGPT no texto narrado? [03-02 22:46–22:49]
- [ ] Não trouxe gatilhos de outro nicho? [03-02 14:29–14:54]
- [ ] Foi lido em busca de absurdos? [03-04 11:37–12:29]

## D. Edição (`professor-edicao`)
- [ ] Tem todos os elementos do modelo (música, legenda, nº de imagens, efeitos)? Faltar elemento é erro [03-02 09:16–09:41]
- [ ] Não está pior que o modelo? "se for pra fazer os vídeos piores… não faz" [03-02 05:37]
- [ ] A música está baixa e com licença conferida? [03-04 07:23; 08:07]
- [ ] As imagens são novas, sem reaproveitar de outro vídeo? Repetir dentro do mesmo vídeo pode [03-04 05:55–06:07]
- [ ] O efeito está fraco, sem tremer demais? [03-04 02:47–03:08]
- [ ] A narração está contínua, sem buracos? [03-05 03:41–03:58]
- [ ] Foi comparado lado a lado com o vídeo modelo? [03-04 10:40]
- [ ] Não gastou horas editando além do que o nicho pede? [03-04 12:39–14:21]

## E. Canal e upload (`professor-canal-setup`, `professor-contingencia`)
- [ ] Marcado como "Não é para crianças", a não ser que seja mesmo infantil? [03-06 10:27–10:41]
- [ ] O telefone foi verificado antes do 1º upload? [03-06 19:19–19:33]
- [ ] Programado para 18h–20h e sem Estreia? [03-06 19:01–19:09]
- [ ] A frequência é constante e a meta é 30 vídeos em 60 dias antes de julgar? [03-06 18:08] [06-03 01:29]
- [ ] Nenhum bot clica no Studio? [05-05 92:56–93:18]
- [ ] A contingência do canal (e-mail, máquina, AdSense) está em ordem? Veja `professor-contingencia`.

## F. Depois de publicar (`professor-metricas`)
- [ ] A CTR foi comparada com o próprio nicho e canal, nunca com um número universal? [01-04 01:59; 02:41]
- [ ] A retenção foi lida pela duração média, não pela %? [01-04 03:53]
- [ ] Com CTR baixa, conferiu tema e título antes de culpar a capa? [01-04 01:24]
- [ ] Testa uma variável por vez e não conclui com um vídeo só? [06-03 08:05; 09:22]
- [ ] Não mudou o conteúdo de um canal com menos de 3–4 meses? [06-05 03:50]
- [ ] Modelou título e capa juntos? Modelar só um deles dá zero impressão [03-07 02:07; 04:41]

## Saída esperada
Responda curto:

```
Mudar:
1. <o que> — <por quê> (<aula mm:ss>)
2. ...
Ok: título 1.0 com subtema mantido; capa limpa; ...
Opinião (não é do curso): ...
```

Para título e capa, cite o título da referência inteiro, sem cortar.

## Opinião (não é do curso)
- O curso não tem uma etapa formal de "revisão final". Esta skill é a junção dos checklists e erros comuns das aulas, organizada em ordem de produção.
- A ordem do passo a passo (referência → título → capa → roteiro → edição → canal → métricas) segue a ordem em que o curso ensina a produzir.

## Fontes
Checklists e erros comuns de `professor-titulo`, `professor-capa`, `professor-roteiro`, `professor-edicao`, `professor-canal-setup`, `professor-contingencia`, `professor-metricas` e `professor-minerar-nicho`. As aulas citadas estão em `../professor-youtube/references/aulas/`.
