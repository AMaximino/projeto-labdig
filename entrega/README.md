# Entrega final

Prazo: **14/12/2026 (segunda-feira), até as 12h00**. A documentação final vale
50% da nota da P2.

## O que submeter

| Arquivo | Onde está | Situação |
|---|---|---|
| Documentação final | [`T6BA6-AventuraFinanceira-documentacao-final.docx`](T6BA6-AventuraFinanceira-documentacao-final.docx) e [`.pdf`](T6BA6-AventuraFinanceira-documentacao-final.pdf) | pronta; revisar antes de enviar |
| Código-fonte do projeto | `T6BA6-AventuraFinanceira-codigo-fonte.zip`, gerado por `sh entrega/gerar_pacote.sh` | gerar logo antes de enviar (fica fora do Git) |
| Manual do usuário | [`apresentacao/manual-jogador/livrinho.pdf`](../apresentacao/manual-jogador/livrinho.pdf) | já entregue como `T6BA6-AventuraFinanceira-manual-usuario.pdf` |
| Vídeo de demonstração | `apresentacao/video/Aventura_Financeira_Demonstracao.mp4` (fora do Git, grande demais) | já entregue como `T6BA6-AventuraFinanceira-video-demonstracao.mp4` |
| Link do repositório | <https://github.com/AMaximino/projeto-labdig> (branch `main`) | está na seção 7 da documentação |

## O que vai no pacote de código

A seção 7 (Tabela 49) da documentação lista cada item pedido pela disciplina e
onde ele está:

| Pedido na entrega | No repositório |
|---|---|
| Verilog e QAR do Quartus | `fpga/rtl/`, `fpga/quartus/` e `fpga/quartus/historico/projeto_labdig_semana_5.qar` (versão final) |
| ZIP do ModelSim | `fpga/archive/simulacoes-semana5.zip` (e os testbenches em `fpga/testbench/`) |
| Scripts | `fpga/testbench/*.do`, `esp/testbench/`, `caixa/*/*.py`, `apresentacao/*/*.py` |
| Configuração do MQTT | `esp/aef_bridge/config.example.h` e `back/README.md` |
| MQTT Dash e app Android | não se aplica: o painel web (`front/`) faz esse papel |
| Esquema de montagem | `docs/images/ligacoes-caixa.png` e `docs/guias/` |
| Impressão 3D | não houve; a caixa é de MDF cortado a laser (`caixa/corte-laser/`), e o modelo 3D está em `caixa/modelo-3d/` |
| Front-end | `front/` (e o backend em `back/`) |

## Antes de enviar

- [ ] Abrir a documentação no Word ou no Google Docs e conferir as conclusões
      (seção 6) e a Tabela 48 (teste final com a caixa fechada).
- [ ] Depois da Feira, se quiserem, acrescentar uma frase sobre a apresentação
      na conclusão da Semana 5 e na seção 6, e exportar o PDF de novo.
- [ ] Gerar o pacote: `sh entrega/gerar_pacote.sh main`.
- [ ] Conferir que o repositório está público e que a `main` tem a versão final.
