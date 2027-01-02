# ISPRAVI STRUKTURU MODUL qp = 1
# Modul i mjerenje dobijaju pojam cip sa kvacicom ć,
# kao original: ćip i čip oboje. Bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

for fajl in ("provjeri_strukturu_jedan.py",
             "mjeri_strukturu_tokovi.py"):
    s = open(fajl, encoding="utf-8").read()
    if '"ćip"' in s:
        print(fajl, "vec ima ćip, ne diram")
    elif '"čip", "chip"' in s:
        s = s.replace('"čip", "chip"',
                      '"ćip", "čip", "chip"', 1)
        open(fajl, "w", encoding="utf-8").write(s)
        print(fajl, "dodan pojam ćip prije čip")
    else:
        print(fajl, "oblik nije nadjen, ne diram")

print("qp = 1")