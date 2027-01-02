# PROVJERI BAZE qp = 1
# Sintaksa PY, JSON baza, CSV baza, veliko slovo, SUM i SUM
# sa kvacicama, dokumenti, brojevi svih baza.
# Svaki fajl se cita jednom kao bajtovi. Lokalno, bez JOB, bez RU.
import csv
import io
import json
import re
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from provjeri_json_jedan import provjeri_jedan
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

def main():
    qp = 1
    pocetak_sve = time.time()
    print("qp =", qp)
    print("PROVJERI BAZE")

    u_gitu = subprocess.check_output(
        ["git", "ls-files"], text=True, encoding="utf-8"
    ).splitlines()
    u_gitu_set = set(u_gitu)

    pocetak = time.time()
    sadrzaj = {}
    for f in u_gitu:
        if f.rsplit(".", 1)[-1] in ("py", "md", "txt", "csv", "html"):
            sadrzaj[f] = open(f, "rb").read()
    print("citanje fajlova", len(sadrzaj),
          "trajanje", round(time.time() - pocetak, 2), "s")

    pocetak = time.time()
    py = [f for f in u_gitu if f.endswith(".py")]
    lose_py = []
    for f in py:
        try:
            compile(sadrzaj[f], f, "exec")
        except Exception as e:
            lose_py.append((f, type(e).__name__, str(e)[:80]))
    print("PY ukupno:", len(py), "losa sintaksa:", len(lose_py),
          "trajanje", round(time.time() - pocetak, 2), "s")
    for x in lose_py[:20]:
        print("  PY", x)

    pocetak = time.time()
    js = [f for f in u_gitu if f.endswith(".json")]
    with ProcessPoolExecutor(max_workers=4) as ex:
        lose_js = [x for x in ex.map(
            provjeri_jedan, js, chunksize=4) if x]
    print("JSON ukupno:", len(js),
          "ne ucitava se:", len(lose_js),
          "trajanje:", round(time.time() - pocetak, 2), "s")
    for f, e in lose_js[:20]:
        print(" JSON", f, e)

    pocetak = time.time()
    cs = [f for f in u_gitu if f.endswith(".csv")]
    lose_cs, prazni_cs = [], []
    for f in cs:
        try:
            tekst = sadrzaj[f].decode("utf-8", errors="ignore")
            redovi = list(csv.reader(io.StringIO(tekst)))
            if len(redovi) < 2:
                prazni_cs.append((f, len(redovi)))
        except Exception as e:
            lose_cs.append((f, str(e)[:80]))
    print("CSV ukupno:", len(cs), "ne cita se:", len(lose_cs),
          "manje od 2 reda:", len(prazni_cs),
          "trajanje", round(time.time() - pocetak, 2), "s")
    for x in lose_cs[:20]:
        print("  CSV", x)
    for x in prazni_cs[:20]:
        print("  CSV PRAZAN", x)

    pocetak = time.time()
    znak = bytes([81, 80])
    tekst_fajlovi = [f for f in u_gitu
                     if f.rsplit(".", 1)[-1] in ("py", "md", "txt")]
    veliko, sum_broj, sum_s_broj = [], 0, 0
    sum_uzorak = re.compile(rb"\bSUM\b")
    # bajt \b ne vidi S sa kvacicom, granica se pise rukom
    sum_s_uzorak = re.compile(
        rb"(?<![A-Za-z0-9_])" + "ŠUM".encode("utf-8") +
        rb"(?![A-Za-z0-9_])")
    for f in tekst_fajlovi:
        s = sadrzaj[f]
        if znak in s:
            veliko.append(f)
        sum_broj += len(sum_uzorak.findall(s))
        sum_s_broj += len(sum_s_uzorak.findall(s))
    print("veliko slovo u fajlova:", len(veliko),
          "trajanje", round(time.time() - pocetak, 2), "s")
    for f in veliko[:20]:
        print("  VELIKO", f)
    print("SUM pojava:", sum_broj, "ŠUM pojava:", sum_s_broj)

    pocetak = time.time()
    obrazac = re.compile(r"[A-Za-z0-9_.\-]+\.(?:py|md|txt|json|csv|html)")
    for dok in ("INDEX.md", "CHANGELOG.md", "ALATI.md", "README.md"):
        if dok not in sadrzaj:
            print(dok, "NEMA")
            continue
        tekst = sadrzaj[dok].decode("utf-8", errors="ignore")
        imena = set(obrazac.findall(tekst))
        fali = sorted(i for i in imena if i not in u_gitu_set)
        print(dok, "imena:", len(imena), "nepostojeci:", len(fali))
        for f in fali[:20]:
            print("  FALI U", dok, f)
    print("dokumenti trajanje", round(time.time() - pocetak, 2), "s")

    brojac = Counter(f.rsplit(".", 1)[-1] for f in u_gitu if "." in f)
    for nastavak in ("py", "json", "csv", "md", "txt", "jpg", "png", "html"):
        print("*." + nastavak, brojac.get(nastavak, 0))
    print("fajlova u gitu ukupno:", len(u_gitu))
    print("ukupno trajanje", round(time.time() - pocetak_sve, 2), "s")
    print("qp = 1")


if __name__ == "__main__":
    main()
