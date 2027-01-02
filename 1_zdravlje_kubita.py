# ALAT 1 ZDRAVLJE KUBITA qp = 1
# Lokalno, bez JOB, bez RU.
import ast
import importlib
import pathlib
import subprocess

qp = 1
print("qp =", qp)
print("ALAT 1 ZDRAVLJE KUBITA")

for paket in ("numpy", "scipy", "qiskit", "qiskit_aer", "qiskit_ibm_runtime", "matplotlib", "networkx"):
    try:
        modul = importlib.import_module(paket)
        print(paket, getattr(modul, "__version__", "bez verzije"))
    except Exception as e:
        print(paket, "FALI", e)

u_gitu = subprocess.check_output(
    ["git", "ls-files"], text=True, encoding="utf-8"
).splitlines()

skripte = [f for f in u_gitu if f.endswith(".py")]
print("skripti u gitu:", len(skripte))

greske = 0
for f in skripte:
    try:
        ast.parse(pathlib.Path(f).read_text(encoding="utf-8"))
    except SyntaxError:
        greske += 1
        print("SINTAKSA GRESKA", f)
print("sintaksa gresaka:", greske)

znak = chr(81) + chr(80)
veliko = 0
for f in u_gitu:
    if f.rsplit(".", 1)[-1] in ("py", "md", "txt"):
        veliko += pathlib.Path(f).read_text(
            encoding="utf-8", errors="ignore"
        ).count(znak)
print("velikog znaka u gitu py md txt:", veliko)

for nastavak in ("json", "csv", "md", "txt", "jpg", "png"):
    broj = len([f for f in u_gitu if f.endswith("." + nastavak)])
    print("*." + nastavak, broj)

uzorak_0101 = "0101" * 39
uzorak_1010 = "1010" * 39
print("uzorak 0101 nula:", uzorak_0101.count("0"), "jedinica:", uzorak_0101.count("1"))
print("uzorak 1010 nula:", uzorak_1010.count("0"), "jedinica:", uzorak_1010.count("1"))
print("vaga 78|0|78")
print("ukupno kubita:", len(uzorak_0101))