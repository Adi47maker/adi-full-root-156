# PROVJERI MOZAK qp = 1
# Gdje mozak i brain zive u repou, u kojoj vezi.
# Jedan prolaz kroz fajlove, svi pojmovi odjednom.
# Fajl se cita jednom kao bajtovi. Lokalno, bez JOB, bez RU.
# Nista ne mijenja, samo cita.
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

pojmovi_b = tuple(p.encode("utf-8") for p in pojmovi)
uzorak = re.compile(
    b"|".join(re.escape(p) for p in
              sorted(pojmovi_b, key=len, reverse=True)))

broj = {p: 0 for p in pojmovi}
primjeri = {p: [] for p in pojmovi}

for f in u_gitu:
    if f.rsplit(".", 1)[-1] not in ("py", "md", "txt", "json", "csv", "html"):
        continue
    mala = open(f, "rb").read().lower()
    if not uzorak.search(mala):
        continue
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

for pojam in pojmovi:
    print()
    print("==", pojam)
    for primjer in primjeri[pojam]:
        print(primjer)
    print("ukupno pojava:", broj[pojam])

print()
print("trajanje", round(time.time() - pocetak, 2), "s")
print("qp = 1")