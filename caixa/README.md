# Caixa física

Tudo o que é preciso para fazer a caixa do jogo: furos, adesivos e modelo 3D.

![Caixa pronta na bancada](../docs/fotos/feira/caixa-final-frente.jpeg)

| Pasta | O que tem | Quando usar |
|---|---|---|
| [`corte-laser/`](corte-laser/README.md) | furos da tampa e do fundo para uma caixa de MDF de 5 mm já pronta (41,5 × 31,5 × 20,5 cm), na Epilog Fusion Pro 48 | **É a versão usada na caixa final.** Tem um [passo a passo para o laboratório](corte-laser/PASSO_A_PASSO.md). |
| [`adesivos/`](adesivos/) | arte da tampa em tamanho real (A4, escala 100%), alinhada aos furos do `corte-laser/` | imprimir, recortar e colar na tampa |
| [`modelo-3d/`](modelo-3d/README.md) | projeto paramétrico de uma caixa de MDF de 3 mm com encaixes de dedo: chapas para corte, STEP para Fusion 360, OpenSCAD e visualizador no navegador | referência e imagens 3D do relatório; não foi a caixa montada |

## Corte a laser

```sh
python3 caixa/corte-laser/gerar.py    # tampa, fundo e peça de teste
python3 caixa/corte-laser/novo.py     # corte "novo": furos Ø25/Ø24 concêntricos ao seletor
```

As medidas ficam no topo de cada script. Os arquivos gerados (`.pdf`, `.svg`,
`.dxf` e as imagens `conferencia_*.png`) ficam na própria pasta.

## Adesivos

```sh
python3 caixa/adesivos/gerar_adesivos.py [caminho do chrome]
```

Lê as posições dos furos de `corte-laser/` e gera `adesivos.html` e
`adesivos.pdf`. Imprima o PDF a 100%, sem "ajustar à página".

## Modelo 3D

```sh
sh caixa/modelo-3d/visualizar.sh      # abre http://localhost:8000/visualizador/
```

Detalhes, medidas e o passo a passo de montagem estão no
[README do modelo 3D](modelo-3d/README.md).
