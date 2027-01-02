# ALAT 4 MAPA 156 HTML qp = 1
# Lokalno, bez JOB, bez RU.
import pathlib

qp = 1
print("qp =", qp)
print("ALAT 4 MAPA 156 HTML")

celije = []
for i in range(156):
    blok = i // 4
    unutar = i % 4
    if blok % 2 == 0:
        bit = "0101"[unutar]
    else:
        bit = "1010"[unutar]
    klasa = "jedan" if bit == "1" else "nula"
    if i in (77, 78):
        klasa = klasa + " centar"
    celije.append("<div class='" + klasa + "'>" + str(i) + "<br>" + bit + "</div>")

html = []
html.append("<!doctype html>")
html.append("<html lang='bs'><head><meta charset='utf-8'>")
html.append("<title>MAPA 156 qp = 1</title>")
html.append("<style>")
html.append("body{background:#050505;color:#ffd700;font-family:monospace;text-align:center}")
html.append(".mreza{display:grid;grid-template-columns:repeat(13,1fr);gap:4px;max-width:1100px;margin:20px auto}")
html.append(".nula{background:#111;color:#888;border:1px solid #333;padding:8px 0}")
html.append(".jedan{background:#1a1400;color:#ffd700;border:1px solid #ffd700;padding:8px 0}")
html.append(".centar{outline:3px solid #ffffff}")
html.append("</style></head><body>")
html.append("<h1>MAPA 156</h1>")
html.append("<p>FULL ROOT QVANTUM 0101/1010, vaga 78 i 78, seed 418, qp = 1</p>")
html.append("<p>Centar je izmedju 77 i 78, bijeli okvir.</p>")
html.append("<div class='mreza'>")
html.extend(celije)
html.append("</div>")
html.append("<p>qp = 1</p>")
html.append("</body></html>")

pathlib.Path("mapa_156.html").write_text("\n".join(html), encoding="utf-8")
print("celija:", len(celije))
print("mapa_156.html napravljena")