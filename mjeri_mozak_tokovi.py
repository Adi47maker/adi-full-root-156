# MJERI MOZAK TOKOVI qp = 1
# Isti pojmovi, isti broj, 1 tok naspram 4 toka.
# Bez JOB, bez RU.
import re
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor

sys.stdout.reconfigure(encoding="utf-8")
qp = 1

pojmovi = ("mozak", "brain", "master mind", "mastermind", "um",
           "svijest", "svjest", "misao", "fokus", "centar",
           "ćelija", "celija", "ćelije", "celije", "cell",
           "neuron", "neuroni", "sinapsa", "sinapse", "synapse",
           "dendrit", "akson", "axon", "dnk", "dna")
pojmovi_b = tuple(p.encode("utf-8") for p in pojmovi)
uzorak = re.compile(
    b"|".join(re.escape(p) for p in
              sorted(pojmovi_b, key=len, reverse=True)))

def jedan_fajl(f):
    broj = {p: 0 for p in pojmovi}
    primjeri = {p: [] for p in pojmovi}
    if f.rsplit(".", 1)[-1] not in ("py", "md", "txt",
                                    "json", "csv", "html"):
        return broj, primjeri
    mala = open(f, "rb").read().lower()
    if not uzorak.search(mala):
        return broj, primjeri
    for i, linija in enumerate(mala.splitlines(), 1):
        if not uzorak.search(linija):
            continue
        for pojam, pojam_b in zip(pojmovi, pojmovi_b):
            if pojam_b in linija:
                broj[pojam] += 1
                if len(primjeri[pojam]) < 15:
                    tekst = linija.decode(
                        "utf-8", errors="ignore").strip()[:110]
                    primjeri[pojam].append(f"{f}:{i}: {tekst}")
    return broj, primjeri

def spoji(rezultati):
    broj = {p: 0 for p in pojmovi}
    primjeri = {p: [] for p in pojmovi}
    for b, pr in rezultati:
        for p in pojmovi:
            broj[p] += b[p]
            for x in pr[p]:
                if len(primjeri[p]) < 15:
                    primjeri[p].append(x)
    return broj, primjeri

def main():
    print("qp =", qp)
    u_gitu = subprocess.check_output(
        ["git", "ls-files"], text=True,
        encoding="utf-8").splitlines()
    print("fajlova:", len(u_gitu))

    pocetak = time.time()
    broj1, primjeri1 = spoji(map(jedan_fajl, u_gitu))
    print("1 tok trajanje:", round(time.time() - pocetak, 2), "s")
    print("1 tok ukupno:", sum(broj1.values()))

    pocetak = time.time()
    with ProcessPoolExecutor(max_workers=4) as ex:
        broj4, primjeri4 = spoji(
            ex.map(jedan_fajl, u_gitu, chunksize=4))
    print("4 toka trajanje:", round(time.time() - pocetak, 2), "s")
    print("4 toka ukupno:", sum(broj4.values()))
    print("broj isti:", broj1 == broj4)
    print("primjeri isti:", primjeri1 == primjeri4)
    for p in pojmovi:
        print(p, broj4[p])
    print("qp = 1")

if __name__ == "__main__":
    main()