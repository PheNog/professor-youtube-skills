---
name: professor-contingencia
description: >-
  Plano de contingência para vários canais no YouTube: VPN, multilogin, e-mails e AdSense separados, quantos canais por conta e o que fazer se um cair (aula 05-03 e trechos da 05-05). Use ao pedir "como separo meus canais", "quantos canais por AdSense", "preciso de VPN" ou "um canal meu caiu, e agora?".
---

# Professor — contingência de canais (VPN, multilogin, contas, AdSense)

> Os caminhos `scripts/`, `references/` e `../` partem da pasta desta skill. Rode os scripts pelo caminho completo e salve os resultados na pasta de trabalho da pessoa. No Mac e no Linux, use `python3`.

Reproduz a aula convidada de contingência do **Jota Trindade** (aluno; YouTube desde 2020, dark desde 2023) [05-03 01:02–01:14] e as respostas do professor **Lucas** sobre contas e AdSense nas lives (05-05, 05-02) e aulas (05-01, 06-06, 03-06). Quando os dois discordam, as duas posições aparecem com a fonte.

Esta skill **não executa nada**: não cria conta, e-mail, MEI ou AdSense, não instala nem assina VPN/multilogin, não paga, não digita senha, código 2FA, telefone ou dado bancário. Ela entrega o plano e o checklist; quem faz é a pessoa. Nunca escreva credenciais em arquivo.

## Quando usar
- "Como separo meus canais para um não derrubar o outro?"
- "Preciso de VPN / multilogin? Qual? Quanto custa?"
- "Quantos canais por e-mail / por AdSense?"
- "Tive um canal desmonetizado/excluído/com strike — e agora?"
- "Posso abrir AdSense no nome de parente / MEI?"

Não usar para: configurar nome, tags, upload, reset de nicho → `professor-canal-setup`.

## Entradas
1. Quantos canais existem, quantos monetizados, em quantas contas Google e quantos AdSense (CPF/CNPJ).
2. Histórico de punição: desmonetização, strike, canal excluído, em qual AdSense/IP/máquina [05-03 06:04–06:51].
3. Nichos (Jota agrupa canais do mesmo nicho) [05-03 17:59–18:11].
4. Faturamento anual estimado (define MEI × ME) [05-03 24:47–25:14] — a pessoa informa; não grave valores em arquivo.

## O porquê (como a aula abre)
- "Contingência é uma estrutura de segurança e organização criada para proteger a operação dos seus canais no YouTube" [05-03 03:21–03:29]: em vez de tudo no mesmo ambiente/computador, separar em **camadas** para que um problema não afete toda a estrutura [05-03 03:29–03:55].
- Caso do Jota: 3 canais grandes de espiritualidade perdidos de uma vez — strike em um, "os outros foram como relacionado" [05-03 02:07–02:21]; quando uma rede cai, "o nosso lucro daquela estrutura o YouTube pega de volta" [05-03 03:01–03:11].
- Lucas: "quando cai um canal, os outros canais podem cair. Eles vão buscar pelo IP, pelo AdSense, pelo e-mail" [05-01 02:50–03:03]. "Só o YouTube tem essa frescura" — no TikTok ele tem ~30 contas sem contingência [05-05 114:50–115:14], [05-05 119:23–119:28].
- Estrutura do slide (quadros 05-03/000082, 000098): 1. VPN/conexão → 2. Multilogin/máquinas virtuais → 3. Conta Google → 4. Primeiro acesso → 5. Segurança + autenticação em dois fatores → 6. Canais por conta de e-mail → 7. AdSense/CPF-PJ.

## Passo a passo

### 1. VPN (camada de IP) [05-03 04:53–12:24]
1. Usar **VPN paga**: Jota usa **NordVPN** ("o primeiro que eu achei… nunca me deu problema", 1 ano de uso) [05-03 06:57–07:15]. Preço: "cento e pouco, duzentos e pouco… pro ano inteiro"; "mais fácil você pagar 200 reais aqui… o ano inteiro" [05-03 11:43–12:24]. Plano anual ou mensal, como quiser [05-03 26:58–27:06]. "É o único serviço que eu uso pago" [05-03 11:35].
2. Baixar no site (Google "NordVPN", 1º link), instalar, criar conta, conectar [05-03 07:17–07:59].
3. **IP sempre no Brasil** — servidor São Paulo [05-03 05:01–05:09], [05-03 08:07–08:12]. Motivo: regras fiscais por país; simular EUA estando no Brasil → "ele vai banir sua conta de AdSense". Canal em inglês tem retenção de **30% na fonte**; em português "muito menos" [05-03 05:09–05:53], [05-03 10:23–10:29].
4. **Conferir o risco do IP**: Google "meu IP" → copiar → colar no **Scamalytics** [05-03 08:29–09:22]. Risco médio → reconectar a VPN em outro servidor e checar de novo [05-03 09:22–09:59]. Regra: **pontuação ≤ 4**; acima disso, reconecta [05-03 10:07–10:23]. (Quadro 05-03/000545: "Baixo risco… Pontuação de Fraude: 0".)
5. **Por que VPN e não proxy/IP dedicado**: IP comprado às vezes vem com risco de fraude alto e trocar com o fornecedor "é uma canseira"; a NordVPN troca sozinha IPs que ficam arriscados [05-03 10:29–11:26].
6. **Se já houve punição** (desmonetização, canal excluído) na sua rede: "o primeiro passo é mudar o IP da sua internet" — o YouTube pode usar IP + fingerprint do PC e dar **shadow ban** ("você está ali postando todos os dias… e seu canal não cresce. Talvez seja por isso") [05-03 06:04–06:51], [05-03 08:18–08:29]. A VPN evita ter de ligar para o provedor para trocar IP [05-03 11:59–12:14].

### 2. Multilogin / máquina virtual (camada de fingerprint) [05-03 12:26–15:25], [05-03 18:36–19:52]
7. Navegador antidetecção = "máquina virtual onde você vai acessar suas contas de forma separadas"; **cada rede de canais numa máquina virtual diferente** [05-03 12:27–12:40].
8. Ferramentas: **MoreLogin** (preferida, mostrada) e **AdsPower** [05-03 12:40–12:55]. Ambas: **2 perfis grátis**; mais que isso é pago [05-03 18:36–18:48], [05-03 19:14–19:21]. **Dolphin** (Anty): 5 perfis grátis, Jota nunca usou, "todas as pessoas que eu conheço que usam falam que é bom" [05-03 19:23–19:46].
   - Jota: MoreLogin no começo; **quando o canal está perto de monetizar ou monetizou, passa para o AdsPower** [05-03 18:59–19:21].
9. MoreLogin: Google "more login" → baixar → instalar → criar conta (pode ser com conta Google; código por e-mail) [05-03 12:55–13:27].
10. **New profile** → pode deixar SO e navegador padrão → Confirmar [05-03 13:29–13:52].
11. A cada perfil novo: **⋮ › Refresh Fingerprint** → confirmar [05-03 13:55–14:29]. Renomear "rede 1", "rede 2" → **Start** [05-03 14:29]. Conferir que o IP mostrado no perfil é o da VPN ("final 205, final 205, sua rede está protegida") [05-03 14:29–15:25]. (Quadros 05-03/001090 e 001005: perfis "REDE 1"/"REDE 2"; tela do perfil com Country/region Brazil, São Paulo; NordVPN "Protegido".)

### 3. Contas Google (camada de identidade) [05-03 15:29–17:49]
12. **Não levar** os e-mails/canais da máquina pessoal para as máquinas virtuais: criar **e-mails novos** [05-03 15:42–15:56].
13. Como o Jota cria: **celular antigo** (de casa ou comprado), **formatado**, **chip novo**, **só 4G** — nunca no Wi-Fi de casa, "senão ele vai pegar o meu IP" [05-03 16:02–16:21].
14. No celular: criar o e-mail + o canal/conta do YouTube → **usar ~2 dias ("aquecendo")** → logar a conta na máquina virtual (perfil) → fica logado nos dois [05-03 16:24–16:47].
15. Na máquina virtual: configurações básicas e **2FA** — Google Authenticator, e-mail ou telefone [05-03 16:47–17:05].
16. **Nunca reaproveitar e-mail ou número de telefone** usado em conta que "possa ter dado algum problema" — o Google liga as contas [05-03 17:05–17:25].
17. **Só deslogar do celular depois de 1 semana** logado na máquina virtual e com o **código de recuperação** (do autenticador ou e-mail de recuperação) garantido [05-03 17:37–17:49]. O código fica com a pessoa, fora de qualquer arquivo desta skill.
18. Posição do Lucas sobre aquecimento (para comparar): e-mail antigo → cria canal e posta; e-mail novo → "é bom aquecer" usando no dia a dia; ideal criar "um e-mail por semana" e ir aquecendo [05-05 138:58–141:48]. Na 01-03 ele diz que não precisa aquecer, só não agir como robô (ex.: 14 e-mails num dia) [01-03 10:52–11:26].
19. Telefone de verificação do canal (Studio): 1 número = 2 canais/ano; número virtual R$ 5–15 [03-06 13:59–14:47]. Cruzar com a regra 16: número ligado a conta problemática não se reaproveita.

### 4. Quantos canais por e-mail e por máquina [05-03 17:49–18:33]
20. **Máximo 2 canais por e-mail**, e **do mesmo nicho** ("tem uns nichos que tem riscos mais do que o outro") [05-03 17:49–18:17].
21. **Máximo 3 e-mails por máquina virtual**; ele divide as contas "por máquina virtual e por AdSense" [05-03 18:17–18:33].

### 5. AdSense separados (camada financeira) [05-03 19:52–28:16]
22. Erro comum: todos os canais monetizados numa única conta AdSense, normalmente no **CPF** [05-03 20:11–20:24].
23. Casos do Jota (o mais importante da aula):
   - 4 canais no mesmo AdSense → 1 **excluído** pelo YouTube → **3 dias depois** os outros perderam alcance "de forma drástica" [05-03 20:45–21:06].
   - Repetiu com uma 2ª conta AdSense (3 canais; perdeu 1, os outros caíram) [05-03 21:14–21:29].
   - Um 4º canal indo bem (~50 mil views) foi ligado a esse AdSense uma semana após a exclusão → **no dia seguinte as visualizações caíram drasticamente** [05-03 21:29–22:07].
   - Regras oficiais "sempre uma incógnita"; na experiência dele: **desmonetizado** → normalmente desmonetiza os outros "por correlacionado"; **strike** (direitos autorais etc.) → penaliza os relacionados ("evasão"); **excluído** → "normalmente não", mas aconteceu 2 vezes com ele [05-03 22:28–23:36].
24. **Quantos por AdSense**:
   - Jota: **mais de 2 canais monetizados → dividir**; o **3º canal já vai para um AdSense novo** [05-03 23:52–24:24].
   - Lucas (05-02): fora canal de música ("ainda é muito seguro"), "no máximo uns **3 por AdSense**" [05-02 26:01–26:10], [05-02 26:46–26:54].
   - Lucas (05-05, para quem não tem parente/MEI): "eu deixaria uns **3, 4** no mesmo AdSense" [05-05 99:39–99:50].
   - Rede de canais que **não monetiza por AdSense** (infoproduto) não tem esse problema: "pode ter canais infinitos" [05-02 18:26–18:47].
25. **Como abrir o 2º AdSense**:
   - **MEI** (CNPJ aberto pela internet) → abrir AdSense nele [05-03 24:06–24:24]. Slide: se nunca teve problema e só tem AdSense no CPF, "aconselho abrir um CNPJ e já criar uma nova conta de AdSense" (quadro 05-03/001314).
   - Limite do MEI: até **R$ 81 mil/ano**; acima, **ME** com contador (dar baixa no MEI); como ME pode ter **vários CNPJs** (MEI só um) [05-03 24:47–25:53].
   - Sem MEI agora: **AdSense no nome de familiar** (mãe, irmã, pai) — com os **dados bancários dessa pessoa** (se recebe por Husky, conta Husky no nome dela); "todo esse processo dentro do nome" dela [05-03 27:19–28:16]. O Lucas faz o mesmo: AdSense novo "no nome de outra pessoa" para um canal [06-06 05:40–05:50].
26. Quando criar o AdSense (Lucas): esperar o canal chegar à monetização e criar **por dentro do Studio › Ganhos** ("Inscreva-se no AdSense para YouTube"); pede e-mail, nome, endereço, telefone; diz "2 a 3 semanas", na prática ~3 dias úteis; depois +2–3 dias úteis de análise do canal; chega carta com **PIN** de endereço [06-06 01:47–02:25], [06-06 04:50–06:04]. Já dá para fazer com **500 inscritos** (1ª monetização) [06-06 01:47–02:40], [05-05 125:15–125:25].

### 6. Se um canal cair (desmonetizado, strike, excluído)
27. **Trocar o IP** (VPN) antes de qualquer coisa [05-03 08:18–08:29].
28. **Não ligar canal novo a AdSense que tem canal punido**: canais desmonetizados no mesmo AdSense + 3º canal novo nele → "tem uma chance alta de dar problema… não com certeza" [05-05 110:07–110:40].
29. **Remonetizar os canais desmonetizados para "limpar" o AdSense**; canais novos vão para outro AdSense [05-05 110:25–110:30]. Exceção que o Lucas tem: AdSense com canal desmonetizado + canal monetizado que "não tá caindo" — "não é 100%" [05-05 110:32–110:40].
30. **Desmonetizado por conteúdo fácil/repetitivo**: resetar o nicho do próprio canal e remonetizar após os **90 dias**, para não ficar nenhum canal "desmonetizado por conteúdo falso" ligado aos outros [05-01 01:59–03:12] → passo a passo em `professor-canal-setup` (seção H).
31. Contas novas da rede: e-mail e telefone **nunca** reaproveitados da conta problemática [05-03 17:05–17:25].

### 7. Hábitos que contam como "robô"
32. Não deixar bot clicar no Studio ("dá cliques sempre no mesmo lugar do botão… interpretado como um robô"); automação só pela **API** [05-05 92:56–93:18].
33. Não criar muitas contas de uma vez [01-03 10:55–11:26].

## Regras e números
| Item | Valor | Fonte |
|---|---|---|
| País do IP | Sempre Brasil | [05-03 05:01] |
| Risco Scamalytics | ≤ 4 (ideal 0) | [05-03 10:07] |
| NordVPN | ~R$ 100–200/ano | [05-03 11:43], [05-03 12:14] |
| MoreLogin / AdsPower | 2 perfis grátis cada | [05-03 18:36], [05-03 19:17] |
| Dolphin | 5 perfis grátis (não testado pelo Jota) | [05-03 19:29] |
| Aquecimento no celular | ~2 dias, só 4G, chip novo | [05-03 16:11–16:36] |
| Deslogar do celular | Após 1 semana na VM + código de recuperação | [05-03 17:37] |
| Canais por e-mail | Máx. 2, mesmo nicho | [05-03 17:59] |
| E-mails por VM | Máx. 3 | [05-03 18:24] |
| Canais por AdSense | Jota: > 2 → dividir; Lucas: ~3 (3–4 se não tiver como) | [05-03 23:55], [05-02 26:10], [05-05 99:47] |
| Música | Exceção — "ainda é muito seguro" | [05-02 26:03] |
| MEI | Até R$ 81 mil/ano; um só; acima → ME (vários CNPJs) | [05-03 24:51–25:40] |
| Retenção inglês | 30% na fonte | [05-03 05:43] |
| Queda após exclusão | ~3 dias (irmãos de AdSense); canal novo ligado: dia seguinte | [05-03 20:55], [05-03 22:03] |
| Desmonetizado | Nova tentativa após 90 dias | [05-01 02:29] |
| TikTok | ~30 contas sem contingência | [05-05 115:03] |

## Checklist
- [ ] VPN paga ligada, servidor Brasil, Scamalytics ≤ 4.
- [ ] Um perfil de multilogin por rede, com Refresh Fingerprint; IP do perfil = IP da VPN.
- [ ] E-mails novos criados em celular formatado, chip novo, só 4G; ~2 dias de uso.
- [ ] 2FA ligado; código de recuperação guardado **pela pessoa, fora dos arquivos**; deslogar do celular só após 1 semana.
- [ ] Nenhum e-mail/telefone reaproveitado de conta com problema.
- [ ] ≤ 2 canais por e-mail (mesmo nicho); ≤ 3 e-mails por perfil.
- [ ] A partir do 3º canal monetizado, AdSense separado (MEI/ME ou parente com dados bancários dele).
- [ ] Canal novo nunca entra em AdSense com canal punido.
- [ ] Nada de bot clicando no Studio.

## Erros comuns
- Todos os canais num AdSense CPF [05-03 20:11–20:24], [05-03 26:30–26:45].
- Conectar a VPN em outro país (simular que está nos EUA morando no Brasil) → risco de banir o AdSense [05-03 05:13–05:22].
- Levar os e-mails pessoais para as máquinas virtuais [05-03 15:42–15:47].
- Criar o e-mail no celular conectado ao Wi-Fi de casa [05-03 16:15–16:21].
- Pular o Refresh Fingerprint no 2º perfil [05-03 13:55–14:07].
- Usar proxy/IP dedicado sem checar risco [05-03 10:29–10:54].
- Achar que o canal "perdeu força" quando foi o AdSense contaminado [05-03 21:06–21:13].
- AdSense de parente com conta bancária sua [05-03 27:42–27:57].
- Canais de nichos de risco diferentes no mesmo e-mail [05-03 18:05–18:17].

## Opinião (não é do curso)
- Abrir AdSense, MEI ou conta bancária "no nome de parente" e manter várias identidades pode violar os termos do Google/AdSense e envolver questões fiscais e legais; o curso apresenta como prática, mas a decisão e o risco são da pessoa — vale ouvir um contador antes. A skill não executa nenhuma dessas ações.
- As relações "canal excluído derruba os irmãos" e "desmonetizado contamina" são **relatos de experiência** (Jota 2 vezes; Lucas "chance alta, não 100%"), não regras publicadas pelo YouTube — a própria aula diz isso [05-03 22:28–23:36].
- Preços (NordVPN, número virtual) são da época das aulas; conferir antes.

## Fontes
- Aula 05-03 "Aula de contingência do Jota (VPN + MULTILOGIN + ADSENSES SEPARADOS)" — transcrição completa (00:00–29:01); quadros 000082/000098 (slide da estrutura), 000545 (Scamalytics), 001005 (perfil MoreLogin + NordVPN), 001090 (lista de perfis), 001314/001516 (slide "Contingência de AdSense").
- Aula 05-05 (live) — trechos: [92:56–93:18], [99:39–99:50], [110:07–110:40], [114:50–115:14], [119:23–119:34], [125:15–125:25], [137:58–141:48] (buscas por AdSense, e-mail, contingência, aquecer, VPN, multilogin).
- Complementos: 05-02 [18:26–18:47], [25:42–26:54]; 05-01 [01:59–03:12]; 06-06 [01:47–06:04]; 03-06 [13:59–15:48]; 01-03 [10:52–11:26].
- Detalhes por camada e linha do tempo dos casos: `references/camadas-e-casos.md`.
