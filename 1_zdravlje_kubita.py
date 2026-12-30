# ALAT 1 ZDRAVLJE KUBITA qp = 1
# Lokalno, bez JOB, bez RU.
import ast
import importlib
import pathlib

qp = 1
print("qp =", qp)
print("ALAT 1 ZDRAVLJE KUBITA")

for paket in ("numpy", "scipy", "qiskit", "qiskit_aer", "qiskit_ibm_runtime", "matplotlib", "networkx"):
    try:
        modul = importlib.import_module(paket)
        print(paket, getattr(modul, "__version__", "bez verzije"))
    except Exception as e:
        print(paket, "FALI", e)

skripte = sorted(pathlib.Path(".").glob("*.py"))
print("skripti:", len(skripte))

greske = 0
for p in skripte:
    try:
        ast.parse(p.read_text(encoding="utf-8", errors="ignore"))
    except SyntaxError:
        greske += 1
        print("SINTAKSA GRESKA", p.name)
print("sintaksa gresaka:", greske)

znak = chr(81) + chr(80)
veliko = 0
for uzorak in ("*.py", "*.md", "*.txt"):
    for p in pathlib.Path(".").glob(uzorak):
        veliko += p.read_text(encoding="utf-8", errors="ignore").count(znak)
print("velikog znaka u py md txt:", veliko)

for uzorak in ("*.json", "*.csv", "*.md", "*.txt", "*.jpg", "*.png"):
    print(uzorak, len(list(pathlib.Path(".").glob(uzorak))))

nula = "0101" * 39
jedan = "1010" * 39
print("vaga lijevo nula:", nula.count("0"), "jedinica:", nula.count("1"))
print("vaga desno nula:", jedan.count("0"), "jedinica:", jedan.count("1"))
print("ukupno kubita:", len(nula))