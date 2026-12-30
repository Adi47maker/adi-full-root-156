import io
import pathlib
import re
import tokenize

u_tekstu = 0
u_komentaru = 0
u_kodu = 0
fajlova_tekst = 0

for p in sorted(pathlib.Path(".").glob("*.py")):
    if p.name.startswith("audit_") or p.name.startswith("popravi_"):
        continue
    tekst = p.read_text(encoding="utf-8", errors="ignore")
    ima_tekst = False
    try:
        tokeni = tokenize.generate_tokens(io.StringIO(tekst).readline)
        for tok in tokeni:
            broj = len(re.findall(r"\bQP\b", tok.string))
            if broj == 0:
                continue
            if tok.type == tokenize.STRING:
                u_tekstu += broj
                ima_tekst = True
            elif tok.type == tokenize.COMMENT:
                u_komentaru += broj
            else:
                u_kodu += broj
    except Exception:
        pass
    if ima_tekst:
        fajlova_tekst += 1

print("qp = 1")
print("QP u tekstu navodnika:", u_tekstu)
print("fajlova sa QP u tekstu:", fajlova_tekst)
print("QP u komentarima:", u_komentaru)
print("QP u kodu:", u_kodu)