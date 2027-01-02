# POPRAVI TOKEN V194 qp = 1
# adi_v194.py red TOKEN = vrijednost postaje token iz okoline.
# Tajna se ne ispisuje. Lokalno, bez JOB, bez RU.
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

s = open("adi_v194.py", encoding="utf-8").read()
uzorak = re.compile(
    r'^TOKEN\s*=\s*[\x27\x22][^\x27\x22]{20,}[\x27\x22]\s*$',
    re.M)
if not uzorak.search(s):
    print("TOKEN dodjela nije nadjena, ne diram")
else:
    s = uzorak.sub(
        'TOKEN = os.environ.get("IBM_QUANTUM_TOKEN", "")',
        s, count=1)
    if not re.search(r'^import os\s*$', s, re.M):
        s = s.replace("import", "import os\nimport", 1)
        print("dodan import os")
    open("adi_v194.py", "w", encoding="utf-8").write(s)
    print("adi_v194.py TOKEN sada iz okoline, vrijednost uklonjena")

print("qp = 1")