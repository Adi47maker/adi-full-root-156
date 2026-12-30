# ISPRAVI MOZAK MODUL qp = 1
# Modul i mjerenje dobijaju pojam svjest, kao original.
# Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

for fajl in ("provjeri_mozak_jedan.py",
             "mjeri_mozak_tokovi.py"):
    s = open(fajl, encoding="utf-8").read()
    if '"svjest"' in s:
        print(fajl, "vec ima svjest, ne diram")
    elif '"svijest", "misao"' in s:
        s = s.replace('"svijest", "misao"',
                      '"svijest", "svjest", "misao"', 1)
        open(fajl, "w", encoding="utf-8").write(s)
        print(fajl, "dodan pojam svjest poslije svijest")
    else:
        print(fajl, "oblik nije nadjen, ne diram")

print("qp = 1")