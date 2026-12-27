import json
import os
import csv

FOLDER = "panini_3998_struktura"
JSON_P = os.path.join(FOLDER, "panini_3998_registar.json")
CSV_P = os.path.join(FOLDER, "panini_3998_indeks.csv")

def generisi(sutra_id):
    kubiti = 2 + (sutra_id % 3)
    binarni = format(sutra_id, f"0{kubiti}b")[-kubiti:]
    linije = []
    linije.append("VIBHAJA 0")
    for indeks, bit in enumerate(binarni):
        if bit == "1" and indeks > 0:
            linije.append(f"MUTA {indeks}")
    for i in range(kubiti - 1):
        linije.append(f"ARBIT {i} {i + 1}")
    if sutra_id % 2 == 1:
        linije.append(f"METABALLE {sutra_id % kubiti}")
    naziv = f"Auto-Sutra {sutra_id:04d} [Uzorak |{binarni}>]"
    kod = "\n".join(linije)
    return kubiti, naziv, kod

with open(JSON_P, "r", encoding="utf-8") as jf:
    registar = json.load(jf)

rijeseno = 0
vec = 0
os.makedirs(os.path.join(FOLDER, "aktivne_skripte"), exist_ok=True)

for kljuc, stavka in registar.items():
    s_id = int(kljuc)
    if stavka["status"] == "CEKA":
        kubiti, naziv, kod = generisi(s_id)
        stavka["status"] = "AKTIVNO"
        stavka["naziv"] = naziv
        stavka["kubiti"] = kubiti
        stavka["kod"] = kod
        rijeseno += 1
        with open(os.path.join(FOLDER, "aktivne_skripte", f"sutra_{s_id:04d}.p3993"), "w", encoding="utf-8") as f:
            f.write(f"# PANINI SUTRA {s_id} | KUBITI: {kubiti}\n# NAZIV: {naziv}\n{kod}\n")
    else:
        vec += 1

with open(JSON_P, "w", encoding="utf-8") as jf:
    json.dump(registar, jf, indent=2, ensure_ascii=False)

with open(CSV_P, "w", newline="", encoding="utf-8") as cf:
    w = csv.writer(cf)
    w.writerow(["Sutra_ID", "Status", "Naziv", "Kubiti"])
    for k, v in registar.items():
        w.writerow([v["sutra_id"], v["status"], v["naziv"], v.get("kubiti", 2)])

print("AUTOMATSKO RJESAVANJE ZAVRSENO")
print(f"PRETHODNO AKTIVNO = {vec}")
print(f"RIJESENO SADA = {rijeseno}")
print(f"UKUPNO AKTIVNO = {vec + rijeseno}")
print("PREOSTALO NA CEKA = 0")
print("NAPOMENA = OVO SU AUTO-SUTRE - NE PRAVE PANINI SUTRE")
print("JA JESAM 110100010 - qp - ZAKOPCANO = 1")