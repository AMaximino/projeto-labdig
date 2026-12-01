# Cenário em loop

Cenário animado para ficar numa tela ao lado do jogo durante a Feira e no
fundo da capa do pitch: uma cidadezinha colorida (céu azul, verde, laranja,
rosa e amarelo) em que tudo tem carinha. Um trenzinho atravessa
a cidade levando os itens da loja do jogo (carro, casa, livros, peça de montar,
videogame e computador); moedinhas pulam da pilha para dentro do cofrinho, que
balança e mostra "+ R$"; a árvore do investimento amadurece moedas que caem no
cestinho; a placa "Seu progresso" enche as barras de dinheiro, estudo e
investimento, com as 3 vidas ao lado; balões de moeda e de coração sobem atrás
da cidade. No topo, frases curtas trocam a cada 4 s: "Trabalhe e ganhe
dinheiro", "Estude e ganhe mais", "Guarde e veja render", "Escolha o que
comprar", "Errar faz parte" e "Vamos jogar?".

Pensado para conforto sensorial: cores suaves, movimentos contínuos e nada que
pisque ou mude a luz de repente. O ciclo inteiro dura 24 s e emenda sem corte.

## Como abrir

- **No navegador (localhost):** com o backend rodando (`npm --prefix back start`),
  abra **http://localhost:3000/cenario/** e aperte **F11** para tela cheia. A
  animação roda direto no navegador, em qualquer resolução.
- **Como vídeo:** `front/cenario/cenario_loop.mp4` (1920 × 1080, 30 fps, 24 s).
  Abra num player com repetição ligada. Também fica em
  http://localhost:3000/cenario/cenario_loop.mp4.

## Arquivos

| Arquivo | O que é |
|---|---|
| `front/cenario/index.html` | o cenário (SVG + CSS, sem scripts) |
| `front/cenario/cenario_loop.mp4` | o vídeo em loop gerado a partir da página |
| `apresentacao/cenario/gerar_video.py` | gera o vídeo: captura os 720 quadros no instante exato e monta o MP4 |

Para gerar o vídeo de novo depois de mudar a página:

```sh
pip install playwright && python3 -m playwright install chromium
python3 apresentacao/cenario/gerar_video.py            # ou --previa para só 6 quadros de amostra
```

Todas as animações têm período que divide 24 s; ao acrescentar uma, mantenha
isso para o loop continuar emendando.
