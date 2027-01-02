import csv
import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from qiskit_ibm_runtime import QiskitRuntimeService

# REZULTAT JOB-a FULL ROOT 156 | samo citanje gotovog posla | qp = 1
JOB_ID = "dcp82mu3bgfs73e14ho0"
BROJ_KUBITA = 156
SJEME = 418
qp = 1

def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))

def obradi(counts):
    ukupno = sum(counts.values())
    cilj_01 = "01" * 78
    cilj_10 = "10" * 78
    pop = balansirani = parni = 0
    zbir_h = 0.0
    min_h = 156
    redovi = []
    for sirovi, broj in counts.items():
        rl = sirovi.replace(" ", "").zfill(156)[-156:]
        lr = rl[::-1]
        # Nasa struktura: uzorak q%2 u L->R je 0101...
        d = hamming(lr, cilj_01)
        zbir_h += d * broj
        min_h = min(min_h, d)
        if lr in (cilj_01, cilj_10):
            pop += broj
        if lr.count("0") == 78:
            balansirani += broj
        if lr.count("1") % 2 == 0:
            parni += broj
        redovi.append({"bitstring_LR": lr, "broj": broj,
                       "nule": lr.count("0"), "jedinice": lr.count("1"),
                       "hamming_0101": d})
    redovi.sort(key=lambda x: -x["broj"])
    p_pop = pop / ukupno
    p_par = parni / ukupno
    fidelnost = (p_pop + p_par) / 2
    return {
        "shots_ukupno": ukupno,
        "hamming_prosjek": round(zbir_h / ukupno, 4),
        "min_hamming": min_h,
        "p_pop": round(p_pop, 6),
        "p_parity_even": round(p_par, 6),
        "p_balansirano_78_78": round(balansirani / ukupno, 6),
        "F": round(fidelnost, 6),
        "status": "NIJE_DOKAZANO" if fidelnost < 0.5 else "KANDIDAT_ZA_PROVJERU",
        "top5": redovi[:5],
    }

def main():
    servis = QiskitRuntimeService()
    posao = servis.job(JOB_ID)
    print(f"JOB {JOB_ID} status {posao.status()} qp = 1")
    counts = posao.result()[0].data.meas.get_counts()
    metrike = obradi(counts)
    print(f"[6] IZRAČUNAJ hamming {metrike['hamming_prosjek']} min {metrike['min_hamming']}")
    print(f"[7] PRIMIJETI F {metrike['F']} {metrike['status']}")
    print(f"[7] balansirano 78=78 udio {metrike['p_balansirano_78_78']}")
    zapis = {"job_id": JOB_ID, "sjeme": SJEME, "qp": qp,
             "vrijeme_utc": datetime.now(timezone.utc).isoformat(),
             "metrike": metrike}
    tekst = json.dumps(zapis, ensure_ascii=False, indent=2, sort_keys=True)
    sigil = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    zapis["PROOF_SIGIL"] = sigil
    with open(f"rezultat_{JOB_ID}.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.flush(); os.fsync(f.fileno())
    with open(f"rezultat_{JOB_ID}.csv", "w", newline="", encoding="utf-8") as f:
        pisac = csv.writer(f)
        pisac.writerow(["metrika", "vrijednost"])
        for k, v in metrike.items():
            if k != "top5":
                pisac.writerow([k, v])
        pisac.writerow(["PROOF_SIGIL", sigil])
    print(f"[12] BLJESAK PROOF-SIGIL {sigil[:16]} qp = 1")
    print(f"[11] IZVJESTI rezultat_{JOB_ID}.json i .csv sacuvani")

if __name__ == "__main__":
    main()
