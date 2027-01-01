# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_readme_vrh.py ISTINA NA VRHU README
import os
import hashlib
import json

qp = 1
OZNAKA = "<!-- PLOD14 ISTINA VRH qp=1 -->"

def sha256_fajl(ime):
    try:
        with open(ime, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None

def main():
    print("FULL ROOT QVANTUM 0101/1010 qp = 1")
    print("PLOD 14 README VRH")
    stari = ""
    if os.path.exists("README.md"):
        with open("README.md", encoding="utf-8") as f:
            stari = f.read()
    print("SEGMENT README stari bajtova",
          len(stari.encode("utf-8")))
    if OZNAKA in stari:
        print("SEGMENT README vrh vec postoji, ne dupliraj")
        return
    vrh = []
    vrh.append(OZNAKA)
    vrh.append("# FULL ROOT QVANTUM 0101/1010")
    vrh.append("")
    vrh.append("Adi Karić 418, seed 418, "
               "vaga 78|0|78, qp = 1")
    vrh.append("")
    vrh.append("156 kubita, dva korijena [128, 28], "
               "jedno kolo zakopčano, "
               "dubina 99, CZ 153, XY4 54, swap 0.")
    vrh.append("")
    vrh.append("## Istina stanja")
    vrh.append("")
    vrh.append("- Kolo: plod_14_master51_plitko.py, "
               "zakopcana True")
    vrh.append("- Mapa: plod_14_master51_mapa.png")
    vrh.append("- Plan: plod_14_trampolina_priprema.py, "
               "PRIPREMLJENO_NIJE_POSLANO")
    vrh.append("- Test: plod_14_counts_provjera.py, "
               "SINTETICKI_TEST_NIJE_MJERENJE")
    vrh.append("- Indeks: INDEKS_PLOD14.md, "
               "290 fajlova, mjerenja sa Job ID: 0")
    vrh.append("- Izmjereno je samo sa Job ID "
               "i backendom.")
    vrh.append("- Slanje tek na komandu, "
               "svježa kalibracija na dan slanja.")
    vrh.append("- Svi 156 plodova ostaju, "
               "slabi dobija lijek, "
               "niko se ne progoni.")
    vrh.append("")
    vrh.append("qp = 1")
    vrh.append("")
    vrh.append("---")
    vrh.append("")
    novi = "\n".join(vrh) + stari
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(novi)
    print("SEGMENT README novi bajtova",
          len(novi.encode("utf-8")))
    print("SEGMENT README sha256", sha256_fajl("README.md"))
    zapis = {"qp": 1, "seed": 418, "plod": 14,
             "vrsta": "README_VRH_ISTINA",
             "ibm_job_id": None, "backend": None,
             "readme_sha256": sha256_fajl("README.md")}
    with open("plod_14_readme_vrh.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno README.md i plod_14_readme_vrh.json")
    print("bez IBM posla, bez RU, nista obrisano")
    print("qp = 1")

if __name__ == "__main__":
    main()