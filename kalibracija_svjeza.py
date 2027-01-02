# kalibracija_svjeza.py qp=1
# svjeza kalibracija danas: T1 T2 frekvencija readout cz greska
# korjen 78 potvrda pravim brojevima, bez IBM posla, bez RU
import json
import hashlib
from collections import defaultdict

SEED = 418
CIP = "ibm_kingston"
KORJENI = [78, 134, 70, 66, 90]

def main():
    print("KALIBRACIJA SVJEZA qp=1 seed", SEED)
    from qiskit_ibm_runtime import QiskitRuntimeService
    backend = QiskitRuntimeService().backend(CIP)
    print("cip", CIP, "kubita", backend.num_qubits)
    svojstva = backend.properties()
    print("kalibracija vrijeme", svojstva.last_update_date)
    kubiti = {}
    for k in range(backend.num_qubits):
        zapis = {}
        for stavka in svojstva.qubits[k]:
            zapis[stavka.name] = stavka.value
        kubiti[k] = {
            "t1": zapis.get("T1"),
            "t2": zapis.get("T2"),
            "frekvencija": zapis.get("frequency"),
            "readout": zapis.get("readout_error"),
            "prob_meas0_prep1": zapis.get("prob_meas0_prep1"),
            "prob_meas1_prep0": zapis.get("prob_meas1_prep0"),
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
    print("cz veza sa greskom", len(cz) // 2)
    with open("trampolina_418_ibm_kingston.json", encoding="utf-8") as f:
        t = json.load(f)
    jaki = {int(k): float(x) for k, x in t["jaki_kubiti"].items()}
    with open("stablo_78.json", encoding="utf-8") as f:
        s = json.load(f)
    grane = [tuple(g) for g in s["grane"]]
    # grane stabla cz greska danas
    greske_grana = [(a, b, cz.get((a, b))) for a, b in grane]
    poznate = [g for _, _, g in greske_grana if g is not None]
    print("grane stabla", len(grane), "cz greska poznata", len(poznate))
    if poznate:
        print("cz greska grana prosjek", round(sum(poznate) / len(poznate), 6),
              "najveca", round(max(poznate), 6),
              "najmanja", round(min(poznate), 6))
        najgore = sorted(greske_grana,
                         key=lambda x: -(x[2] or 0))[:10]
        print("NAJGORE CZ GRANE DANAS")
        for a, b, g in najgore:
            print("grana", a, b, "cz_greska", g)
    # korjeni pravim brojevima danas
    print("KORJENI DANAS")
    for k in KORJENI:
        z = kubiti[k]
        susjedi_cz = [g for (a, b), g in cz.items()
                      if a == k and g is not None]
        prosjek_cz = (round(sum(susjedi_cz) / len(susjedi_cz), 6)
                      if susjedi_cz else None)
        print("korjen", k, "jacina_trampolina", jaki.get(k, 0.0),
              "t1", z["t1"], "t2", z["t2"],
              "frekvencija", z["frekvencija"],
              "readout", z["readout"],
              "cz_susjeda", len(susjedi_cz),
              "cz_prosjek", prosjek_cz)
    # najjaci danas po t2 i readout
    rang_t2 = sorted(kubiti.items(),
                     key=lambda x: -(x[1]["t2"] or 0))[:10]
    print("NAJVECI T2 DANAS")
    for k, z in rang_t2:
        print("kubit", k, "t2", z["t2"], "t1", z["t1"],
              "readout", z["readout"], "jacina", jaki.get(k, 0.0))
    rang_readout = sorted(kubiti.items(),
                          key=lambda x: (x[1]["readout"] or 1))[:10]
    print("NAJMANJI READOUT DANAS")
    for k, z in rang_readout:
        print("kubit", k, "readout", z["readout"],
              "t2", z["t2"], "jacina", jaki.get(k, 0.0))
    # slabi prsten sloj 11 i kubit 131 danas
    print("SLOJ 11 I 131 DANAS")
    for k in [23, 27, 31, 35, 41, 123, 127, 131, 135]:
        z = kubiti[k]
        print("kubit", k, "t1", z["t1"], "t2", z["t2"],
              "readout", z["readout"], "jacina", jaki.get(k, 0.0))
    zapis = {
        "qp": 1,
        "seed": SEED,
        "cip": CIP,
        "kalibracija_vrijeme": str(svojstva.last_update_date),
        "kubiti": {str(k): v for k, v in sorted(kubiti.items())},
        "cz_greska": {f"{a}-{b}": g for (a, b), g in sorted(cz.items())
                      if a < b},
    }
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("kalibracija_svjeza.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno kalibracija_svjeza.json sha256", zapis["sha256"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()