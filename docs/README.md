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
| 5 | `Semana5_T6BA6_Planejamento.docx` / `.pdf`, `Semana5_T6BA6_Relato.docx` |

A documentação final, que junta as cinco semanas, está em
[`entrega/`](../entrega/README.md).

Os projetos Quartus (`.qar`) de cada entrega ficam em
[`fpga/quartus/historico/`](../fpga/quartus/historico/), e as simulações
empacotadas em [`fpga/archive/`](../fpga/archive/).

## Referências (`referencias/`)

`AEX5_T6BA6_Spec.pdf`: especificação do projeto na disciplina.

## Imagens (`images/`) e fotos (`fotos/`)

```text
images/
  diagramas/   arquitetura, fluxo de dados, unidade de controle, ligações da caixa
  modelo-3d/   vistas do modelo 3D da caixa (geradas por caixa/modelo-3d/capturar.py)
  semana4/     simulações, .qar e arte dos adesivos usados no relato da Semana 4
  semana5/     painel do jogador, vida perdida, análise do aluno e livro de regras
  final/       imagens novas da documentação final: saídas dos testes, modo
               demonstração, cenário da Feira e as 8 páginas do manual
fotos/
  montagem/    bancada, corte a laser e montagem da caixa
  feira/       caixa final e bancada na Feira de Projetos
```

Alguns diagramas são gerados por script:

```sh
caixa/modelo-3d/.venv/bin/python docs/images/diagramas/ligacoes-caixa.py   # ligacoes-caixa.png
caixa/modelo-3d/.venv/bin/python caixa/modelo-3d/capturar.py               # modelo-3d/caixa-3d-*.png
python3 docs/images/semana4/gerar_imagens_semana4.py --help                # imagens da semana 4
```
