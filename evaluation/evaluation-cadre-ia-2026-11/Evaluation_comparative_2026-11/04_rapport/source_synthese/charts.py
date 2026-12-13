"""Génère les graphiques SVG de la synthèse et les insère dans synthese.html (marqueurs <!--SVG:n-->)."""
import re, pathlib

ICI = pathlib.Path(__file__).parent
INK, MUTED, FAINT, LINE = "#0f172a", "#475569", "#94a3b8", "#cbd5e1"
ARMS = [("Sans cadre", "#94a3b8"), ("Placebo", "#64748b"), ("Fact-checking seul", "#4b779e"), ("Cadre complet", "#1f3b5c")]
W, LAB, VAL = 330, 96, 40          # largeur totale, colonne libellés, colonne valeurs
X0, X1 = LAB, W - VAL - 6          # zone de tracé
ROW, BAR, TOP = 19, 12, 2
FONT = 'font-family="PJS, Helvetica, sans-serif"'


def axis(y, ticks, lo, hi, fmt):
    s = [f'<line x1="{X0}" y1="{y}" x2="{X1}" y2="{y}" stroke="{LINE}" stroke-width="0.8"/>']
    for t in ticks:
        x = X0 + (t - lo) / (hi - lo) * (X1 - X0)
        anchor = "start" if t == lo else ("end" if t == hi else "middle")
        s.append(f'<text x="{x:.1f}" y="{y + 10}" font-size="8" fill="{FAINT}" text-anchor="{anchor}" {FONT}>{fmt(t)}</text>')
    return s


def bars(values, hi, ticks, fmt_val, fmt_tick, missing=None):
    h = TOP + ROW * 4 + 16
    s = [f'<svg viewBox="0 0 {W} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">']
    for i, ((name, col), v) in enumerate(zip(ARMS, values)):
        y = TOP + i * ROW
        s.append(f'<text x="0" y="{y + BAR - 2}" font-size="9.6" font-weight="600" fill="{INK}" {FONT}>{name}</text>')
        if v is None:
            s.append(f'<text x="{W}" y="{y + BAR - 2}" font-size="8.6" font-style="italic" fill="{FAINT}" text-anchor="end" {FONT}>{missing}</text>')
            continue
        w = max(0.0, v / hi * (X1 - X0))
        if w > 0:
            s.append(f'<rect x="{X0}" y="{y}" width="{w:.1f}" height="{BAR}" rx="2" fill="{col}"/>')
            s.append(f'<rect x="{X0}" y="{y}" width="{min(w, 2):.1f}" height="{BAR}" fill="{col}"/>')  # base droite
        s.append(f'<text x="{W}" y="{y + BAR - 2}" font-size="9.6" font-weight="700" fill="{INK}" text-anchor="end" {FONT}>{fmt_val(v)}</text>')
    s += axis(TOP + ROW * 4 + 1, ticks, 0, hi, fmt_tick)
    return "\n".join(s + ["</svg>"])


def dots(a, b, lo, hi, ticks):
    h = TOP + ROW * 4 + 16
    sx = lambda v: X0 + (v - lo) / (hi - lo) * (X1 - X0)
    s = [f'<svg viewBox="0 0 {W} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">']
    for i, ((name, col), va, vb) in enumerate(zip(ARMS, a, b)):
        y = TOP + i * ROW; cy = y + BAR / 2
        s.append(f'<text x="0" y="{y + BAR - 2}" font-size="9.6" font-weight="600" fill="{INK}" {FONT}>{name}</text>')
        s.append(f'<line x1="{X0}" y1="{cy}" x2="{X1}" y2="{cy}" stroke="#e2e8f0" stroke-width="0.8" stroke-dasharray="1.5 2"/>')
        s.append(f'<line x1="{sx(vb):.1f}" y1="{cy}" x2="{sx(va):.1f}" y2="{cy}" stroke="{col}" stroke-width="1.4"/>')
        s.append(f'<circle cx="{sx(vb):.1f}" cy="{cy}" r="4.3" fill="#ffffff" stroke="{col}" stroke-width="1.8"/>')
        s.append(f'<circle cx="{sx(va):.1f}" cy="{cy}" r="4.6" fill="{col}" stroke="#ffffff" stroke-width="1.2"/>')
        s.append(f'<text x="{W}" y="{y + BAR - 2}" font-size="9.6" font-weight="700" fill="{INK}" text-anchor="end" {FONT}>{va} · {vb}</text>')
    s += axis(TOP + ROW * 4 + 1, ticks, lo, hi, lambda t: f"{t} %")
    return "\n".join(s + ["</svg>"])


pct = lambda v: f"{v:g} %".replace(".", ",")
svgs = {
    1: bars([0, 1, 9, 19], 24, [0, 10, 20], pct, lambda t: f"{t} %"),
    # Errata du 26/11/2026 : définition stricte (sorties d'outil seules). Valeurs du 25/11 : 3,3 / 0,7 / 1,0 %.
    2: bars([None, 4.4, 1.5, 2.3], 5, [0, 2, 4], lambda v: f"{v:.1f} %".replace(".", ","), lambda t: f"{t} %", missing="22 liens seulement"),
    3: dots([87, 89, 94, 93], [76, 80, 85, 90], 70, 100, [70, 80, 90, 100]),
    # Errata du 26/11/2026 : jetons + recherches web (0,03 $ par recherche). Valeurs du 25/11, jetons seuls : 6 / 10 / 29 / 38.
    4: bars([144, 199, 309, 405], 450, [0, 200, 400], lambda v: f"{v:g}", lambda t: f"{t}"),
}
html = (ICI / "synthese.html").read_text(encoding="utf-8")
for n, svg in svgs.items():
    html = re.sub(rf"<!--SVG:{n}-->.*?<!--/SVG:{n}-->", f"<!--SVG:{n}-->\n{svg}\n<!--/SVG:{n}-->", html, flags=re.S)
(ICI / "synthese.html").write_text(html, encoding="utf-8")
print("ok")
