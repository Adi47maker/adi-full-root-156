# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_trampolina_posalji.py SAMO NA KOMANDU POSALJI
import json
import hashlib
import time
from qiskit import qasm2, transpile
from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit_ibm_runtime import SamplerV2 as Sampler

SEED = 418
qp = 1
SHOTS = 20000
BACKEND_IME = "ibm_kingston"
KORIJENI = [128, 28]
GRLO = [[56, 63], [65, 66], [78, 89], [79, 93]]

def sha256_fajl(ime):
    with open(ime, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("seed 418 vaga 78|0|78")
    print("qp = 1")
    print("PLOD 14 TRAMPOLINA POSALJI")
    print("backend", BACKEND_IME, "shots", SHOTS)
    odgovor = input("Upisi POSALJI za slanje, "
                    "sve drugo staje: ")
    if odgovor.strip() != "POSALJI":
        print("SEGMENT STAJE nije POSALJI, nista poslano")
        print("qp = 1")
        return
    pocetak = time.time()
    with open("plod_14_trampolina_priprema.json",
              encoding="utf-8") as f:
        priprema = json.load(f)
    if not priprema.get("spremno"):
        print("SEGMENT STAJE priprema nije spremna")
        return
    qasm_ime = "izvjestaj_418/plod_14_master51.qasm"
    with open(qasm_ime, encoding="utf-8") as f:
        qc = qasm2.loads(f.read())
    print("SEGMENT KOLO kubita", qc.num_qubits,
          "dubina", qc.depth(),
          "vrata", dict(qc.count_ops()))
    service = QiskitRuntimeService()
    backend = service.backend(BACKEND_IME)
    print("SEGMENT BACKEND", backend.name,
          "kubita", backend.num_qubits)
    target = backend.target
    provjera = {}
    mrtvo = []
    for v in KORIJENI + [146] + [x for par in GRLO
                                 for x in par]:
        try:
            err = target["measure"][(v,)].error
        except Exception:
            err = None
        provjera[v] = err
        print("SEGMENT SVJEZA KALIBRACIJA readout",
              v, err)
        if err is None or err >= 0.99:
            mrtvo.append(v)
    if mrtvo:
        print("SEGMENT STAJE mrtav readout", mrtvo,
              "nista poslano")
        print("qp = 1")
        return
    t_qc = transpile(
        qc, backend=backend,
        initial_layout=list(range(156)),
        optimization_level=0,
        seed_transpiler=SEED)
    vrata = dict(t_qc.count_ops())
    print("SEGMENT TRANSPILE dubina", t_qc.depth(),
          "vrata", vrata, "swap", vrata.get("swap", 0))
    if vrata.get("swap", 0) != 0:
        print("SEGMENT STAJE ima swap, nista poslano")
        return
    sampler = Sampler(mode=backend)
    sampler.options.default_shots = SHOTS
    sampler.options.seed_simulator = SEED
    sampler.options.twirling.enable_gates = True
    sampler.options.twirling.enable_measure = True
    sampler.options.dynamical_decoupling.enable = True
    sampler.options.dynamical_decoupling.sequence_type = "XY4"
    print("SEGMENT SAMPLER shots", SHOTS,
          "seed", SEED, "twirling True, XY4 True")
    job = sampler.run([t_qc])
    job_id = job.job_id()
    print("SEGMENT POSLANO job_id", job_id)
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "vrsta": "SLANJE_SA_JOB_ID",
             "ibm_job_id": job_id,
             "backend": BACKEND_IME,
             "shots": SHOTS,
             "svjeza_kalibracija_readout":
                 {str(k): v for k, v in provjera.items()},
             "dubina_transpile": t_qc.depth(),
             "vrata_transpile": vrata,
             "kolo_qasm": qasm_ime,
             "kolo_sha256": sha256_fajl(qasm_ime),
             "vrijeme_slanja_unix": time.time()}
    with open("plod_14_slanje_job.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_slanje_job.json")
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    print("qp = 1")

if __name__ == "__main__":
    main()