# UPISI BACKUP ISTINA qp = 1
# Napomena u INDEX dobija izmjerene backup brojeve.
# Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

s = open("INDEX.md", encoding="utf-8").read()
staro = "Backup fajlova ima 186. Originali se ne brisu."
novo = ("Backup po imenu u repou ima 12, u roditelju "
        "backup foldera 33 i backup fajlova 4435. "
        "Originali se ne brisu. Izmjereno 2026-12-30, qp = 1.")
if novo in s:
    print("INDEX vec ima backup istinu, ne upisujem dvaput")
elif staro in s:
    s = s.replace(staro, novo, 1)
    open("INDEX.md", "w", encoding="utf-8").write(s)
    print("INDEX Napomena backup nadogradjena: repo 12, "
          "roditelj 33 foldera, 4435 fajlova")
else:
    print("stari backup red nije nadjen slovo po slovo, ne diram")
    for red in s.splitlines():
        if "186" in red:
            print("  NADJENO:", red)

print("qp = 1")