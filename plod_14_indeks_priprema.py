# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_indeks_priprema.py INDEKS BEZ BRISANJA
import json
import hashlib
import time
import os
import glob

SEED = 418
qp = 1

def sha256_tekst(tekst):
    return hashlib.sha256(tekst.encode("utf-8")).hexdigest()

def sha256_fajl(ime):
    try:
        with open(ime, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None

def vrsta_fajla(ime):
    nisko = ime.lower()
    if nisko.endswith(".png"):
        return "MAPA_SLIKA"
    if nisko.endswith(".qasm"):
        return "KOLO_QASM"
    if nisko.endswith(".csv"):
        return "TABELA_CSV"
    if "counts_provjera" in nisko:
        return "SINTETICKI_TEST_NIJE_MJERENJE"
    if "trampolina" in nisko:
        return "PLAN_NIJE_POSLANO"
    if nisko.endswith(".py"):
        return "SKRIPTA"
    if nisko.endswith(".json"):
        try:
            with open(ime, encoding="utf-8") as f:
                d = json.load(f)
            if isinstance(d, dict):
                if d.get("ibm_job_id") or d.get("job_id"):
                    return "MJERENJE_SA_JOB_ID"
                if d.get("vrsta"):
                    return str(d["vrsta"])
                plan = d.get("plan", {})
                if isinstance(plan, dict) and plan.get(
                        "status") == "PRIPREMLJENO_NIJE_POSLANO":
                    return "PLAN_NIJE_POSLANO"
        except Exception:
            return "JSON_NEProcitan".upper()
        return "ZAPIS_LOKALNO"
    return "OSTALO"

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("seed 418 vaga 78|0|78")
    print("qp = 1")
    print("PLOD 14 INDEKS PRIPREMA BEZ BRISANJA")
    pocetak = time.time()
    greske = []
    fajlovi = []
    for uzorak in ["plod_14*.py", "plod_14*.json",
                   "plod_14*.png", "izvjestaj_418/*"]:
        fajlovi.extend(glob.glob(uzorak))
    fajlovi = sorted(set(f for f in fajlovi
                          if os.path.isfile(f)))
    indeks = []
    brojac = {}
    for ime in fajlovi:
        vrsta = vrsta_fajla(ime)
        brojac[vrsta] = brojac.get(vrsta, 0) + 1
        indeks.append({
            "fajl": ime.replace("\\", "/"),
            "vrsta": vrsta,
            "velicina_bajt": os.path.getsize(ime),
            "sha256": sha256_fajl(ime)})
    for vrsta in sorted(brojac):
        print("SEGMENT VRSTA", vrsta, brojac[vrsta])
    print("SEGMENT INDEKS ukupno fajlova", len(indeks))
    mjerenja = [x for x in indeks
                if x["vrsta"] == "MJERENJE_SA_JOB_ID"]
    print("SEGMENT MJERENJA SA JOB ID", len(mjerenja),
          [x["fajl"] for x in mjerenja])
    for x in indeks:
        print("SEGMENT FAJL", x["vrsta"], x["fajl"],
              x["velicina_bajt"])
    redovi = []
    redovi.append("# FULL ROOT QVANTUM 0101/1010")
    redovi.append("")
    redovi.append("seed 418, vaga 78|0|78, qp = 1")
    redovi.append("")
    redovi.append("Pravilo istine: izmjereno je samo "
                  "sa Job ID i backendom. "
                  "Test, plan i priprema nisu mjerenje.")
    redovi.append("")
    redovi.append("| Vrsta | Fajl | Bajt |")
    redovi.append("|---|---|---|")
    for x in indeks:
        redovi.append("| " + x["vrsta"] + " | " +
                      x["fajl"] + " | " +
                      str(x["velicina_bajt"]) + " |")
    redovi.append("")
    redovi.append("Nista nije obrisano. "
                  "Indeks je priprema.")
    redovi.append("")
    redovi.append("qp = 1")
    with open("INDEKS_PLOD14.md", "w", encoding="utf-8") as f:
        f.write("\n".join(redovi) + "\n")
    print("SEGMENT INDEKS snimljeno INDEKS_PLOD14.md")
    tacno = len(greske) == 0
    print("SEGMENT INDEKS PRIPREMA tacno", tacno,
          "greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "vrsta": "INDEKS_PRIPREMA_BEZ_BRISANJA",
             "ibm_job_id": None, "backend": None,
             "brojac_vrsta": brojac,
             "mjerenja_sa_job_id": len(mjerenja),
             "indeks": indeks, "tacno": tacno,
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_indeks_priprema.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_indeks_priprema.json")
    print("bez IBM posla, bez RU, nista obrisano")
    print("qp = 1")

if __name__ == "__main__":
    main()