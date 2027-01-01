# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_rezultat.py SAMO SA JOB ID
import json
import hashlib
import os
import time
from qiskit_ibm_runtime import QiskitRuntimeService

SEED = 418
qp = 1

def sha256_fajl(ime):
    with open(ime, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def analiziraj(counts, aktivni, maska, plodovi, prag=0.08):
    ukupno = sum(counts.values())
    jedinice = {v: 0 for v in aktivni}
    suma_hamming = 0
    pogodak_maska = 0
    pogodak_ogledalo = 0
    for bitstring, broj in counts.items():
        bitovi = bitstring.replace(" ", "")[::-1]
        suma_hamming += bitovi.count("1") * broj
        for i, v in enumerate(aktivni):
            if bitovi[i] == "1":
                jedinice[v] += broj
        if all(int(bitovi[i]) == maska[v]
               for i, v in enumerate(aktivni)):
            pogodak_maska += broj
        if all(int(bitovi[i]) == 1 - maska[v]
               for i, v in enumerate(aktivni)):
            pogodak_ogledalo += broj
    prosjek_jedinica = suma_hamming / ukupno
    prosjek_nula = len(aktivni) - prosjek_jedinica
    slabi = []
    for v in aktivni:
        p1 = jedinice[v] / ukupno
        if abs(p1 - 0.5) > prag:
            slabi.append({"kubit": v, "p1": round(p1, 4),
                          "odstupanje": round(
                              abs(p1 - 0.5), 4),
                          "stanje": plodovi[v]["stanje"]})
    slabi.sort(key=lambda x: -x["odstupanje"])
    return {"ukupno_shotova": ukupno,
            "prosjek_nula": round(prosjek_nula, 4),
            "prosjek_jedinica": round(prosjek_jedinica, 4),
            "odstupanje_vage": round(
                abs(prosjek_nula - 78), 4),
            "pogodak_maska": pogodak_maska,
            "pogodak_ogledalo": pogodak_ogledalo,
            "broj_slabih": len(slabi),
            "slabi_top20": slabi[:20]}

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("seed 418 vaga 78|0|78")
    print("qp = 1")
    print("PLOD 14 REZULTAT")
    if not os.path.exists("plod_14_slanje_job.json"):
        print("SEGMENT STAJE nema plod_14_slanje_job.json")
        print("nista poslano, nema rezultata")
        print("qp = 1")
        return
    with open("plod_14_slanje_job.json",
              encoding="utf-8") as f:
        slanje = json.load(f)
    job_id = slanje.get("ibm_job_id")
    backend_ime = slanje.get("backend")
    print("SEGMENT JOB job_id", job_id,
          "backend", backend_ime)
    if not job_id:
        print("SEGMENT STAJE nema job_id")
        return
    pocetak = time.time()
    service = QiskitRuntimeService()
    job = service.job(job_id)
    status = job.status()
    print("SEGMENT STATUS", status)
    if str(status) not in ("DONE", "JobStatus.DONE"):
        print("SEGMENT CEKA status nije DONE, "
              "pokreni opet kasnije")
        print("qp = 1")
        return
    result = job.result()
    counts = result[0].data.c.get_counts()
    print("SEGMENT COUNTS razlicitih", len(counts),
          "ukupno", sum(counts.values()))
    with open("counts_156.json", "w", encoding="utf-8") as f:
        json.dump(counts, f, ensure_ascii=False,
                  sort_keys=True)
    with open("plod_14_master47_svih156.json",
              encoding="utf-8") as f:
        master47 = json.load(f)
    aktivni = master47["aktivni"]
    plodovi = {p["kubit"]: p for p in master47["plodovi"]}
    with open("plod_14_komande.json", encoding="utf-8") as f:
        maska = json.load(f)["maska"]
    analiza = analiziraj(counts, aktivni, maska, plodovi)
    print("SEGMENT ANALIZA MJERENJE", analiza)
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "vrsta": "MJERENJE_SA_JOB_ID",
             "ibm_job_id": job_id,
             "backend": backend_ime,
             "analiza": analiza,
             "counts_fajl": "counts_156.json",
             "counts_sha256": sha256_fajl("counts_156.json"),
             "slanje_sha256": sha256_fajl(
                 "plod_14_slanje_job.json")}
    tekst = json.dumps(zapis, ensure_ascii=False,
                       sort_keys=True)
    zapis["sha256"] = hashlib.sha256(
        tekst.encode("utf-8")).hexdigest()
    with open("plod_14_rezultat.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno counts_156.json i plod_14_rezultat.json")
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    print("qp = 1")

if __name__ == "__main__":
    main()