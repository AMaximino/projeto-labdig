# Documentação

Documentos que envolvem mais de uma parte do sistema. A documentação de cada
parte fica no README da sua pasta: [`fpga/`](../fpga/README.md),
[`esp/`](../esp/README.md), [`back/`](../back/README.md),
[`front/`](../front/README.md), [`caixa/`](../caixa/README.md) e
[`apresentacao/`](../apresentacao/README.md).

## Guias (`guias/`)

| Guia | Para quê |
|---|---|
| [`COMO_JOGAR.md`](guias/COMO_JOGAR.md) | subir o circuito completo e jogar, passo a passo |
| [`GUIA_IMPLEMENTACAO_FISICA_E_INTERFACE.md`](guias/GUIA_IMPLEMENTACAO_FISICA_E_INTERFACE.md) | ligações, cadastro de cartões e diagnóstico |
| [`CONTEXTO_TECNICO_RFID.md`](guias/CONTEXTO_TECNICO_RFID.md) | contrato UART, telemetria, MQTT e pinos |

## Pesquisa com especialista

[`FEEDBACK_ESPECIALISTA.md`](FEEDBACK_ESPECIALISTA.md): transcrição e resumo
da avaliação da especialista e o que mudou no jogo por causa dela.

## Relatórios da disciplina (`relatorios/`)

| Semana | Arquivos |
|---|---|
| 1 | `Semana1_T6BA6_Relato.pdf` |
| 3 | `Semana3_T6BA6_Relato.docx` |
| 4 | `Semana4_T6BA6_Planejamento.docx`, `Semana4_T6BA6_Relato.docx` |
| 5 | `Semana5_T6BA6_Planejamento.docx` / `.pdf` |

Os projetos Quartus (`.qar`) de cada entrega ficam em
[`fpga/quartus/historico/`](../fpga/quartus/historico/), e as simulações
empacotadas em [`fpga/archive/`](../fpga/archive/).

## Referências (`referencias/`)

`AEX5_T6BA6_Spec.pdf`: especificação do projeto na disciplina.

## Imagens (`images/`) e fotos (`fotos/`)

- `images/`: diagramas de arquitetura, fluxo de dados, unidade de controle,
  ligações da caixa e imagens 3D. `images/semana4/` e `images/semana5/` têm as
  imagens usadas nos relatórios dessas semanas.
- `fotos/`: fotos da montagem da caixa, do corte a laser e da equipe na
  bancada.

Alguns diagramas são gerados por script:

```sh
caixa/modelo-3d/.venv/bin/python docs/images/ligacoes-caixa.py        # ligacoes-caixa.png
caixa/modelo-3d/.venv/bin/python caixa/modelo-3d/capturar.py          # caixa-3d-*.png
python3 docs/images/semana4/gerar_imagens_semana4.py --help           # imagens da semana 4
```
