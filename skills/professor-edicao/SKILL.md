---
name: professor-edicao
description: >-
  Ensina a editar vídeo dark no CapCut do jeito do curso: fundo desfocado, zoom lento, filme antigo, música em loop, template reaproveitável e visualizer animado (aulas 03-04, 03-05 e 04-04). Use ao pedir "como edito esse vídeo", "monta um template no CapCut", "revisa minha edição" ou "quero um visualizer para canal de música".
---

# Professor de edição — o método do curso "Torne-se um Mago do YouTube"

> Os caminhos `scripts/`, `references/` e `../` partem da pasta desta skill. Rode os scripts pelo caminho completo e salve os resultados na pasta de trabalho da pessoa. No Mac e no Linux, use `python3`.

Esta skill reproduz o que o curso ensina sobre EDIÇÃO, e nada além. Fontes: aulas `03-04` (Edição de vídeo + criação de template, 16:15), `04-04` (Vídeos animados de música com IA / VEO3, 12:12) e os trechos de edição de `03-05` (Recapitulando a criação inteira do vídeo, 07:56). Citação `03-04 [04:22]` = aula 03-04, minuto 04:22 da transcrição. `tela 03-04 [04:24]` = valor lido num quadro (print) daquele minuto. O que o curso não diz está marcado como **não mostrado no curso**. Opinião minha fica só na seção "Opinião (não é do curso)".

Leitura de cada tela (quadro por quadro): `references/telas.md`. Prompts e textos copiados literalmente: `references/prompts.md`.

Para ver o vídeo modelo inteiro (tela, cortes, letreiros e fala), use a skill `watch` (`../watch/SKILL.md`).

## Quando usar
- A pessoa pede para montar ou revisar a edição de um vídeo de canal dark "imagem + narração" no estilo do curso (fundo desfocado, imagem central com zoom, efeito de filme antigo, música de fundo) — `03-04`.
- A pessoa pede para reaproveitar um template no próximo vídeo (trocar narração, imagens e fundo) — `03-04 [14:21]–[15:39]`, `03-05 [03:12]–[07:51]`.
- A pessoa pede um "visualizer" animado com IA para canal de música (personagem em vários takes, em loop) — `04-04`.
- NÃO usar para título, roteiro, thumbnail ou narração (outras skills/aulas).

## Entradas
1. **Canal e vídeo modelo** já anotados na engenharia reversa: quais elementos a edição tem (fundo, imagem central, efeitos, tempo por imagem, música). "Eu já anotei tudo que tem" `03-04 [00:56]`. Exemplo da aula: vídeo "Nem EUA, Nem Inglaterra: SÓ O BRASIL Conseguiu Fazer ISSO na Segunda Guerra." do canal "Soldado Preto e Branco" (tela 03-04 [10:08]).
2. **Narração pronta** (áudio) ou o **arquivo SRT** do roteiro para virar fala no CapCut `03-04 [00:16]`, `03-05 [03:12]–[03:41]`.
3. **Imagens geradas** para o vídeo (10 a 15 por vídeo; 4 no exemplo) `03-04 [05:40]–[05:53]`, `03-05 [06:09]–[06:14]`.
4. **Música sem copyright** do nicho `03-04 [06:52]–[07:37]`.
5. Para o visualizer de música: descrição do personagem/cenário, as músicas (feitas no Suno) `04-04 [11:28]–[11:31]`.

## Passo a passo

### A. Template do canal dark (CapCut) — aula 03-04
1. **Duração**: a do nicho. Exemplo: narração de 12 min (2 partes de roteiro); com 4 partes seriam ~25 min, "que é o ideal para esse nicho" `03-04 [00:25]–[00:36]`. Timeline do exemplo: 00:12:19:08 (tela 03-04 [01:41]).
2. **Fundo**: arraste uma das imagens geradas para a faixa principal, esticada no vídeo inteiro. Ideal seria gerar "uma imagem limpa, sem nada, só do ambiente" para o fundo, mas ele usou uma já gerada `03-04 [01:17]–[01:28]`.
3. **Blur no fundo**: Efeitos → busca "blur" → efeito **"Desfocar"**; valor mostrado: **Desfocar = 77** `03-04 [01:29]–[01:40]` (tela 03-04 [01:41]). No modelo era outro efeito, "mas vou tacar blur, que dá na mesma" `03-04 [01:03]`.
4. **Ajuste de cor no fundo**: aba **Ajuste** → "deixar mais escuro" e "aumentar o contraste" `03-04 [01:46]–[01:51]`. Valores numéricos: não legíveis nos quadros.
5. **Ruído / filme antigo**: Efeitos → busca "ruído" → efeito **"Ruído"** ("vou diminuir um pouco… assim bem forte eu achei que ficou legal") e um segundo de "filme antigo" `03-04 [01:59]–[02:22]`. Na timeline ficam as faixas de efeito **"Ruído"** e **"Barulho 2"** (tela 03-04 [03:19]).
6. **Pêndulo** (movimento): Efeitos → **"Pêndulo"**. "Você taca ele, ele vem bem forte… vai dar uma convulsão em quem tá assistindo" → diminua força, velocidade e nitidez `03-04 [02:34]–[03:08]`. Valores na tela: **Força 4 · Torção 13 · Velocidade 11 · Aumentar a nitidez 13** (tela 03-04 [03:19]).
7. **Imagem central** numa faixa ACIMA das faixas de efeito: "O que tiver embaixo dos efeitos vai estar com o efeito. Eu não quero que essa imagem que fica no meio tenha o efeito de pêndulo. Então eu vou colocar lá em cima" `03-04 [03:40]–[03:50]`.
8. **Tempo por imagem**: no modelo eram ~3 min por imagem; no exemplo de 12 min, ~1 min — clipe de **00:01:07:17** ("1 minuto e 7 cada imagem") `03-04 [03:59]–[04:16]` (tela 03-04 [04:24]). "Você deixa o tanto que você quiser" `03-04 [04:08]`.
9. **Zoom lento por keyframe de escala**: painel Vídeo → Básico → **Escala**; ponha a escala pequena (tela: **49%**, posição X 0 / Y 0) e clique no losango para **adicionar keyframe**; vá ao final do clipe, aumente a escala (novo keyframe) e arraste esse keyframe "bem para o final" `03-04 [04:19]–[04:44]` (tela 03-04 [04:24]). Fica "bem fraquinho porque ele é um minuto pra terminar a animação inteira" — "pra mim tá ótimo" `03-04 [04:51]–[05:07]`. Valor final da escala: não legível nos quadros.
10. **Montar o template, não editar uma por uma**: copie o clipe da imagem central, cole ao lado e use **Substituir** com a próxima imagem — "copia, joga, substitui" — até usar todas `03-04 [05:09]–[05:36]`.
11. **Repetir até o fim da narração**: fez 10, repete as 10; fez 15, repete as 15. No exemplo, 4 imagens copiadas até o fim `03-04 [05:46]–[06:29]` (tela 03-04 [06:51]).
12. **Música**: no YouTube, busca "War No Copyright Music"; tem que combinar com o nicho ("tem que ser música de guerra") `03-04 [06:52]–[07:12]`. Confira a descrição ("Para criadores") `03-04 [07:23]–[07:35]`. Baixe por um conversor YouTube→MP3 (busca "MP3 Converter"; na tela: **Clipto.AI – Free YouTube to MP3 Converter**) `03-04 [07:39]–[07:53]` (tela 03-04 [07:45]).
13. **Mixagem da música**: importe no CapCut, deixe **baixa, de fundo**, com **fade-in**; quando acabar, cole de novo ("lupar") pelo vídeo todo; no final corte e ponha **fade-out** `03-04 [07:59]–[09:06]`. Valores na tela: **Volume −27,9 dB, Fade-in 2,3 s** (tela 03-04 [08:58]); depois de comparar com o modelo baixou para **−31,9 dB** ("está muito alto") `03-04 [09:55]` (tela 03-04 [10:22]). Fade-out: duração não legível.
14. **Narração**: "aumentar um pouquinho a narração" `03-04 [09:14]` — tela: narração em **+3,3 dB** (tela 03-04 [09:56]).
15. **Comparar lado a lado com o vídeo modelo** `03-04 [09:29]–[10:29]`: "Eu peguei todos os elementos que tem e eu refiz praticamente igual."
16. **Legenda (opcional)**: Texto → **Legendas automáticas**, idioma de origem **Português (Brasil)**, legendas bilíngues "Nenhum" → **Gerar**; escolha um modelo do CapCut e **diminua o tamanho da fonte** ("Cinco, vamos ver") `03-04 [10:46]–[11:11]`. Na tela: fonte "Sistema" tamanho 7, depois **Career-Mediumblack tamanho 9**, cor branca, "Aplicar a tudo" marcado; legenda **centralizada na parte de baixo da imagem central** (tela 03-04 [10:56]–[11:08]).
17. **Salvar o projeto como template** no CapCut e "sempre abrir ao mesmo tempo" `03-04 [14:21]–[14:28]`.

### B. Próximo vídeo com o template — aulas 03-04 e 03-05
1. Abra o template; **apague a legenda e a narração**, mantenha as imagens `03-04 [14:28]–[14:41]`.
2. Converta o roteiro em SRT (na tela: arquivo local "Conversor SRT - Baixe o HTML e Abra no Navegador") `03-05 [03:12]–[03:18]` (tela 03-05 [03:14]).
3. No CapCut: Texto → **Legendas locais → Importar arquivo** (SRT) → aba **Conversão de texto em fala** → escolha "a voz do seu canal" → **Gerar fala** `03-04 [14:43]–[15:02]`, `03-05 [03:28]–[03:41]` (tela 03-05 [03:34]–[03:40]; na tela aparece destacada a voz "Knightley" nos Favoritos — leitura incerta).
4. Os áudios saem "tudo bagunçado", separados: **apague os textos do SRT** e junte os áudios um do lado do outro. Em 20–30 min faça à mão; vídeo muito grande → Audacity para cortar silêncio (aula 03-02) `03-05 [03:41]–[04:35]`.
5. Gere as imagens novas e **substitua** as do template uma a uma; apague as sobras; copie e cole até o fim da narração `03-04 [15:07]–[15:35]`, `03-05 [06:20]–[06:49]`.
6. **Estique os efeitos** até o final, **substitua a imagem de fundo** também ("o template vai funcionar para a imagem de fundo") e confira a música `03-05 [06:49]–[07:11]`.
7. Legenda: "se quiser colocar legenda igual o outro, só vem aqui gerar a legenda" `03-05 [07:46]`.
8. Resultado: "um vídeo de 13 minutos não demorou nem metade disso" `03-05 [07:29]`.

### C. Visualizer animado com IA para canal de música — aula 04-04
1. **Imagem primeiro, vídeo depois**: "tem muita gente que digita prompt para gerar um vídeo e não é assim que geralmente as pessoas fazem para ter um bom resultado" `04-04 [04:57]–[05:05]`.
2. **Imagem base** no ChatGPT (conta gratuita; "ChatGPT Images 2.0" agora aceita 16:9) — prompt em `Prompts` `04-04 [01:29]–[02:08]`. Ele prefere **Nano Banana (Google Nano Banana 2) no Freepik** — "mais realista", mas "geralmente você tem que pagar" `04-04 [03:36]–[03:44]`, `04-04 [05:29]–[05:39]`.
3. **Ângulos/closes** a partir da imagem base (copiar a imagem e mandar como referência): close no rosto, close na mão no aparelho de DJ; "uns três closes" `04-04 [03:50]–[04:55]`. Gere várias variações e escolha `04-04 [05:05]–[05:59]`. Um close do rosto vira a foto de perfil do canal `04-04 [05:45]–[05:50]`.
4. **Baixe as imagens** e abra o **Flow** (labs.google/fx/pt/tools/flow; plano "ULTRA" visível) para usar o **Veo 3** — modelo selecionado na tela: **"Veo 3.1 - Lite"** `04-04 [07:10]–[07:25]` (tela 04-04 [08:57]). Alternativas: Kling (no Freepik), Grok (se ainda gratuito), "qualquer IA de vídeo" `04-04 [00:59]–[01:23]`.
5. Faça upload das imagens (campo "Inicial" = primeiro quadro), um vídeo por imagem, **prompt curto em português com câmera fixa** `04-04 [08:03]–[08:49]` (tela 04-04 [07:32]–[08:09]).
6. **Confira cada take**; se a IA inventar coisa (ex.: zoom out mostrando um rosto diferente, de óculos), **corte** e use só o trecho bom `04-04 [09:48]–[10:11]`.
7. **CapCut**: importe os vídeos, **tire o som** gerado pela IA, deixe um take tocando "um pouquinho", corte, ponha outro take, e assim por diante `04-04 [10:16]–[10:35]`. Cada vídeo tem **8 s**; 3 takes dão "pelo menos 24 segundos"; a montagem da aula deu **14 s** (tela: 00:00:14:23) `04-04 [10:38]–[10:44]` (tela 04-04 [10:39]).
8. **Loop**: crie um **clipe composto** do loop inteiro e repita "pelo tanto que eu quiser… meu vídeo tem uma hora? Eu repito isso daqui por uma hora" `04-04 [11:33]–[11:45]` (tela 04-04 [11:39]).
9. Coloque as **músicas do Suno** por cima `04-04 [11:28]–[11:33]`.

## Template (estrutura de faixas, de cima para baixo)
Lido em tela 03-04 [06:51] e [10:22]:

| Faixa | Conteúdo | Configuração |
|---|---|---|
| Texto (opcional) | Legenda automática | Career-Mediumblack 9, branca, embaixo da imagem central |
| Vídeo 2 | Imagens centrais (image_fx…png), ~1:07 cada, repetidas | Escala 49% → maior, keyframes início/fim; fora dos efeitos |
| Efeito | Pêndulo | Força 4, Torção 13, Velocidade 11, Nitidez 13 |
| Efeito | Barulho 2 (filme antigo) | padrão |
| Efeito | Ruído | "bem forte" |
| Vídeo principal | Imagem de fundo (vídeo inteiro) | Desfocar 77; Ajuste: mais escuro, mais contraste |
| Áudio | Narração (TTS do CapCut) | +3,3 dB |
| Áudio | Música sem copyright em loop | −27,9 → −31,9 dB, fade-in 2,3 s, fade-out no fim |

Proporção do projeto: 16:9 (imagens e tela do exemplo). Visualizer de música: faixa única com clipe composto (takes de 8 s, som removido) repetido + faixa da música.

## Configurações
- **Editor**: **CapCut para desktop (Windows)**, com selo "Pro" visível na barra (tela 03-04 [01:41]); aula 03-04 lista "CapCut Pro" nas notas. **Versão: não mostrada no curso.**
- **Efeitos usados**: Desfocar 77; Ruído; Barulho 2; Pêndulo (4/13/11/13) — ver Template.
- **Ritmo de corte**: canal dark — 1 imagem a cada ~1 min (vídeo de 12 min) ou ~3 min (modelo de 25 min) `03-04 [03:59]–[04:16]`; sem transições mostradas. Visualizer — corte a cada take de até 8 s `04-04 [10:38]`.
- **Zoom/movimento**: zoom in lento por keyframe de escala no clipe inteiro + pêndulo fraco no fundo.
- **Legendas**: opcionais; automáticas do CapCut; fonte menor; posição embaixo, centralizada.
- **Música**: sem copyright, do clima do nicho, baixa (−28 a −32 dB), loop, fade-in/out.
- **Duração**: a do nicho (~25 min no nicho de guerra) `03-04 [00:29]`; ~1.000 caracteres de roteiro por minuto `03-05 [02:02]`.
- **Exportação (resolução, fps, codec, bitrate)**: **não mostrada no curso** — nenhuma das três aulas abre a janela Exportar.
- **Custos/limites citados**: ChatGPT grátis gera a imagem 16:9 `04-04 [03:44]–[03:46]`; Nano Banana "geralmente você tem que pagar" `04-04 [03:38]`; Grok "não tenho certeza se tá de graça ainda" `04-04 [01:18]`; Flow com plano ULTRA (tela); vídeo todo animado com IA = "demorar o dia inteiro e gastar muito dinheiro com créditos" `03-04 [13:43]–[13:53]`; anúncio feito com o mesmo método vendido por R$ 200 `04-04 [06:11]`. Preço de créditos do Veo/Kling: **não mostrado no curso**.

## Prompts
Copiados literalmente (texto falado + texto lido na tela). Lista completa em `references/prompts.md`.

Imagem base (ChatGPT) — tela 04-04 [04:36]:
> Faça uma imagem de uma mulher com um set de dj na frente dela tocando em uma varanda de um prédio em Nova York, faça a câmera de frente pra ela, na proporção 16:9

Ângulos (ChatGPT, com a imagem colada como referência) — tela 04-04 [07:53]:
> Gere essa imagem em outro ângulo, como por exemplo, com um close próximo do rosto da mulher

> Gera essa imagem em outro ângulo, como por exemplo, com um close próximo da mão da mulher tocando o aparelho de dj

Animação (Flow / Veo 3.1 - Lite) — tela 04-04 [08:57]:
> Faça a mulher dançando enquanto toca o aparelho de dj (quero que a câmera fique fixa).

Os outros dois, ditos na aula (não legíveis na tela) `04-04 [08:29]–[08:49]`:
> faça essa mulher dançando e novamente né deixa a câmera fixa

> faça essa mulher tocando o aparelho de DJ, deixa a câmera fixa

Regra: "Eu sempre faço prompt pequeno… e tá fazendo exatamente o que eu quero… Não vejo sentido em prompts gigantes" `04-04 [07:48]–[08:01]`.

Prompts de imagem para o canal dark (ChatGPT → ImageFX), ditos em `03-05 [04:52]–[05:22]`:
> Gera cinco prompts em inglês de imagem, nesse estilo dessa foto, retratando em 1945, do Brasil inteiro, em preto e branco, que ilustrem o roteiro que você acabou de escrever.

## Erros comuns (citados no curso)
- **Pêndulo no padrão**: "vem bem forte… vai dar uma convulsão" → reduzir força, velocidade, nitidez `03-04 [02:47]–[03:08]`.
- **Imagem central abaixo das faixas de efeito** → ela também balança; deixe-a acima `03-04 [03:40]–[03:50]`.
- **Aplicar zoom imagem por imagem** → monte o template e substitua `03-04 [05:11]–[05:15]`.
- **Medo de repetir imagem no mesmo vídeo** → não tem problema; o problema é repetir as mesmas imagens em vídeos diferentes `03-04 [05:55]–[06:07]`.
- **Música sem conferir a licença** → "senão vai dar merda" `03-04 [07:23]–[07:28]`.
- **Música alta** → "com certeza não é pra deixar assim", deixe baixa; ele mesmo baixou de novo depois de comparar `03-04 [08:07]–[08:13]`, `[09:55]`.
- **Inventar a edição** → "sempre pega o modelo e adapta o modelo… não sai inventando a roda" `03-04 [10:40]–[10:43]`.
- **Gastar horas editando canal dark simples** / animar tudo com IA nesse nicho → pode "pegar muito menos"; o público liga para roteiro, história e tema `03-04 [12:39]–[14:21]`.
- **Assistir todos os vídeos inteiros** → leia o roteiro enquanto copia, procurando absurdos `03-04 [11:37]–[12:29]`.
- **Gerar vídeo direto do texto** → gere a imagem primeiro `04-04 [04:57]–[05:05]`.
- **Prompt gigante de influencer** → prompt curto `04-04 [07:35]–[08:01]`.
- **Take com rosto diferente** → corte o trecho `04-04 [09:56]–[10:11]`.
- **Esquecer o som da IA** no visualizer → tire o som `04-04 [10:22]`.
- **TTS do SRT com áudios espalhados** → apague os textos e junte os áudios `03-05 [03:41]–[03:58]`.

## Checklist de edição
- [ ] Elementos do vídeo modelo anotados e reproduzidos (fundo, imagem central, efeitos, tempo por imagem, música).
- [ ] Duração conforme o nicho.
- [ ] Fundo: Desfocar (~77), mais escuro, mais contraste, esticado até o fim.
- [ ] Ruído + Barulho 2 (filme antigo) + Pêndulo fraco (4/13/11/13) até o fim.
- [ ] Imagens centrais ACIMA dos efeitos, zoom lento por keyframe (início pequeno ~49% → fim maior).
- [ ] 10–15 imagens novas (nunca de outro vídeo), repetidas até o fim da narração; fundo também trocado.
- [ ] Narração única, sem buracos (TTS juntado), um pouco mais alta.
- [ ] Música sem copyright conferida, do clima do nicho, −28 a −32 dB, fade-in, loop, fade-out.
- [ ] Comparado lado a lado com o vídeo modelo.
- [ ] Legenda (opcional) com fonte menor, embaixo.
- [ ] Roteiro lido de relance em busca de absurdos.
- [ ] Projeto salvo como template.
- [ ] Visualizer: imagem antes do vídeo; 3+ ângulos; prompt curto com câmera fixa; trechos ruins cortados; som da IA removido; clipe composto em loop até a duração da música.
- [ ] Exportação: configuração não definida pelo curso — decidir com a pessoa.

## Saída esperada
- Projeto CapCut salvo como **template** do canal (estrutura de faixas acima) e o vídeo montado com a narração nova, as imagens novas e a música em loop.
- Para música: um loop de takes animados (clipe composto) repetido pela duração do vídeo, com as faixas do Suno.
- Ao responder à pessoa: cada passo com a aula e o minuto; o que não estiver no curso, marcado como tal.

## Opinião (não é do curso)
- Exportação: o curso não fala. Sugiro 1920×1080, 30 fps, H.264, taxa recomendada — confirme com a pessoa antes.
- A música escolhida na aula ("War Military Battlefield Background Music For Videos", INPLUSMUSIC) traz na descrição "To legally use … get a license here: envato" (tela 03-04 [07:35]). Antes de usar, leia a licença inteira; "For YouTube Creators" não garante uso livre. Prefira a Biblioteca de Áudio do YouTube.
- Baixar áudio do YouTube por conversor pode violar os termos do YouTube; a Biblioteca de Áudio evita isso.
- O valor final da escala no zoom não aparece. Para o efeito "bem fraquinho" que ele aprovou, um aumento pequeno (por exemplo, 49% → 55–60%) parece coerente com a tela 03-04 [06:51], mas isso não foi medido.
- Plano ULTRA do Flow e créditos custam caro. Para takes simples, testar antes o Grok/Kling gratuitos, como ele mesmo admite `04-04 [01:13]–[01:23]`.

## Fontes
- `03-04` Edição de vídeo + criação de template — transcrição inteira [00:00]–[16:14]; quadros 000044, 000046, 000051, 000066, 000067, 000092, 000163, 000169, 000186, 000210, 000212, 000224, 000227, 000229, 000249.
- `04-04` Como criar vídeos animados de músicas com IA (VEO3) — transcrição inteira [00:00]–[12:09]; quadros 000065, 000120, 000169, 000436, 000442, 000451, 000459, 000597, 000634.
- `03-05` Recapitulando a criação inteira do vídeo — trechos de edição [03:05]–[07:51]; quadros 000336, 000497, 000547, 000614, 001705.
- Notas: `../professor-youtube/references/aulas/{03-04,04-04,03-05}.md`.
