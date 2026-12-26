---
name: professor-canal-setup
description: >-
  Passo a passo para criar, configurar, aquecer, resetar ou trocar o nicho de um canal dark no YouTube, com nome, descrição, tags e configurações prontos para colar (aulas 01-03, 03-06 e 05-01). Use ao pedir "vou abrir um canal novo", "configura meu canal", "que configurações eu coloco no upload", "preciso aquecer a conta" ou "meu canal foi recusado na monetização".
---

# Professor — criação, configuração e reset de canal

> Os caminhos `scripts/`, `references/` e `../` partem da pasta desta skill. Rode os scripts pelo caminho completo e salve os resultados na pasta de trabalho da pessoa. No Mac e no Linux, use `python3`.

Esta skill reproduz o que o curso ensina sobre: conta e aquecimento, nome, @, descrição, foto, verificação, upload (título, descrição, tags, "para crianças", categoria, idioma, programação), configurações do canal (moeda, país, palavras-chave, padrões de envio), frequência de postagem, tempo de teste, recusa de monetização e **reset de canal × canal novo**. Tudo com citação `[aula mm:ss]`. O que o curso não cobre está marcado como **"o curso não ensina"**. Opinião separada no fim.

Limites: a skill não cria contas, não publica, não paga e não digita senha nem telefone. Ela **produz o passo a passo e os textos prontos para colar**; quem clica é a pessoa.

## Quando usar
- "Vou abrir um canal novo, me passa o passo a passo do curso."
- "Quais configurações eu coloco no canal / no upload?"
- "Preciso aquecer a conta?" / "Quantos vídeos por dia?"
- "Meu canal foi recusado na monetização, e agora?"
- "Vale resetar meu canal ou criar outro?" / "Como mudo o nicho do canal?"

Não usar para: contingência (VPN, multilogin, AdSense separados) → skill `professor-contingencia`.

## Entradas
1. Nicho/subnicho e o canal que está sendo modelado (já escolhido antes; o curso cria o canal **depois** de fazer o 1º vídeo) [03-06 00:00], [01-03 10:22].
2. Título, thumbnail e o 1º vídeo prontos [03-06 00:00].
3. A conta Google usada para estudar o nicho (o curso reaproveita essa mesma conta) [03-06 06:18].
4. Para reset: situação do canal (inscritos, monetizado ou não, desmonetizado e por quê) [05-01 00:12–03:15].

## Passo a passo

### A. Antes de criar: conta e "aquecimento"
1. **Não precisa aquecer conta** (posição da aula 01-03): crie a conta, use-a para estudar o nicho e "treinar o algoritmo" (~1 hora), crie o canal e poste — pode ser no mesmo dia [01-03 10:52–12:01]. "Já aconteceu do primeiro vídeo já sair entregando de uma conta que eu criei no mesmo dia" [01-03 11:57].
2. **Não pareça robô**: nada de criar algo como 14 e-mails num dia ou postar "um milhão de vídeos" [01-03 10:55–11:26].
3. **Nuance da live 05-05** (mesmo professor, depois): *e-mail antigo* → "criar o canal e já postar o vídeo"; *e-mail novo* → "aí é bom aquecer": usar no dia a dia, assistir vídeos do nicho nessa conta em vez da sua pessoal [05-05 137:58–139:13], [05-05 141:35–141:48]. "Ideal é criar tipo um e-mail por semana" e ir deixando aquecendo [05-05 140:55–141:20].
   - Na aula convidada de contingência (Jota), o aquecimento é de ~2 dias no celular antes de levar a conta para a máquina virtual → ver `professor-contingencia` [05-03 16:29–16:43].
4. Faça o 1º vídeo **antes** de criar o canal para medir se dá para postar 1 ou 2 por dia [01-03 10:22–10:51].

### B. Identidade do canal (Studio › Personalização › Perfil)
5. **Use a mesma conta/canal criado para estudar o nicho**; só troque nome, @, descrição e foto [03-06 06:18–06:36].
6. **Nome**: peça ao ChatGPT: *"Eu estou criando um canal no YouTube com o tema de [tema]. Me dê 20 sugestões de nome para meu canal."* [03-06 04:24–04:46].
   - Critérios: fácil de lembrar e de falar, "como nome de marca" [03-06 05:08–05:20]; **deixar explícito o subnicho** no nome ("Soldados do Brasil 1944" — "praticamente está tudo resumido aqui") [03-06 05:28–06:09]; evitar nome que provavelmente já existe ("Heróis da FEB, eu acho que já tem") [03-06 05:24].
   - "Não importa" além disso: "tem muita gente que fica achando que isso daqui importa. Não importa" [03-06 05:04–05:08].
7. **Identificador (@)**: ele digita o próprio nome do canal ("Soldados do Brasil 1944") e confere se foi aceito ("Foi, então vai ser isso mesmo") [03-06 06:49–06:58]. Tela mostra: nome e @ podem ser mudados 2 vezes em 14 dias (texto do próprio Studio, quadro 03-06/000083).
8. **Descrição do canal**: ChatGPT — *"Crie uma descrição curta e rápida sobre o meu canal [nome]"* — e ajuste à mão [03-06 06:59–07:22].
9. **Foto (ícone)**: no padrão estético do canal e dos canais modelados [03-06 07:23–07:46]. Estilo do professor: ícone minimalista preto em fundo branco. Prompt: *"Quero fazer um ícone minimalista com fundo branco e o ícone preto sobre o meu canal com esse nome. O que pode ser o ícone?"* → escolher a sugestão (ex.: "capacete da FEB com uma serpente fumando") → *"Gera essa imagem com o fundo branco e o ícone preto, quero que seja minimalista"* → se vier texto: *"faz só o ícone, sem nada escrito"* [03-06 08:09–09:11]. Outro estilo: mande print de referência e peça "nesse estilo gráfico" [03-06 09:18–09:29]. Publicar → a foto/@ demoram um pouco para atualizar [03-06 09:41–09:53].
10. **Banner**: o curso não ensina passo a passo. Só a regra: definir estilo de thumbnail, foto e **banner** no começo e manter até o fim [01-03 22:50–23:17].
11. **Identidade visual fixa**: "Tu tem que fazer o teu público bater o olho na thumbnail e saber que é seu canal" [01-03 23:25].

### C. Verificação (obrigatória antes do 1º upload)
12. **Configurações › Canal › Qualificação para recursos › Recursos intermediários › Verificar número de telefone** [03-06 13:28–13:49].
   - Libera thumbnail personalizada; sem isso "não vai deixar colocar thumb" [03-06 13:11–13:19].
   - "O seu canal não vai entregar direito se você não verificar lá" [03-06 19:29].
   - **Um número vale para 2 canais por ano** [03-06 13:59–14:08]. Pode usar número de mãe, avó, irmão, esposa: serve só para provar que é humano, "nunca mais vai precisar usar" [03-06 14:08–14:40], [03-06 15:29–15:37].
   - Acabaram os números → **número virtual, ~R$ 5–15**, achado em bots de Telegram; peça indicação confiável no grupo de network (ele não indica nenhum) [03-06 14:42–15:48].
   - Ordem do professor: foto e nome → verificar número → só então enviar o vídeo [03-06 16:03–16:13].
13. **Verificação facial ("verificar a cara")**: "é mais para depois", mas "depois tem que verificar também" [03-06 21:52–22:09].

### D. Upload do 1º vídeo (Criar › Enviar vídeo)
14. **Título** (feito antes) e **descrição curta**: ChatGPT — *"Faça uma descrição de vídeo para YouTube nesse título"*, sem ser grande [03-06 00:14–00:41]. Não encher a descrição de tags/palavras-chave: SEO só importa em conteúdo de busca (tutorial, "como resolver tal erro"); canal dark vive de **página inicial e sugeridos** [03-06 00:43–02:59]. No quadro, a descrição do exemplo fecha com CTA "👉 Deixe seu like, inscreva-se e comente…" (quadro 03-06/000235).
15. **Público: "Não, não é conteúdo para crianças"** — sempre, mesmo que criança possa assistir; "para crianças" só se for conteúdo **só** para crianças [03-06 10:10–10:45].
16. **Mostrar mais › Tags**: ChatGPT — *"Crie tags sobre isso [título], 500 caracteres, separadas por vírgula, sem hashtag, inteiramente em português"* → colar [03-06 03:06–03:53], [03-06 10:47–11:41]. Servem para "dar uma ajudada" ao YouTube a entender o público no começo [03-06 03:22–03:33].
17. **Idioma do vídeo**: opcional — "eu nem coloco isso daqui nos meus canais"; o YouTube adivinha [03-06 12:29–12:50].
18. **Categoria**: tanto faz; ele põe **Educação** (canal de história). O canal Mago do Algoritmo está em "Pessoas e blogs" e monetizou com 9 vídeos [03-06 12:50–13:08].
19. **Playlists**: o campo aparece na tela de upload (quadro 03-06/000234), mas **o curso não ensina** nada sobre playlists de canal no YouTube.
20. **Thumbnail**: enviar a capa (exige a verificação do passo 12) [03-06 13:11–13:19], [03-06 19:33–19:40].
21. **Visibilidade**:
   - No começo ele publica na hora em que termina, sem ligar para horário [03-06 16:43–17:02].
   - Se quiser horário fixo (canal BR): **18h, 19h ou 20h** [03-06 17:06–17:22].
   - Estratégia de lote: fazer vários vídeos e programar 1 por dia (dia 27 às 18h, 28 às 18h, 29 às 18h… 5 ou 10 dias) [03-06 17:33–17:54].
   - **Não usar "Estreia"** em canal sem público, principalmente em lote ("vai ficar um monte de vídeo que vai sair daqui 10 dias") [03-06 18:38–19:11].

### E. Configurações do canal (Configurações › Canal)
Menu visto na tela: Geral · Canal (Informações básicas / Configurações avançadas / Qualificação para recursos) · Padrões de envio · Permissões · Moderação da comunidade · Info. demográficas · Contratos (quadro 03-06/000286).
22. **Moeda** (Geral): ele usa **real** — "eu gasto em real, eu recebo em real" [03-06 20:29–20:41].
23. **País de residência**: onde você mora (Brasil). **Não** é para onde o vídeo vai: "O seu vídeo vai para Arábia Saudita se você fizer um conteúdo falando em árabe e com título em árabe" [03-06 20:41–21:07].
24. **Palavras-chave do canal**: só para canal de busca (ex.: tutorial de montar guarda-roupa); canal dark de página inicial → deixar vazio — "Eu não coloco nada dos meus" [03-06 21:09–21:48].
25. **Padrões de envio**: opcional — tags/descrição fixas (ex.: link do seu curso sempre na descrição), visibilidade, idioma; ele não usa, põe tudo à mão em cada vídeo [03-06 22:12–22:54].
26. **Não existe configuração secreta**: "Isso daqui é para ajudar um pouco o algoritmo… não tem tanta importância" [03-06 19:48–20:27], [01-03 06:56–08:10].

### F. Depois do 1º vídeo: frequência e teste
27. **Frequência**: o que você aguenta, sem exagero (não 8/dia — risco de spam); 2/dia, 1/dia ou dia sim/dia não valem [01-03 09:10–09:34]. **Comece já na frequência que vai manter depois de monetizar**; pode aumentar (testar), nunca diminuir [01-03 09:34–10:18], [03-06 17:55–18:26].
28. **Tempo de teste**: ~30 vídeos para ver se o canal vai para frente [03-06 04:07–04:12]; iniciante, **no mínimo 60 dias** (pode abrir outro canal em paralelo, mas não largar o 1º antes) [01-03 17:33–17:52]. Ele, experiente, decide em 10–20 dias [01-03 17:17–17:25]. (Em 06-06 ele usa a marca de **60 vídeos**: "se você postar 60 vídeos e tiver longe de monetizar… pode ser que você deva abandonar", mas não abandona canal perto de monetizar [06-06 03:35–04:25].)
29. **É normal não entregar no começo**: "a exceção é que entrega" [01-03 17:52–18:22].
30. Opção do lote: programar vários, ir para o próximo canal e depois olhar a Analytics [03-06 23:06–23:59].
31. **Não misturar shorts e longos em canal dark** (públicos diferentes); canal com rosto/autoridade pode [01-03 19:51–20:59].

### G. Monetização recusada ("conteúdo reutilizado")
32. É normal: "a cada três canais que você tentar monetizar, dois vão dar isso" [01-03 03:36–03:45].
33. Tela: "Seu canal não está gerando receita no momento" → **Opção 1 — Faça uma contestação enviando um vídeo** → gravar a tela narrando o processo ("aqui eu gero a imagem, aqui eu gero roteiro, aqui eu jogo no CapCut, eu edito"). Mostrar ChatGPT e imagens de IA não é problema [01-03 04:05–05:39]. Tela citada: análise "em até 14 dias"; Opção 2 = editar e reinscrever depois (quadros 01-03/000166, 000409).
34. Com agente de IA: mostrar o processo de treino (estilo, modelos de edição, de onde busca mídia), não "mando o título e ele faz tudo" [05-05 63:11–64:53].
35. Nunca: não apague nem venda o canal por causa da recusa [01-03 03:28–03:36].

### H. Resetar canal × criar canal novo (aula 05-01)
36. **Regra geral: na maioria dos casos, crie um canal novo** [05-01 00:28–00:32]. Os inscritos antigos são público errado: "não vão servir pra nada além de me atrapalhar" (exemplo com ~3 mil) [05-01 00:42–01:06]. "O esforço que tu vai ter para não entregar para esses inscritos é maior do que adquirir um canal novo e crescer até pegar mil inscritos" [05-01 01:20–01:29]. Canal não monetizado com 20 ou 200 inscritos: não resetar, criar outro [05-01 00:19], [01-03 12:13–12:26], [01-03 13:16–13:21].
37. **Vale resetar quando**:
   - (a) canal **já monetizado e abandonado**: o nicho novo já começa pagando [05-01 01:31–01:52];
   - (b) canal **desmonetizado** (no exemplo, por "conteúdo falso"/fácil: uma imagem só no vídeo todo): remonetizar com conteúdo novo para "limpar o nome", porque "quando cai um canal, os outros canais podem cair. Eles vão buscar pelo IP, pelo AdSense, pelo e-mail" [05-01 01:59–03:12]. Nova tentativa só após **90 dias** (data na tela) [05-01 02:29–02:35].
38. **Reset, passo a passo** [05-01 03:18–07:24]:
   1. YouTube › **Inscrições** → abrir todos os canais → **cancelar a inscrição de todos** (senão as inscrições vão junto para a conta nova) [03:23–03:40], [04:36–04:51].
   2. Avatar › **Trocar de conta › Ver todos os canais › Criar canal** com nome de teste ("Canal de teste" — vai ser apagado) [03:43–04:05].
   3. No canal a resetar: **Configurações › Configurações avançadas › "Mover canal para sua conta Google ou uma conta de marca diferente"** → escolher o canal de teste → **Substituir** (o de teste é excluído) → **Mover canal** [04:11–05:41]. A tela avisa: nome e ícone atualizados; URL não muda; "as informações demográficas do criador de conteúdo… serão excluídas"; atribuições de "Permissões" removidas (quadro 05-01/001134). "Vai ser quase como se fosse uma conta nova" [05:37].
   4. Esperar mover; página inicial vazia = conta resetada [05:43–05:58].
   5. **Studio › Conteúdo** → mostrar 50 por página → selecionar todos → **Editar › Visibilidade › Não listado** (ou **Privado**, se foi desmonetizado) → Atualizar [06:03–06:43].
   6. Em **todo** upload novo, até formar público: **Licença › desmarcar "Publicar no feed de inscrições e enviar notificações aos inscritos"** [06:43–07:04].
   7. **Usar a conta ≥ 1 semana** consumindo o nicho novo; depois voltar a postar [07:09–07:20].
   - A versão resumida da 01-03 (conta de marca nova, ~7 dias, não listar, desligar notificação) é a mesma coisa [01-03 12:42–13:07].

## Regras e números (resumo)
| Item | Regra | Fonte |
|---|---|---|
| Aquecer conta | Não precisa (e-mail antigo); e-mail novo: bom aquecer usando no dia a dia | [01-03 10:52], [05-05 139:03–139:13] |
| E-mails | Não criar ~14 num dia; ideal ~1 por semana | [01-03 10:55], [05-05 140:55] |
| Treino do algoritmo | ~1 hora na conta antes de postar | [01-03 11:05] |
| Telefone | 1 número = 2 canais/ano; virtual R$ 5–15 | [03-06 13:59], [03-06 14:47] |
| Tags | até 500 caracteres, vírgula, sem #, em PT | [03-06 03:06], [03-06 11:20] |
| Para crianças | Sempre "Não", salvo conteúdo só infantil | [03-06 10:10] |
| Horário BR | 18h–20h (opcional) | [03-06 17:12] |
| Estreia | Não usar sem público | [03-06 18:42] |
| Frequência | Não 8/dia; começar na que vai manter; nunca diminuir | [01-03 09:18], [03-06 18:01] |
| Teste | ~30 vídeos; iniciante ≥ 60 dias; 60 vídeos longe de monetizar → pensar em abandonar | [03-06 04:07], [01-03 17:36], [06-06 03:35] |
| Monetizar | 1.000 inscritos + 4.000 h; 500 inscritos = 1ª monetização (membros, sem AdSense nos vídeos) | [01-03 03:15], [05-05 125:15] |
| Recusa | 2 em cada 3 canais na 1ª tentativa; contestar com vídeo | [01-03 03:36] |
| Desmonetizado | Nova tentativa após 90 dias | [05-01 02:29] |
| Reset | ≥ 1 semana de uso antes de postar | [05-01 07:09] |
| Mudar nicho | Só em canal monetizado | [01-03 13:16] |

## Checklist
- [ ] 1º vídeo, título e thumb prontos antes do canal.
- [ ] Conta usada ~1 h no nicho (e-mail novo: aquecida no dia a dia).
- [ ] Nome com subnicho explícito (20 sugestões do ChatGPT), @ igual ao nome.
- [ ] Descrição curta; foto no padrão estético; banner no mesmo estilo.
- [ ] Telefone verificado (Recursos intermediários) antes do upload.
- [ ] Upload: descrição curta, "Não é para crianças", tags ≤ 500 caracteres, categoria qualquer, thumb.
- [ ] Publicar ou programar (18–20h); sem Estreia.
- [ ] Moeda real, país Brasil, palavras-chave vazias (canal dark).
- [ ] Frequência decidida e mantida; meta de 30 vídeos / 60 dias.
- [ ] Reset: só se monetizado-abandonado ou desmonetizado; desinscrever, mover para conta de marca, não listar/privar, desligar notificação, 1 semana de uso.

## Erros comuns (segundo o curso)
- Gastar tempo em "configuração secreta", hashtag secreta ou SEO num canal dark [01-03 06:56–08:10], [03-06 19:48–20:27].
- Marcar "conteúdo para crianças" porque criança pode assistir [03-06 10:27–10:41].
- Postar sem verificar o telefone (sem thumb e entrega ruim) [03-06 19:19–19:33].
- Começar com 3/dia e cair para 1/dia após monetizar [03-06 18:08–18:13].
- Pôr outro país em "país de residência" achando que muda o público [03-06 20:43–20:59].
- Usar Estreia em vídeos programados num canal sem público [03-06 19:01–19:09].
- Resetar canal pequeno não monetizado em vez de criar outro [05-01 00:19–01:29].
- Resetar sem se desinscrever dos canais (leva o histórico junto) [05-01 04:36–04:51].
- Esquecer de desligar a notificação aos inscritos após o reset [05-01 06:53–07:04].
- Apagar/vender o canal após a 1ª recusa de monetização [01-03 03:28–03:45].
- Criar muitas contas/e-mails de uma vez (comportamento de robô) [01-03 11:16–11:26].
- Deixar bot clicar no Studio (cliques sempre no mesmo lugar = robô); use a API [05-05 92:56–93:18].
- Mudar de padrão de thumbnail/estética a cada vídeo [01-03 23:01–23:23].

## Opinião (não é do curso)
- Há tensão entre "não precisa aquecer" (01-03) e "e-mail novo, aí é bom aquecer" (05-05) / 2 dias do Jota (05-03). Leitura prática: conta antiga → posta direto; conta recém-criada → alguns dias de uso normal antes. Isso é interpretação, não regra do curso.
- Pedir número de telefone de parentes e comprar número virtual em bot de Telegram tem risco (privacidade, golpe). A skill não executa nada disso; decisão da pessoa.
- O curso não cobre banner, playlists, link na bio, marca d'água nem seções da página inicial. Se a pessoa quiser, tratar como decisão própria, fora do método.

## Fontes
- Aula 01-03 "Tudo que você precisa saber antes de começar" — transcrição completa lida (00:00–26:59); quadros 000166/000409 (tela de recusa) via notas.
- Aula 03-06 "Criação + configuração do canal" — transcrição completa (00:00–24:04); quadros 000083 (Perfil), 000234/000235/000253 (upload), 000286 (Configurações › Canal), 000288 (vídeo programado).
- Aula 05-01 "Como resetar o canal e mudar o nicho" — transcrição completa (00:00–07:24); quadros 001134 (Mover canal), 001714 (Licença/notificar inscritos).
- Complementos citados: 05-05 [63:11–64:53], [92:56–93:18], [125:15], [137:58–141:48]; 06-06 [03:35–04:25].
- Detalhe das telas e prompts: `references/telas-e-prompts.md`.
