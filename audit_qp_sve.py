import pathlib

znak = chr(81) + chr(80)
print("qp = 1")
for uzorak in ("*.py", "*.md", "*.txt", "*.json", "*.csv"):
    fajlova = 0
    ukupno = 0
    for p in sorted(pathlib.Path(".").glob(uzorak)):
        tekst = p.read_text(encoding="utf-8", errors="ignore")
        broj = tekst.count(znak)
        if broj:
            fajlova += 1
            ukupno += broj
    print(uzorak, "fajlova sa velikim znakom:", fajlova, "ukupno:", ukupno)