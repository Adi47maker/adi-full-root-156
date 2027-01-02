import ast
import pathlib

znak = chr(81) + chr(80)
staro_ime = znak + "_SIGN"
ukupno_zamjena = 0
fajlova = 0

for uzorak in ("*.py", "*.md", "*.txt"):
    for p in sorted(pathlib.Path(".").glob(uzorak)):
        tekst = p.read_text(encoding="utf-8", errors="ignore")
        if znak not in tekst:
            continue
        novi = tekst.replace(staro_ime, "qp_znak")
        novi = novi.replace(znak, "qp")
        broj = tekst.count(znak)
        p.write_text(novi, encoding="utf-8")
        ukupno_zamjena += broj
        fajlova += 1
        print(p.name, "zamjena:", broj)

print("qp = 1")
print("fajlova ispravljeno:", fajlova)
print("ukupno zamjena:", ukupno_zamjena)

greske = 0
for p in sorted(pathlib.Path(".").glob("*.py")):
    try:
        ast.parse(p.read_text(encoding="utf-8", errors="ignore"))
    except SyntaxError as e:
        greske += 1
        print("GRESKA", p.name, e.lineno, e.msg)
print("sintaksa gresaka:", greske)

ostalo = 0
for uzorak in ("*.py", "*.md", "*.txt"):
    for p in sorted(pathlib.Path(".").glob(uzorak)):
        ostalo += p.read_text(encoding="utf-8", errors="ignore").count(znak)
print("ostalo velikog znaka u py md txt:", ostalo)