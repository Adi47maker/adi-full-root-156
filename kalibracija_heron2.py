# kalibracija_heron2.py qp=1
# HERON2 KINGSTON FEZ SVJEZA KALIBRACIJA FLESH BFS
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib

SEED = 418
CIPOVI = ["ibm_kingston", "ibm_fez"]
KORJENI = [78, 128, 28]

def main():
    print("HERON2 KINGSTON FEZ KALIBRACIJA FLESH qp=1 seed", SEED)
    from qiskit_ibm_runtime import QiskitRuntimeService
    servis = QiskitRuntimeService()
    zapisi = {}
    for cip in CIPOVI:
        backend = servis.backend(cip)
        svojstva = backend.properties()
        print("SEGMENT CIP", cip,
              "kubita", backend.num_qubits,
              "kalibracija vrijeme",
              svojstva.last_update_date)
        kubiti = {}
        for k in range(backend.num_qubits):
            stavke = {}
            for stavka in svojstva.qubits[k]:
                stavke[stavka.name] = stavka.value
            kubiti[k] = {
                "t1": stavke.get("T1"),
                "t2": stavke.get("T2"),
                "frekvencija": stavke.get("frequency"),
                "readout": stavke.get("readout_error"),
                "prob_meas0_prep1":
                    stavke.get("prob_meas0_prep1"),
                "prob_meas1_prep0":
                    stavke.get("prob_meas1_prep0"),
            }
        cz = {}
        for kapija in svojstva.gates:
            if kapija.gate == "cz" and len(kapija.qubits) == 2:
                greska = None
                for p in kapija.parameters:
                    if p.name == "gate_error":
                        greska = p.value
                a, b = kapija.qubits
                cz[(a, b)] = greska
                cz[(b, a)] = greska
        readout_vrijednosti = [
            v["readout"] for v in kubiti.values()
            if isinstance(v["readout"], (int, float))]
        cz_vrijednosti = [
            g for (a, b), g in cz.items()
            if a < b and isinstance(g, (int, float))]
        najgori_readout = sorted(
            kubiti.items(),
            key=lambda x: -(x[1]["readout"] or 0))[:10]
        najgore_cz = sorted(
            [(a, b, g) for (a, b), g in cz.items() if a < b],
            key=lambda x: -(x[2] or 0))[:10]
        print("SEGMENT FLESH KOZA", cip,
              "readout suma 156",
              round(sum(readout_vrijednosti), 6),
              "prosjek",
              round(sum(readout_vrijednosti)
                    / len(readout_vrijednosti), 6),
              "najgori",
              [(k, round(v["readout"], 6))
               for k, v in najgori_readout])
        print("SEGMENT FLESH ZIVCI", cip,
              "cz veza", len(cz_vrijednosti),
              "cz suma", round(sum(cz_vrijednosti), 6),
              "prosjek",
              round(sum(cz_vrijednosti)
                    / len(cz_vrijednosti), 6),
              "najgore",
              [(a, b, round(g, 6)) for a, b, g in najgore_cz])
        for k in KORJENI:
            z = kubiti[k]
            susjedi = [g for (a, b), g in cz.items()
                       if a == k and g is not None]
            print("SEGMENT KORJEN", cip, k,
                  "t1", z["t1"], "t2", z["t2"],
                  "readout", z["readout"],
                  "cz susjeda", len(susjedi),
                  "cz prosjek",
                  round(sum(susjedi) / len(susjedi), 6)
                  if susjedi else None)
        zapis = {
            "qp": 1, "seed": SEED, "cip": cip,
            "kalibracija_vrijeme":
                str(svojstva.last_update_date),
            "kubiti": {str(k): v
                       for k, v in sorted(kubiti.items())},
            "cz_greska": {f"{a}-{b}": g
                          for (a, b), g in sorted(cz.items())
                          if a < b},
            "flesh": {
                "koza_readout_suma_156":
                    sum(readout_vrijednosti),
                "zivci_cz_suma": sum(cz_vrijednosti),
                "cz_veza": len(cz_vrijednosti)},
        }
        tekst = json.dumps(zapis, ensure_ascii=False,
                           sort_keys=True)
        zapis["sha256"] = hashlib.sha256(
            tekst.encode("utf-8")).hexdigest()
        ime = "kalibracija_" + cip + ".json"
        with open(ime, "w", encoding="utf-8") as f:
            json.dump(zapis, f, ensure_ascii=False,
                      indent=1, sort_keys=True)
        print("snimljeno", ime, "sha256", zapis["sha256"])
        zapisi[cip] = zapis
    k = zapisi["ibm_kingston"]["flesh"]
    fz = zapisi["ibm_fez"]["flesh"]
    print("SEGMENT USPOREDBA KOZA kingston",
          round(k["koza_readout_suma_156"], 6),
          "fez", round(fz["koza_readout_suma_156"], 6),
          "razlika kingston minus fez",
          round(k["koza_readout_suma_156"]
                - fz["koza_readout_suma_156"], 6))
    print("SEGMENT USPOREDBA ZIVCI kingston",
          round(k["zivci_cz_suma"], 6),
          "fez", round(fz["zivci_cz_suma"], 6),
          "razlika kingston minus fez",
          round(k["zivci_cz_suma"] - fz["zivci_cz_suma"], 6))
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()