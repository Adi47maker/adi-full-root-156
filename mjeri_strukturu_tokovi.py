# MJERI STRUKTURU TOKOVI qp = 1
# Isti pojmovi, ista normalizacija, 1 tok naspram 4 toka.
# Bez JOB, bez RU.
import re
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor

sys.stdout.reconfigure(encoding="utf-8")
qp = 1

pojmovi = ("ćip", "čip", "chip", "mozak", "brain", "stablo", "stabla",
           "tree", "bfs", "korijen", "korjen", "root", "tunel",
           "tunnel", "veza", "veze", "coupling", "edge",
           "trajnost", "istrajnost", "durability", "persistence",
           "prazan", "prazno", "empty", "centar", "center",
           "vaga", "balans", "ćelija", "celija", "ćelije",
           "celije", "cell", "neuron", "neuroni", "sinapsa",
           "sinapse", "synapse", "dendrit", "akson", "axon",
           "dnk", "dna")
najduzi_prvi = sorted(pojmovi, key=len, reverse=True)
pojmovi_b = {p.encode("utf-8"): p for p in pojmovi}
uzorak = re.compile(
    b"|".join(re.escape(p.encode("utf-8"))
              for p in najduzi_prvi))

def jedan_fajl(f):
    pojava = {p: 0 for p in pojmovi}
    fajlova = {p: 0 for p in pojmovi}
    samo_razmaci = []
    sadrzaj = open(f, "rb").read().lower()
    sadrzaj = sadrzaj.replace(
        "č".encode("utf-8"), "c".encode("utf-8")).replace(
        "ć".encode("utf-8"), "c".encode("utf-8")).replace(
        "š".encode("utf-8"), "s".encode("utf-8"))
    if not sadrzaj.strip():
        samo_razmaci.append(f)
    nadjeno_u_fajlu = set()
    for pogodak in uzorak.finditer(sadrzaj):
        pojam = pojmovi_b[pogodak.group()]
        pojava[pojam] += 1
        nadjeno_u_fajlu.add(pojam)
    if "istrajnost" in nadjeno_u_fajlu:
        nadjeno_u_fajlu.add("trajnost")
    for pojam in nadjeno_u_fajlu:
        fajlova[pojam] += 1
    return pojava, fajlova, samo_razmaci

def spoji(rezultati):
    pojava = {p: 0 for p in pojmovi}
    fajlova = {p: 0 for p in pojmovi}
    samo_razmaci = []
    for pj, fj, sr in rezultati:
        for p in pojmovi:
            pojava[p] += pj[p]
            fajlova[p] += fj[p]
        samo_razmaci.extend(sr)
    pojava["trajnost"] += pojava["istrajnost"]
    return pojava, fajlova, samo_razmaci

def main():
    print("qp =", qp)
    u_gitu = subprocess.check_output(
        ["git", "ls-files"], text=True,
        encoding="utf-8").splitlines()
    tekst_fajlovi = [
        f for f in u_gitu
        if f.rsplit(".", 1)[-1] in ("py", "md", "txt",
                                    "json", "csv", "html")]
    print("tekst fajlova:", len(tekst_fajlovi))

    pocetak = time.time()
    pojava1, fajlova1, sr1 = spoji(map(jedan_fajl, tekst_fajlovi))
    print("1 tok trajanje:", round(time.time() - pocetak, 2), "s")
    print("1 tok ukupno pojava:", sum(pojava1.values()))

    pocetak = time.time()
    with ProcessPoolExecutor(max_workers=4) as ex:
        pojava4, fajlova4, sr4 = spoji(
            ex.map(jedan_fajl, tekst_fajlovi, chunksize=4))
    print("4 toka trajanje:", round(time.time() - pocetak, 2), "s")
    print("4 toka ukupno pojava:", sum(pojava4.values()))
    print("pojava ista:", pojava1 == pojava4)
    print("fajlova ista:", fajlova1 == fajlova4)
    print("samo razmaci isti:", sr1 == sr4)
    for p in pojmovi:
        print(p + ":", "fajlova", fajlova4[p],
              "pojava", pojava4[p])
    print("qp = 1")

if __name__ == "__main__":
    main()