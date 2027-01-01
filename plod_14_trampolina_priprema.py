# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_trampolina_priprema.py PRIPREMA BEZ SLANJA
import json
import hashlib
import time
import os
from qiskit import qasm2

SEED = 418
qp = 1
SHOTS = 20000

def sha256_tekst(tekst):
    return hashlib.sha256(tekst.encode("utf-8")).hexdigest()

def sha256_fajl(ime):
    try:
        with open(ime, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("seed 418 vaga 78|0|78")
    print("qp = 1")
    print("PLOD 14 TRAMPOLINA PRIPREMA BEZ SLANJA")
    pocetak = time.time()
    greske = []
    with open("plod_14_master51_plitko.json",
              encoding="utf-8") as f:
        master51 = json.load(f)
    print("SEGMENT MASTER51 zakopcana",
          master51.get("zakopcana"),
          "dubina", master51.get("dubina"),
          "cz", master51.get("cz_stablo"),
          "xy4", master51.get("xy4_ukupno"),
          "swap", master51.get("swap"),
          "hamming", master51.get("hamming"))
    if not master51.get("zakopcana"):
        greske.append("master51 nije zakopcana")
    qasm_ime = "izvjestaj_418/plod_14_master51.qasm"
    with open(qasm_ime, encoding="utf-8") as f:
        qc = qasm2.loads(f.read())
    vrata = dict(qc.count_ops())
    print("SEGMENT KOLO kubita", qc.num_qubits,
          "klasicnih", qc.num_clbits,
          "dubina", qc.depth(),
          "vrata", vrata,
          "ukupno_vrata", sum(vrata.values()))
    if qc.num_qubits != 156:
        greske.append("kolo nije 156 kubita")
    if vrata.get("swap", 0) != 0:
        greske.append("ima swap")
    if vrata.get("cz", 0) != 153:
        greske.append("cz nije 153")
    if vrata.get("measure", 0) != 156:
        greske.append("mjerenje nije 156")
    plan = {
        "qp": 1, "seed": SEED, "shots": SHOTS,
        "backend_glavni": "ibm_kingston",
        "backend_poredjenje": "ibm_fez",
        "kolo_qasm": qasm_ime,
        "kolo_sha256": sha256_fajl(qasm_ime),
        "master51_sha256": master51.get("sha256"),
        "dubina": qc.depth(),
        "vrata": vrata,
        "sampler_opcije": {
            "seed_simulator": SEED,
            "default_shots": SHOTS,
            "twirling": {
                "enable_gates": True,
                "enable_measure": True,
                "num_randomizations": "auto",
                "shots_per_randomization": "auto"},
            "dynamical_decoupling": {
                "enable": True,
                "sequence_type": "XY4"}},
        "pravila": [
            "ne salji bez komande POSALJI",
            "svjeza kalibracija na dan slanja",
            "provjeri RU prije slanja",
            "korijeni 128 i 28 se ne sijeku",
            "grlo se ne sijece",
            "svi 156 plodova ostaju",
            "slabi dobija lijek, niko se ne progoni",
            "qp uvijek malo, qp = 1"],
        "status": "PRIPREMLJENO_NIJE_POSLANO"}
    print("SEGMENT PLAN backend", plan["backend_glavni"],
          "poredjenje", plan["backend_poredjenje"],
          "shots", SHOTS, "seed", SEED)
    print("SEGMENT PLAN status", plan["status"])
    for pravilo in plan["pravila"]:
        print("SEGMENT PRAVILO", pravilo)
    spremno = len(greske) == 0
    print("SEGMENT TRAMPOLINA spremno", spremno,
          "greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "plan": plan, "spremno": spremno,
             "sha256_lanac": {
                 "master51_json": sha256_fajl(
                     "plod_14_master51_plitko.json"),
                 "master51_qasm": sha256_fajl(qasm_ime)},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_trampolina_priprema.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_trampolina_priprema.json")
    print("bez IBM posla, bez RU, nije poslano")
    print("qp = 1")

if __name__ == "__main__":
    main()