import ast
import collections
import pathlib

uvozi = collections.Counter()
rt = 0
aer = 0
lok = 0

for p in sorted(pathlib.Path(".").glob("*.py")):
    if p.name.startswith("audit_") or p.name.startswith("popravi_"):
        continue
    tekst = p.read_text(encoding="utf-8", errors="ignore")
    try:
        stablo = ast.parse(tekst)
    except SyntaxError:
        continue
    for cvor in ast.walk(stablo):
        if isinstance(cvor, ast.Import):
            for a in cvor.names:
                uvozi[a.name.split(".")[0]] += 1
        elif isinstance(cvor, ast.ImportFrom):
            if cvor.module:
                uvozi[cvor.module.split(".")[0]] += 1
    if "QiskitRuntimeService" in tekst:
        rt += 1
    elif "AerSimulator" in tekst or "qiskit_aer" in tekst:
        aer += 1
    else:
        lok += 1

print("qp = 1")
print("skripti sa runtime servisom:", rt)
print("skripti sa Aer simulatorom:", aer)
print("skripti samo lokalno:", lok)
print("najcesci uvozi:")
for ime, broj in uvozi.most_common(20):
    print(ime, broj)