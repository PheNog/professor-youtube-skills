# Skills de YouTube para o Claude

15 skills para criar e tocar um canal de YouTube com o Claude: 14 com o método do curso "Torne-se um Mago do YouTube" e a `watch`, que faz o Claude assistir a um vídeo.

Funcionam no Claude Code: a aba **Code** do aplicativo do Claude, ou o `claude` no terminal.

## Instalar no Windows

1. Nesta página, clique em **Code → Download ZIP** e extraia a pasta (botão direito → Extrair tudo).
2. Abra a pasta e dê dois cliques em **INSTALAR.bat**.
3. Ele confere se há Python, yt-dlp, Deno e ffmpeg. Se faltar algum, pergunta se pode instalar: responda `S`.
4. Abra uma **conversa nova** no Claude.

Se o Windows mostrar "O Windows protegeu o computador", clique em **Mais informações → Executar assim mesmo**.

No Mac ou no Linux: `bash instalar.sh`.

Para atualizar, baixe o ZIP de novo e rode o INSTALAR outra vez.

## Como usar

É só pedir com as suas palavras. O Claude escolhe a skill. Também dá para chamar pelo nome, com barra: `/professor-youtube`.

| Peça assim | Skill |
|---|---|
| "Quero começar no YouTube, por onde eu começo?" | `professor-youtube` |
| "Acha um nicho para mim" · "Vale modelar esse canal?" | `professor-minerar-nicho` |
| "Modela o título desse vídeo: (link)" | `professor-titulo` |
| "Faz a capa desse vídeo" · "Minha capa está boa?" | `professor-capa` |
| "Faz um roteiro de 20 minutos no estilo desse canal" | `professor-roteiro` |
| "Como edito esse vídeo no CapCut?" | `professor-edicao` |
| "Vou abrir um canal, me passa a configuração" | `professor-canal-setup` |
| "Revisa esse vídeo antes de eu postar" | `professor-revisor` |
| "Esse CTR está bom? Por que não entrega?" | `professor-metricas` |
| "Quanto falta para monetizar?" | `professor-monetizacao` |
| "Quero um canal de música com IA" | `professor-musica` |
| "Quero vender um ebook pelo canal" | `professor-infoproduto` |
| "Como separo vários canais?" | `professor-contingencia` |
| "Como automatizo meu canal?" | `professor-automacao` |
| "Assiste esse vídeo e me conta: (link)" | `watch` |

Ordem para quem ainda não tem canal: nicho → título → capa → roteiro → edição → criar o canal → revisar.

## O que elas não fazem sozinhas

- **Não criam conta, não publicam e não pagam nada.** Entregam o texto e o passo a passo; quem clica é você.
- **Imagem da capa:** o Claude gera se houver um gerador de imagem conectado. Sem isso, entrega o prompt pronto para colar no ChatGPT ou no Gemini.
- **Edição e narração** são feitas no CapCut, seguindo o passo a passo.
- **`watch`:** na primeira vez, pergunta como você quer assistir. A opção `local` não precisa de chave nem de conta.
- **O YouTube às vezes bloqueia** leituras em sequência e pede para confirmar que não é robô. Espere algumas horas ou passe o arquivo do vídeo.

As citações como `[03-02 16:43]` são a aula e o minuto do curso. Os vídeos e as transcrições das aulas não fazem parte deste repositório.

A `watch` é de Bradley Bonanno, com licença MIT (`skills/watch/LICENSE`).
