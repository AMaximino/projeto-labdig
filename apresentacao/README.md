# Apresentação e feira

Material para apresentar o projeto e para quem vai jogar.

| Pasta | O que tem |
|---|---|
| [`pitch/`](pitch/) | slides do pitch e o [roteiro falado](pitch/ROTEIRO_PITCH.md) (quem fala o quê, tempos e perguntas prováveis) |
| [`demonstracao/`](demonstracao/) | roteiro da demonstração ao vivo (`roteiro_demonstracao.pdf`, gerado do `.tex`) |
| [`manual-jogador/`](manual-jogador/README.md) | livrinho de regras A5 para imprimir e a folha de regras antiga |
| [`cenario/`](cenario/README.md) | script que grava o vídeo do cenário animado da feira |
| [`video/`](video/) | vídeo de demonstração do jogo |
| [`logo/`](logo/) | logotipo para impressão: RGB, CMYK (gráfica) e PNG com fundo transparente |

## Slides do pitch

| Arquivo | O que é |
|---|---|
| `pitch/Pitch_Feira_Animado.pptx` | deck colorido com GIFs animados, comercial e educativo, com as falas nas anotações. Pode ser importado no Google Slides. |
| `pitch/Pitch_Aventura_Financeira_Evolution.pptx` / `.pdf` | versão anterior do pitch |
| `pitch/Pitch feira T6BA6.pptx` | slides da feira feitos pela equipe |

Os emojis animados do deck são do Noto Emoji Animation (Google), licença
CC BY 4.0.

## Cenário animado

A página do cenário fica em `front/cenario/` porque o backend a serve em
`http://localhost:3000/cenario/`. O vídeo em loop (`front/cenario/cenario_loop.mp4`)
é gerado por `apresentacao/cenario/gerar_video.py`.

## Vídeo de demonstração

`video/Aventura_Financeira_Demonstracao.mp4` e os vídeos brutos (`.MOV`) são
grandes demais para o GitHub e ficam fora do Git (veja o `.gitignore`). No
repositório ficam só as legendas, `Aventura_Financeira_Demonstracao.srt`.
