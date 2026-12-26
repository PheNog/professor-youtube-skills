# Minerar canal de Shorts e montar funil de afiliado

## Minerar
1. `python scripts/minerar_shorts.py palavras.txt estado.json 540`, ~30 palavras em pt, en e es. O `scripts/` junta passos que rodaram separados; confira a primeira saída antes de confiar nela.
   Se a meta for monetizar por anúncio, use também palavras curtas e genéricas em inglês ("robot", "flags", "car") e `min_views` 500000: termo longo em português quase só traz short pequeno.
2. Rode uma segunda rodada com a fórmula dos títulos que estouraram ("ranking weird products", "10 amazon finds"): é assim que aparecem os vizinhos recentes e as cópias.
3. Filtre pelo nº de vídeos do cabeçalho. Canal de shorts posta muito, então até ~60 ainda pode ser novo.
4. Idade: liste `@canal/shorts` com yt-dlp flat, abra só o último item com `ignore_no_formats_error=True` e use a `upload_date`. Nessa lista o `view_count` vem vazio; as views saem do script.
5. Olhe quadros sem baixar o vídeo: `https://i.ytimg.com/vi/<id>/hq1.jpg`, `hq2.jpg` e `hq3.jpg`. Monte uma folha com os 3 maiores de cada finalista e veja com visão.
6. Compare as folhas entre canais: os mesmos clipes em dois canais = remontagem de vídeo dos outros. Serve como fonte de tema e título, nunca de imagem (direito autoral e conteúdo reutilizado).
7. Calcule o ritmo: soma das views ÷ dias de vida (mínimo 7, senão canal de 3 dias explode a conta) × 90. A página traz só os 48 mais recentes, então a soma é piso em canal maior. Compare com a meta em `professor-monetizacao` e mostre a conta à pessoa. Descarte quem só passa por 1 ou 2 virais (mediana baixa).
8. Olhe os últimos shorts, não só o total: canal novo com um pico enorme e os últimos em queda já está saturando.

Separe no resultado **referência de alcance** (tema e título) e **referência de venda** (mostra produto e aponta o link). Raramente é o mesmo canal. Pergunte-se qual é a meta da pessoa (anúncio ou venda no grupo) e diga para qual delas o favorito serve: a comissão não depende da meta de views, o anúncio depende.

## O que o curso diz
- Shorts é "CLT do conteúdo": pede post todo dia [01-03 18:33].
- Misturar shorts e longos só quando o público é o mesmo [05-05 114:24]; senão, canal separado.
- Afiliado e grupo de ofertas não são ensinados: marque como opinião.

## Funil short -> grupo -> afiliado (não é do curso)
- Link em descrição e comentário de Shorts não é clicável. Caminhos: link no perfil do canal, ou vídeo relacionado que leva a um longo com o link na descrição.
- YouTube Shopping marca produto no short, mas exige elegibilidade; confira o mínimo de inscritos na página da loja.
- Shopee tem API oficial de afiliado (gera link e busca ofertas), por isso é a melhor para automatizar primeiro.
- Os programas costumam pagar só venda vinda de mídia cadastrada e pública. Confira os termos atuais e cadastre canal e grupo antes de divulgar. Todo post leva aviso de publicidade.
- Grupo de oferta dos outros é radar do produto, não texto pronto: preço, foto e link vêm da loja, porque o post copiado traz preço vencido e cupom que só vale lá.
- Bot comum só lê grupo onde foi adicionado. Bot não oficial no WhatsApp pode derrubar o número: comece pelo Telegram, com aprovação da pessoa antes de publicar.
- Meça entrada no grupo, clique e compra, não só view: produto engraçado pode dar view e vender pouco.
