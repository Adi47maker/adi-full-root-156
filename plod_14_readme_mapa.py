# FULL ROOT QVANTUM 0101/1010 qp = 1
# plod_14_readme_mapa.py MAPA U VRH README
import os
import json
import hashlib

qp = 1
SLIKA = "plod_14_master51_mapa.png"
RED = "![FULL ROOT mapa stabla 156](" + SLIKA + ")"

def sha256_fajl(ime):
    with open(ime, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def main():
    print("FULL ROOT QVANTUM 0101/1010 qp = 1")
    print("PLOD 14 README MAPA")
    if not os.path.exists(SLIKA):
        print("SEGMENT GRESKA nema slike", SLIKA)
        return
    with open("README.md", encoding="utf-8") as f:
        tekst = f.read()
    print("SEGMENT README bajtova prije",
          len(tekst.encode("utf-8")))
    if RED in tekst:
        print("SEGMENT MAPA vec u README, ne dupliraj")
        return
    oznaka = "Adi Karić 418, seed 418, vaga 78|0|78, qp = 1"
    if oznaka in tekst:
        tekst = tekst.replace(
            oznaka, oznaka + "\n\n" + RED, 1)
    else:
        tekst = RED + "\n\n" + tekst
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(tekst)
    print("SEGMENT README bajtova poslije",
          len(tekst.encode("utf-8")))
    print("SEGMENT MAPA", SLIKA, sha256_fajl(SLIKA))
    zapis = {"qp": 1, "seed": 418, "plod": 14,
             "vrsta": "README_MAPA_VIDLJIVOST",
             "ibm_job_id": None, "backend": None,
             "slika": SLIKA,
             "slika_sha256": sha256_fajl(SLIKA),
             "readme_sha256": sha256_fajl("README.md")}
    with open("plod_14_readme_mapa.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno README.md i plod_14_readme_mapa.json")
    print("bez IBM posla, bez RU, nista obrisano")
    print("qp = 1")

if __name__ == "__main__":
    main()