# provjeri_sum.py qp=1 SUM naspram SUMA kvacica se ne brise
import os, re
from collections import Counter

OBLICI = ["šum","šuma","šumu","šume","šumom","šumovi","šumova","šumovima","šumove",
"bešuman","bešumnost","šušti","šuštanje","šušanj","tišina","duša","uho","ušna","školjka",
"greška","zaštita","rešetka","šesterokut","slušati","pišem","dišem","tiši","viši","nošen",
"mišlju","pameću","lišće","nadjačati","razjasniti","izjednačiti","ćelija","ćip","čip","svijest","svjest"]
SUM_RIJEC = "sum"

brojac = Counter()
sve_s = Counter()
fajlova = 0
for korijen, mape, fajlovi in os.walk("."):
    if ".git" in korijen:
        continue
    for ime in fajlovi:
        if ime == "provjeri_sum.py" or not ime.lower().endswith((".py", ".md", ".txt")):
            continue
        put = os.path.join(korijen, ime)
        try:
            tekst = open(put, encoding="utf-8", errors="ignore").read().lower()
        except OSError:
            continue
        fajlova += 1
        rijeci = re.findall(r"[a-zčćžšđ]+", tekst)
        for r in rijeci:
            if "š" in r:
                sve_s[r] += 1
        for oblik in OBLICI + [SUM_RIJEC]:
            brojac[oblik] += rijeci.count(oblik)

print("PROVJERI SUM qp=1 fajlova", fajlova)
sum_funkcija = 0
for korijen, mape, fajlovi in os.walk("."):
    if ".git" in korijen:
        continue
    for ime in fajlovi:
        if ime == "provjeri_sum.py" or not ime.lower().endswith((".py", ".md", ".txt")):
            continue
        try:
            sum_funkcija += open(os.path.join(korijen, ime), encoding="utf-8", errors="ignore").read().lower().count("sum(")
        except OSError:
            pass
print("SUM ukupno sum =", brojac[SUM_RIJEC])
print("SUM funkcija sum( =", sum_funkcija)
print("SUM rijec bez funkcije =", brojac[SUM_RIJEC] - sum_funkcija)
print("SUMA oblici:")
for oblik in OBLICI:
    print(oblik, brojac[oblik])
print("SVE rijeci sa s kvacicom razlicitih =", len(sve_s), "ukupno =", sum(sve_s.values()))
for rijec, broj in sve_s.most_common(50):
    print(rijec, broj)
print("qp = 1")