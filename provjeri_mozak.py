# PROVJERI MOZAK qp = 1
# Gdje mozak i brain zive u repou, u kojoj vezi.
# Lokalno, bez JOB, bez RU. Nista ne mijenja, samo cita.
import subprocess

qp = 1
print("qp =", qp)
print("PROVJERI MOZAK")

u_gitu = subprocess.check_output(
    ["git", "ls-files"], text=True, encoding="utf-8"
).splitlines()

for pojam in ("mozak", "brain", "master mind", "mastermind", "um", "svijest", "svjest", "misao", "fokus", "centar"):
    print()
    print("==", pojam)
    broj = 0
    for f in u_gitu:
        if f.rsplit(".", 1)[-1] not in ("py", "md", "txt", "json", "csv", "html"):
            continue
        for i, linija in enumerate(open(f, encoding="utf-8", errors="ignore"), 1):
            if pojam in linija.lower():
                broj += 1
                if broj <= 15:
                    print(f"{f}:{i}: {linija.strip()[:110]}")
    print("ukupno pojava:", broj)

print()
print("qp = 1")