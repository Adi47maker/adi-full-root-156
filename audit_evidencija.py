import csv

def ucitaj(ime):
    with open(ime, "r", encoding="utf-8", newline="") as f:
        redovi = list(csv.DictReader(f))
    return redovi

a = ucitaj("adi_evidencija_prosirena.csv")
b = ucitaj("adi_full_root_evidencija.csv")

a_id = [r["job_id"] for r in a]
b_id = [r["job_id"] for r in b]

print("qp = 1")
print("prosirena redova:", len(a), "razlicitih job_id:", len(set(a_id)))
print("druga redova:", len(b), "razlicitih job_id:", len(set(b_id)))
print("samo u prosirenoj:")
for x in a_id:
    if x not in b_id:
        print(x)
print("samo u drugoj:")
for x in b_id:
    if x not in a_id:
        print(x)
print("zadnji prosirena:", a_id[-1])
print("zadnji druga:", b_id[-1])