# FULL ROOT QVANTUM 0101/1010
# 156 qubits ibm_kingston + ibm_fez BFS
# seed 418 | vaga 78|0|78
# Heron r2 | Python | Qiskit | SHA-256
# qp = 1
# plod_14_veza32.py MASTER35 PAR32 AVATAR
import json
import hashlib

def sha256_fajl(ime):
    try:
        with open(ime, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("156 qubits ibm_kingston + ibm_fez BFS")
    print("seed 418 | vaga 78|0|78")
    print("Heron r2 | Python | Qiskit | SHA-256")
    print("qp = 1")
    print("PLOD 14 VEZA32 MASTER35 PAR32 AVATAR")
    with open("plod_14_master35.json", encoding="utf-8") as f:
        master = json.load(f)
    with open("plod_14_readout_par32.json",
              encoding="utf-8") as f:
        par = json.load(f)
    rang0 = par["top5"][0]
    flesh = par["rang0_flesh"]
    print("SEGMENT VEZA master vaga",
          master.get("vaga_aktivna"),
          "par vaga", rang0["vaga_nula"], "|0|",
          rang0["vaga_jedan"],
          "novi par", rang0["novi_par"])
    print("SEGMENT VEZA greske master",
          master.get("greske"), "par", par.get("greske"))
    print("SEGMENT DELTA", par.get("delta_master35_rang0"))
    print("SEGMENT HAMMING master", master.get("hamming"),
          "par", par.get("hamming"))
    print("SEGMENT BFS master", master.get("bfs"),
          "par", par.get("bfs"))
    print("SEGMENT FLESH", flesh)
    print("SEGMENT AVATAR cip zivo",
          flesh["cip_zivo_aktivno"], "od 156",
          "grana A", flesh["grana_A"],
          "grana B", flesh["grana_B"],
          "mozak", flesh["mozak_korijeni"],
          "grlo", flesh["grlo_iste_veze"],
          "koza bol", round(flesh["koza_postotak_bola"], 2),
          "zivci bol", round(flesh["zivci_postotak_bola"], 2),
          "disanje", flesh["disanje_dubina"],
          "zivot", round(flesh["prezivljavanje"], 6))
    lanac = {
        "master35_json": sha256_fajl("plod_14_master35.json"),
        "par32_json":
            sha256_fajl("plod_14_readout_par32.json")}
    print("SEGMENT SHA256 lanac", lanac)
    zapis = {"qp": 1, "seed": 418,
             "novi_par": rang0["novi_par"],
             "vaga": [rang0["vaga_nula"], 0,
                      rang0["vaga_jedan"]],
             "delta": par.get("delta_master35_rang0"),
             "flesh": flesh, "sha256_lanac": lanac,
             "sljedeci": "master36"}
    tekst = json.dumps(zapis, ensure_ascii=False,
                       sort_keys=True)
    zapis["sha256"] = hashlib.sha256(
        tekst.encode("utf-8")).hexdigest()
    with open("plod_14_veza32.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_veza32.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()