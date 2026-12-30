# PROVJERI MOZAK qp = 1
# Gdje mozak i brain zive u repou, u kojoj vezi.
# Jedan prolaz kroz fajlove, svi pojmovi odjednom.
# Fajl se cita jednom kao bajtovi. Lokalno, bez JOB, bez RU.
# Nista ne mijenja, samo cita.
import re
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from provjeri_mozak_jedan import jedan_fajl, pojmovi

sys.stdout.reconfigure(encoding="utf-8")

def main():
    qp = 1
    pocetak = time.time()
    print("qp =", qp)
    print("PROVJERI MOZAK")

    u_gitu = subprocess.check_output(
        ["git", "ls-files"], text=True, encoding="utf-8"
    ).splitlines()

    pojmovi = ("mozak", "brain", "master mind", "mastermind", "um",
               "svijest", "svjest", "misao", "fokus", "centar",
               "ćelija", "celija", "ćelije", "celije", "cell",
               "neuron", "neuroni", "sinapsa", "sinapse", "synapse",
               "dendrit", "akson", "axon", "dnk", "dna")

    pojmovi_b = tuple(p.encode("utf-8") for p in pojmovi)
    uzorak = re.compile(
        b"|".join(re.escape(p) for p in
                  sorted(pojmovi_b, key=len, reverse=True)))

    broj = {p: 0 for p in pojmovi}
    primjeri = {p: [] for p in pojmovi}
    with ProcessPoolExecutor(max_workers=4) as ex:
        rezultati = ex.map(jedan_fajl, u_gitu, chunksize=4)
        for b, pr in rezultati:
            for p in pojmovi:
                broj[p] += b[p]
                for x in pr[p]:
                    if len(primjeri[p]) < 15:
                        primjeri[p].append(x)

    for pojam in pojmovi:
        print()
        print("==", pojam)
        for primjer in primjeri[pojam]:
            print(primjer)
        print("ukupno pojava:", broj[pojam])

    print()
    print("trajanje", round(time.time() - pocetak, 2), "s")
    print("qp = 1")


if __name__ == "__main__":
    main()
