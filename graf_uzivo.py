# graf_uzivo.py qp=1
# samo citanje coupling grafa, bez posla bez RU
import json
import hashlib
from collections import Counter

BACKENDI = ["ibm_kingston", "ibm_fez"]

def main():
    print("GRAF UZIVO qp=1")
    print("samo citanje, posao se NE salje, RU se NE trosi")
    from qiskit_ibm_runtime import QiskitRuntimeService
    service = QiskitRuntimeService()
    print("spojen na sacuvani nalog, token nije trazen")
    rezultati = []
    for ime in BACKENDI:
        print("BACKEND", ime)
        backend = service.backend(ime)
        print("backend.name", backend.name)
        print("num_qubits", backend.num_qubits)
        edges = [list(e) for e in backend.coupling_map.get_edges()]
        print("edges usmjerenih", len(edges))
        neusmjereni = sorted({tuple(sorted(e)) for e in edges})
        print("edges neusmjerenih", len(neusmjereni))
        print("prvih 10", neusmjereni[:10])
        stepeni = Counter()
        for a, b in neusmjereni:
            stepeni[a] += 1
            stepeni[b] += 1
        svi = set(range(backend.num_qubits))
        izolovani = sorted(svi - set(stepeni.keys()))
        print("qubita sa vezom", len(stepeni))
        print("izolovani", izolovani)
        print("najveci stepen", max(stepeni.values()))
        print("najmanji stepen", min(stepeni.values()))
        print("stepen raspodjela",
              dict(sorted(Counter(stepeni.values()).items())))
        assert backend.num_qubits == 156
        assert not izolovani
        rezultati.append({
            "backend": ime,
            "num_qubits": backend.num_qubits,
            "edges_usmjerenih": len(edges),
            "edges_neusmjerenih": len(neusmjereni),
            "edges": [list(e) for e in neusmjereni],
            "izolovani": izolovani,
            "najveci_stepen": max(stepeni.values()),
            "najmanji_stepen": min(stepeni.values()),
        })
    zapis = {"qp": 1, "backendi": rezultati,
             "posao_poslan": False, "ru_potrosen": 0,
             "fali_jos": ["ugovor susjedi na pravi graf",
                          "USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("graf_uzivo.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno graf_uzivo.json sha256", zapis["sha256"])
    print("posao_poslan False, ru_potrosen 0")
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()