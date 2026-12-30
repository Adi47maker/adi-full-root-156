# UPISI ALATI BROJEVI qp = 1
# ALATI sigil i baze brojevi na zadnji izmjereni krug.
# Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

s = open("ALATI.md", encoding="utf-8").read()
zamjene = [
    ("manifest 405 fajlova, sigil OK 405",
     "manifest 417 fajlova, sigil OK 417"),
    ("PY 350", "PY 360"),
    ("SUM\n312", "SUM\n324"),
    ("SUM 312", "SUM 324"),
    ("fajlova u gitu 626", "fajlova u gitu 637"),
]
uradjeno = 0
for staro, novo in zamjene:
    if staro in s:
        s = s.replace(staro, novo, 1)
        uradjeno += 1
        print("zamijenjeno:", staro.replace("\n", " "),
              "->", novo.replace("\n", " "))
if uradjeno:
    open("ALATI.md", "w", encoding="utf-8").write(s)
    print("ALATI brojevi nadogradjeni, zamjena:", uradjeno)
else:
    print("stari brojevi nisu nadjeni, ne diram")

print("qp = 1")