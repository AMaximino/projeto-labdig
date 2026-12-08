# Aventura Financeira Evolution

Jogo de educação financeira pensado para jovens autistas. O jogador aperta
botões numa caixa, gira um seletor e encosta um cartão RFID; as regras do jogo
rodam numa FPGA, e um painel web mostra na hora o que aconteceu com o dinheiro.

A compra com RFID é só uma simulação educativa: o cartão escolhe um item e
nada é cobrado.

PCS3635 — Laboratório de Projeto de Sistemas Digitais I · Turma 6 ·
Bancada BA6 · Prof. Reginaldo Arakaki ·
Gabriel Prodossimo, Luís Pinton e Sophia Mariano.

![Caixa final e painel na Feira de Projetos](docs/fotos/feira/feira-caixa-painel-cenario.jpeg)

## Onde está cada coisa

| Quero… | Vá para |
|---|---|
| Ligar tudo e jogar | [`docs/guias/COMO_JOGAR.md`](docs/guias/COMO_JOGAR.md) |
| Mexer nas regras do jogo (Verilog, Quartus, simulação) | [`fpga/`](fpga/README.md) |
| Mexer no firmware da ESP32 (RFID, UART, Wi-Fi/MQTT) | [`esp/`](esp/README.md) |
| Mexer no servidor (MQTT, API, histórico, WebSocket) | [`back/`](back/README.md) |
| Mexer no painel web (tela do jogador e modo professor) | [`front/`](front/README.md) |
| Cortar a caixa, imprimir os adesivos, ver o modelo 3D | [`caixa/`](caixa/README.md) |
| Pitch, roteiro da demonstração, manual do jogador, vídeo | [`apresentacao/`](apresentacao/README.md) |
| Guias técnicos, relatórios semanais, diagramas e fotos | [`docs/`](docs/README.md) |
| Ver a documentação final e o que vai na entrega | [`entrega/`](entrega/README.md) |
| Saber o que a especialista pediu e o que mudou | [`docs/FEEDBACK_ESPECIALISTA.md`](docs/FEEDBACK_ESPECIALISTA.md) |

## Estrutura

```text
fpga/           circuito digital: RTL, testbenches, projeto Quartus, simulação
esp/            firmware da ESP32 (ponte RFID ⇄ FPGA ⇄ MQTT) e ferramentas de teste
back/           servidor Node.js: MQTT, API HTTP, histórico e WebSocket
front/          painel web (servido pelo back) e cenário animado da feira
caixa/          caixa física
  corte-laser/    furos da tampa e do fundo (versão usada na caixa final)
  adesivos/       arte da tampa em tamanho real, alinhada aos furos
  modelo-3d/      modelo 3D paramétrico da caixa (Fusion 360, OpenSCAD, visualizador)
apresentacao/   material da feira
  pitch/          slides e roteiro do pitch
  demonstracao/   roteiro da demonstração ao vivo
  manual-jogador/ livrinho de regras para imprimir
  cenario/        script que gera o vídeo do cenário animado
  video/          vídeo de demonstração (o .mp4 fica fora do Git, só as legendas)
  logo/           logotipo para impressão (RGB, CMYK e fundo transparente)
entrega/        documentação final (.docx e .pdf) e script do pacote de código
docs/           documentação geral
  guias/          como jogar, ligações da caixa, contrato UART/MQTT
  relatorios/     relatos e planejamentos semanais da disciplina
  referencias/    especificação da disciplina
  images/         diagramas, modelo 3D e imagens dos relatórios (por semana e final)
  fotos/          fotos da montagem e da Feira de Projetos
```

## Como funciona

```text
Cartão RFID → RC522 → ESP32 ── UART comando ──► FPGA (compra e saldo)
                                      FPGA ── UART telemetria ──► ESP32
FPGA → ESP32 → Wi-Fi/MQTT → back (HTTP + WebSocket) → front
```

Cada UID cadastrado no firmware corresponde a um item (1–10). A ESP32 envia
`RNN\n` uma vez ao aproximar um cartão e só aceita nova leitura depois que ele
sai do campo. A FPGA valida a compra, atualiza saldo e inventário e transmite
`compra_aprovada` ou `compra_recusada`. Só item repetido ou inválido é
recusado; uma compra maior que o saldo é aprovada e deixa o saldo negativo.

O jogador tem 3 vidas. Com vida sobrando, a FPGA desfaz a jogada que deixou o
saldo negativo e tira 1 vida (evento `vida_perdida`). Na 3ª falha, o jogo
termina por falência (evento `falencia`). O painel só mostra; ele não envia
ações ao jogo.

## Início rápido

1. Inicie um broker MQTT acessível pelo computador e pela ESP32 (tópico
   `aventura_financeira/telemetria`).
2. Copie `esp/aef_bridge/config.example.h` para `esp/aef_bridge/config.h`,
   configure Wi-Fi e broker e cadastre os UIDs dos cartões.
3. Instale as bibliotecas Arduino `PubSubClient` e `MFRC522`, grave
   `esp/aef_bridge/aef_bridge.ino` e programe a FPGA pelo projeto
   `fpga/quartus/projeto_labdig.qpf`.
4. Na raiz do repositório:

   ```sh
   npm --prefix back install
   MQTT_URL=mqtt://localhost:1883 npm --prefix back start
   ```

5. Abra `http://localhost:3000`. Para outro computador da rede, use
   `http://IP-DO-SERVIDOR:3000`. O modo professor abre com **Ctrl+Alt+P** ou
   `http://localhost:3000/?professor`.

Antes de ligar os fios, leia o [guia de ligações](docs/guias/GUIA_IMPLEMENTACAO_FISICA_E_INTERFACE.md)
e o [contrato UART/MQTT](docs/guias/CONTEXTO_TECNICO_RFID.md).

## Testes

```sh
npm --prefix back test                        # backend e análise do aluno
sh esp/testbench/run_tests.sh                 # parser da telemetria na ESP32
vsim -do fpga/testbench/run_all.do            # testbenches da FPGA (ModelSim/QuestaSim)
```
