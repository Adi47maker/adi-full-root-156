# PROVJERI MOZAK JEDAN qp = 1
# Jedan fajl, svi pojmovi, za 4 toka. Bez JOB, bez RU.
import re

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