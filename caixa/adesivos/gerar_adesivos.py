"""Arte da tampa (adesivos) em tamanho real, alinhada aos furos do corte a laser.

Lê as posições dos furos de caixa/corte-laser/gerar.py (e o furo Ø 25 do seletor de
caixa/corte-laser/novo.py) e gera:

- adesivos.html  -> adesivos.pdf: página 1 com o mapa da tampa (escala 1:2) e
  as páginas seguintes com os adesivos em TAMANHO REAL (1:1), para imprimir
  em A4 a 100%, recortar e colar.

Coordenadas em mm, como no corte a laser: origem no canto de TRÁS à esquerda
da tampa, X para a direita, Y para a frente (a frente fica embaixo).

Rodar:  python3 caixa/adesivos/gerar_adesivos.py [caminho do chrome]
"""
import html
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CAIXA = AQUI.parent
sys.path.insert(0, str(CAIXA / "corte-laser"))
import gerar as laser  # noqa: E402
import novo as laser_novo  # noqa: E402

TAMPA_C, TAMPA_L = laser.TAMPA_C, laser.TAMPA_L
FUROS = laser.tampa().furos
BOTOES = [f for f in FUROS if f.nome.startswith("botão")]
SELETOR = next(f for f in FUROS if f.nome == "seletor")
DIR_CIMA = next(f for f in FUROS if f.nome == "direita de cima")
DIR_BAIXO = next(f for f in FUROS if f.nome == "direita de baixo")
RFID = next(f for f in FUROS if f.nome == "RFID")
SELETOR_FURO_D = laser_novo.TAMPA_FURO_D  # Ø 25 mm, concêntrico ao seletor

# Ordem dos botões na fileira, da esquerda para a direita (como na bancada).
ACOES = [
    ("TRABALHAR", "#2F6DB5", "💼", "Ganha o salário", "usa"),
    ("ESTUDAR", "#F4F4F0", "📚", "Salário + R$ 4 mil", "usa"),
    ("INVESTIR", "#2A2A2A", "🏦", "Guarda R$ 10 mil", "livre"),
    ("RESGATAR", "#C9433A", "↩️", "Tira R$ 10 mil", "livre"),
    ("COMPRAR", "#F1C232", "🛒", "Compra o item do seletor", "livre"),
    ("VENDER", "#3E9A52", "💰", "Vende o item do seletor", "livre"),
]
# Botões da direita: o de cima é INICIAR, o de baixo é RESET.
PARTIDA = [("INICIAR", "#F4F4F0", "Começa o jogo", DIR_CIMA),
           ("RESET", "#2F6DB5", "Recomeça do zero", DIR_BAIXO)]

COR = {"azul": "#DCEAF7", "verde": "#DCF0E2", "pessego": "#FCE3D3", "lilas": "#ECE5F6",
       "creme": "#F7EFDF", "tinta": "#172f2b", "escuro": "#1d4e43", "amarelo": "#f2b84b"}
GRUPO_COR = ["azul", "azul", "verde", "verde", "pessego", "pessego"]

# ------------------------------------------------------------ adesivos (mm)
passo = laser.BOTAO_PASSO
fila_x0 = BOTOES[0].x + BOTOES[0].c / 2 - passo / 2      # borda esquerda da 1ª célula
fila_x1 = BOTOES[-1].x + BOTOES[-1].c / 2 + passo / 2
botao_topo, botao_base = BOTOES[0].y, BOTOES[0].y + BOTOES[0].l
sx, sy = SELETOR.cx, SELETOR.cy

ADESIVOS = [
    # id, nome, x, y, largura, altura
    ("A", "Ações (acima dos botões)", fila_x0, botao_topo - 4 - 44, fila_x1 - fila_x0, 44),
    ("B", "O que cada botão faz (abaixo dos botões)", fila_x0, botao_base + 4, fila_x1 - fila_x0, 26),
    ("C", "Logotipo", TAMPA_C / 2 - 45, 22, 90, 90),
    ("D", "Escolha o item (seletor)", sx - 55, sy - 25, 110, 50),
    ("E", "Comprar com o cartão (RFID)", RFID.x - 18, RFID.y - 45, RFID.c + 36, 105),
    ("F", "Partida (INICIAR e RESET)", DIR_CIMA.x - 60, DIR_CIMA.y - 16, 52, 66),
]


def caixa(a):
    _, _, x, y, w, h = a
    return x, y, x + w, y + h


def conferir():
    for a in ADESIVOS:
        x0, y0, x1, y1 = caixa(a)
        assert x0 >= 8 and y0 >= 8 and x1 <= TAMPA_C - 8 and y1 <= TAMPA_L - 8, f"{a[0]} perto da borda"
    for i, a in enumerate(ADESIVOS):
        for b in ADESIVOS[i + 1:]:
            ax0, ay0, ax1, ay1 = caixa(a)
            bx0, by0, bx1, by1 = caixa(b)
            assert ax1 <= bx0 or bx1 <= ax0 or ay1 <= by0 or by1 <= ay0, f"{a[0]} e {b[0]} se sobrepõem"
    # Nenhum furo pode ficar sob um adesivo, a não ser os que têm recorte (D e E).
    recortes = {"D": [SELETOR], "E": [RFID]}
    for f in FUROS:
        fx0, fy0, fx1, fy1 = f.caixa
        for a in ADESIVOS:
            x0, y0, x1, y1 = caixa(a)
            if fx1 <= x0 or x1 <= fx0 or fy1 <= y0 or y1 <= fy0:
                continue
            assert f in recortes.get(a[0], []), f"furo {f.nome} sob o adesivo {a[0]} sem recorte"


conferir()

# ------------------------------------------------------------ HTML
e = html.escape
mm = lambda v: f"{v:.2f}mm"


def corpo_adesivo(a):
    """HTML interno de cada adesivo, com coordenadas relativas ao próprio adesivo."""
    ida, _, ax, ay, w, h = a
    if ida == "A":
        cel = passo
        partes = [f'<div class="titulo" style="height:11mm">AÇÕES <small>aperte o botão</small></div>',
                  f'<div class="tag" style="left:0;width:{mm(2 * cel)}">USA 1 JOGADA</div>',
                  f'<div class="tag livre" style="left:{mm(2 * cel)};width:{mm(4 * cel)}">NÃO USA JOGADA</div>']
        for k, (nome, cap, ico, _, _) in enumerate(ACOES):
            partes.append(
                f'<div class="acao" style="left:{mm(k * cel + 1)};width:{mm(cel - 2)};background:{COR[GRUPO_COR[k]]}">'
                f'<span class="ico">{ico}</span><span class="capa" style="background:{cap}"></span>'
                f'<b>{nome}</b><span class="seta">▼</span></div>')
        return "".join(partes)
    if ida == "B":
        cel = passo
        return "".join(
            f'<div class="efeito" style="left:{mm(k * cel + 1)};width:{mm(cel - 2)};background:{COR[GRUPO_COR[k]]}">'
            f'<span class="seta">▲</span>{e(efeito)}</div>'
            for k, (_, _, _, efeito, _) in enumerate(ACOES))
    if ida == "C":
        return '<img class="logo" src="logo.png" alt="Aventura Financeira Evolution">'
    if ida == "D":
        cx, cy, r = sx - ax, sy - ay, SELETOR_FURO_D / 2
        return (f'<div class="lado" style="left:2mm;width:{mm(cx - r - 5)}"><span class="ico">🔄</span>'
                f'<b>GIRE</b>para escolher o item</div>'
                f'<div class="furo redondo" style="left:{mm(cx - r)};top:{mm(cy - r)};width:{mm(2 * r)};height:{mm(2 * r)}"></div>'
                f'<div class="lado" style="left:{mm(cx + r + 3)};width:{mm(w - cx - r - 5)}"><span class="ico">📺</span>'
                f'<b>OLHE</b>o item e o preço na tela</div>')
    if ida == "E":
        fx, fy = RFID.x - ax, RFID.y - ay
        return (f'<div class="titulo" style="height:13mm">COMPRAR</div>'
                f'<div class="passo" style="top:16mm"><span class="n">1</span>Gire o seletor até o item</div>'
                f'<div class="furo" style="left:{mm(fx)};top:{mm(fy)};width:{mm(RFID.c)};height:{mm(RFID.l)}"></div>'
                f'<div class="passo" style="top:{mm(fy + RFID.l + 5)}"><span class="n">2</span>Encoste o cartão aqui e tire</div>'
                f'<div class="cartao" style="top:{mm(fy + RFID.l + 17)}">💳 1 vez = 1 item</div>')
    if ida == "F":
        partes = ['<div class="titulo" style="height:10mm">PARTIDA</div>']
        for nome, cap, desc, f in PARTIDA:
            cy = f.y + f.l / 2 - ay
            partes.append(f'<div class="partida" style="top:{mm(cy - 7)}"><span class="capa" style="background:{cap}"></span>'
                          f'<div><b>{nome}</b><span>{e(desc)}</span></div><span class="seta-dir">▶</span></div>')
        return "".join(partes)
    return ""


def adesivo_html(a, x, y, escala=1.0, mostrar_furos=True):
    ida, nome, _, _, w, h = a
    estilo = f"left:{mm(x)};top:{mm(y)};width:{mm(w)};height:{mm(h)}"
    fundo = {"A": "#fffdf6", "B": "#fffdf6", "C": "#ffffff", "D": COR["amarelo"] + "55",
             "E": COR["lilas"], "F": COR["creme"]}[ida]
    return (f'<div class="adesivo ad-{ida}" style="{estilo};background:{fundo}">'
            f'{corpo_adesivo(a)}<span class="id">{ida}</span></div>')


CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; }
body { font-family: "DM Sans", sans-serif; color: #172f2b; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1, h2, b, .titulo { font-family: Manrope, sans-serif; }
.folha { position: relative; width: 210mm; height: 297mm; overflow: hidden; break-after: page; }
.folha.deitada { width: 297mm; height: 210mm; }
.folha:last-child { break-after: auto; }
@media screen { body { background: #bbb; } .folha { margin: 8mm auto; background: #fff; } }
.cab { position: absolute; left: 12mm; top: 9mm; right: 12mm; }
.cab h1 { margin: 0; font-size: 15pt; color: #1d4e43; }
.cab p { margin: 1mm 0 0; font-size: 8.5pt; color: #4f625d; line-height: 1.35; }
.regua { position: absolute; height: 6mm; border: .25mm solid #172f2b; border-top: 0; }
.regua span { position: absolute; bottom: -4mm; font-size: 6.5pt; }
.adesivo { position: absolute; border-radius: 3mm; overflow: hidden; outline: .25mm dashed #666; outline-offset: 0; }
.adesivo .id { position: absolute; right: 1.2mm; bottom: .8mm; font: 700 5pt Manrope, sans-serif; color: rgb(0 0 0 / 35%); }
.titulo { position: absolute; left: 0; right: 0; top: 0; display: flex; align-items: center; justify-content: center; gap: 2.5mm;
  background: #1d4e43; color: #fff; font-size: 15pt; font-weight: 800; letter-spacing: .06em; }
.titulo small { font: 600 7pt "DM Sans", sans-serif; letter-spacing: .02em; color: #d8ece3; }
.tag { position: absolute; top: 12mm; height: 5mm; display: flex; align-items: center; justify-content: center;
  font: 800 6pt "DM Sans", sans-serif; letter-spacing: .08em; color: #fff; background: #2e7161; border-radius: 1.2mm; margin: 0 .8mm; }
.tag.livre { background: #8a9a94; }
.acao { position: absolute; top: 18mm; bottom: 1.5mm; border-radius: 2mm; display: flex; flex-direction: column; align-items: center; justify-content: flex-start; padding-top: 1.2mm; gap: .6mm; }
.acao .ico { font-size: 9pt; line-height: 1; }
.acao .capa { width: 5mm; height: 5mm; border-radius: 1.2mm; border: .3mm solid rgb(0 0 0 / 30%); }
.acao b { font-size: 6.3pt; letter-spacing: .01em; }
.acao .seta { font-size: 5pt; color: #1d4e43; margin-top: auto; padding-bottom: .4mm; }
.efeito { position: absolute; top: 1.5mm; bottom: 1.5mm; border-radius: 2mm; display: flex; flex-direction: column; align-items: center; justify-content: flex-start;
  text-align: center; font-size: 6.6pt; font-weight: 700; line-height: 1.2; padding: 0 1mm; gap: 1mm; }
.efeito .seta { font-size: 5pt; color: #1d4e43; padding-top: .6mm; }
.logo { position: absolute; inset: 2mm; width: calc(100% - 4mm); height: calc(100% - 4mm); object-fit: contain; }
.furo { position: absolute; border: .35mm dashed #c0392b; background: repeating-linear-gradient(45deg, #fff 0 1.2mm, #f6d5cf 1.2mm 2.4mm); border-radius: 1mm; }
.furo.redondo { border-radius: 50%; }
.furo::after { content: "recortar"; position: absolute; inset: 0; display: grid; place-items: center; font: 700 4.5pt "DM Sans", sans-serif; color: #c0392b; }
.lado { position: absolute; top: 0; bottom: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;
  font-size: 7pt; line-height: 1.25; gap: .6mm; }
.lado .ico { font-size: 13pt; }
.lado b { font-size: 10pt; color: #1d4e43; }
.passo { position: absolute; left: 2mm; right: 2mm; display: flex; align-items: center; gap: 1.8mm; font-size: 8pt; font-weight: 700; line-height: 1.2; }
.passo .n { flex: none; width: 5.5mm; height: 5.5mm; border-radius: 50%; background: #1d4e43; color: #fff; display: grid; place-items: center; font: 800 7pt Manrope, sans-serif; }
.cartao { position: absolute; left: 4mm; right: 4mm; text-align: center; font-size: 7.5pt; font-weight: 700; background: #fff; border-radius: 2mm; padding: 1.5mm; }
.partida { position: absolute; left: 2mm; right: 1mm; height: 14mm; display: flex; align-items: center; gap: 2mm; }
.partida .capa { flex: none; width: 6mm; height: 6mm; border-radius: 1.4mm; border: .3mm solid rgb(0 0 0 / 30%); }
.partida b { display: block; font-size: 9pt; }
.partida span { font-size: 6.5pt; color: #4f625d; }
.partida .seta-dir { margin-left: auto; font-size: 7pt; color: #1d4e43; }
.mapa { position: absolute; border: .5mm solid #1d4e43; background: #e8d9bd; border-radius: 1mm; }
.mapa .buraco { position: absolute; background: #3b3024; }
.mapa .buraco.r { border-radius: 50%; }
.mapa .frente { position: absolute; left: 0; right: 0; bottom: -5mm; text-align: center; font: 800 7pt Manrope, sans-serif; color: #1d4e43; }
.mapa .tras { position: absolute; left: 0; right: 0; top: -4.5mm; text-align: center; font: 800 7pt Manrope, sans-serif; color: #1d4e43; }
.escala .adesivo { outline-width: .2mm; }
table { border-collapse: collapse; font-size: 7.5pt; }
td, th { border: .2mm solid #c9d3cf; padding: .8mm 1.6mm; text-align: left; }
th { background: #eef3ef; }
.nota { position: absolute; font-size: 7.5pt; color: #4f625d; line-height: 1.35; }
"""


def pagina_mapa():
    esc = 0.5
    ox, oy = 14, 30  # canto da tampa na folha (mm)
    partes = ['<section class="folha deitada">',
              '<div class="cab"><h1>Mapa da tampa – onde colar cada adesivo (escala 1:2)</h1>'
              '<p>Tampa de 41,5 × 31,5 cm vista de cima, com a frente da caixa embaixo. Os furos são os do corte a laser. '
              'As páginas seguintes têm os adesivos em tamanho real: imprima em A4, escala 100%, em papel adesivo fosco.</p></div>',
              f'<div class="mapa" style="left:{mm(ox)};top:{mm(oy)};width:{mm(TAMPA_C * esc)};height:{mm(TAMPA_L * esc)}">'
              '<span class="tras">TRÁS</span><span class="frente">FRENTE (lado do jogador)</span>']
    for f in FUROS:
        x0, y0, x1, y1 = f.caixa
        if f is SELETOR:
            r = SELETOR_FURO_D / 2
            x0, y0, x1, y1 = f.cx - r, f.cy - r, f.cx + r, f.cy + r
        cls = "buraco r" if f is SELETOR else "buraco"
        partes.append(f'<div class="{cls}" style="left:{mm(x0 * esc)};top:{mm(y0 * esc)};width:{mm((x1 - x0) * esc)};height:{mm((y1 - y0) * esc)}"></div>')
    partes.append("</div>")
    # adesivos em escala, por cima (transform para manter o desenho interno igual)
    for a in ADESIVOS:
        _, _, x, y, w, h = a
        partes.append(f'<div class="escala" style="position:absolute;left:{mm(ox + x * esc)};top:{mm(oy + y * esc)};'
                      f'width:{mm(w)};height:{mm(h)};transform:scale({esc});transform-origin:0 0">'
                      f'{adesivo_html(a, 0, 0)}</div>')
    # tabela de posições
    linhas = "".join(
        f"<tr><td><b>{a[0]}</b></td><td>{e(a[1])}</td><td>{a[4]:g} × {a[5]:g}</td>"
        f"<td>{a[2]:g}</td><td>{TAMPA_L - (a[3] + a[5]):g}</td></tr>".replace(".", ",")
        for a in ADESIVOS)
    partes.append(f'<div class="nota" style="left:{mm(ox + TAMPA_C * esc + 8)};top:{mm(oy)};width:{mm(297 - ox - TAMPA_C * esc - 8 - 10)}">'
                  '<table><tr><th></th><th>Adesivo</th><th>Tamanho (mm)</th><th>Da esquerda (mm)</th><th>Da frente até a borda de baixo (mm)</th></tr>'
                  f'{linhas}</table><p style="margin-top:3mm">Os recortes vermelhos dos adesivos D e E ficam exatamente '
                  'sobre o furo do seletor e a abertura do RFID: use-os para alinhar. A e B ficam a 4 mm dos botões, '
                  'com cada nome centralizado no seu botão.</p>'
                  '<p>Ordem dos botões, da esquerda para a direita: TRABALHAR, ESTUDAR, INVESTIR, RESGATAR, COMPRAR, VENDER. '
                  'À direita: INICIAR em cima e RESET embaixo.</p></div>')
    partes.append("</section>")
    return "".join(partes)


def pagina_adesivos(titulo, itens):
    """itens: lista de (id do adesivo, x, y) em mm na folha A4."""
    partes = ['<section class="folha">',
              f'<div class="cab"><h1>{e(titulo)}</h1><p>Tamanho real (1:1). Imprima em A4 com escala 100% e confira a régua de 100 mm. '
              'Recorte na linha tracejada cinza; recorte com estilete as áreas vermelhas (furos).</p></div>',
              '<div class="regua" style="left:12mm;top:276mm;width:100mm"><span style="left:-1mm">0</span>'
              '<span style="left:48mm">50</span><span style="right:-3mm">100 mm</span></div>']
    por_id = {a[0]: a for a in ADESIVOS}
    for ida, x, y in itens:
        a = por_id[ida]
        partes.append(f'<div class="nota" style="left:{mm(x)};top:{mm(y - 4.5)}"><b>{ida}</b> · {e(a[1])} · {a[4]:g} × {a[5]:g} mm</div>'.replace(".", ",", 0))
        partes.append(adesivo_html(a, x, y))
    partes.append("</section>")
    return "".join(partes)


paginas = [
    pagina_mapa(),
    pagina_adesivos("Adesivos A, B e C", [("A", 15, 32), ("B", 15, 88), ("C", 15, 125)]),
    pagina_adesivos("Adesivos D, E e F", [("D", 15, 32), ("E", 15, 98), ("F", 110, 98)]),
]
doc = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Adesivos da tampa</title>'
       f"<style>{CSS}</style></head><body>{''.join(paginas)}</body></html>")
(AQUI / "adesivos.html").write_text(doc, encoding="utf-8")

chrome = sys.argv[1] if len(sys.argv) > 1 else "chrome"
subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={AQUI / 'adesivos.pdf'}", (AQUI / "adesivos.html").as_uri()],
               check=True, stderr=subprocess.DEVNULL)
for a in ADESIVOS:
    print(f"{a[0]} {a[1]:42s} {a[4]:6.1f} × {a[5]:5.1f} mm  em x={a[2]:.1f}, y={a[3]:.1f}")
