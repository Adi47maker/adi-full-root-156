import ast
import pathlib

ok = 0
greske = []
veliko_qp = []

for p in sorted(pathlib.Path(".").glob("*.py")):
    try:
        tekst = p.read_text(encoding="utf-8", errors="strict")
    except Exception as e:
        greske.append((p.name, "citanje: " + str(e)))
        continue
    try:
        ast.parse(tekst)
        ok += 1
    except SyntaxError as e:
        greske.append((p.name, "linija " + str(e.lineno) + ": " + str(e.msg)))
    if "qp" in tekst:
        veliko_qp.append(p.name)

print("qp = 1")
print("skripti ukupno:", ok + len(greske))
print("sintaksa OK:", ok)
print("gresaka:", len(greske))
for ime, opis in greske:
    print("GRESKA", ime, opis)
print("fajlova sa velikim qp:", len(veliko_qp))
for ime in veliko_qp:
    print("qp", ime)