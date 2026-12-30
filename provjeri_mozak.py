# PROVJERI MOZAK qp = 1
# Gdje mozak i brain zive u repou, u kojoj vezi.
# Jedan prolaz kroz fajlove, svi pojmovi odjednom.
# Lokalno, bez JOB, bez RU. Nista ne mijenja, samo cita.
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")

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

uzorak = re.compile(
    "|".join(re.escape(p) for p in sorted(pojmovi, key=len, reverse=True))
)

broj = {p: 0 for p in pojmovi}
primjeri = {p: [] for p in pojmovi}

for f in u_gitu:
    if f.rsplit(".", 1)[-1] not in ("py", "md", "txt", "json", "csv", "html"):
        continue
    for i, linija in enumerate(
            open(f, encoding="utf-8", errors="ignore"), 1):
        mala = linija.lower()
        if not uzorak.search(mala):
            continue
        for pojam in pojmovi:
            if pojam in mala:
                broj[pojam] += 1
                if len(primjeri[pojam]) < 15:
                    primjeri[pojam].append(
                        f"{f}:{i}: {linija.strip()[:110]}")

for pojam in pojmovi:
    print()
    print("==", pojam)
    for primjer in primjeri[pojam]:
        print(primjer)
    print("ukupno pojava:", broj[pojam])

print()
print("trajanje", round(time.time() - pocetak, 2), "s")
print("qp = 1")