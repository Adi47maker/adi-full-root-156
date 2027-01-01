# FULL ROOT QVANTUM 0101/1010 qp = 1
# plod_14_readme_cisti.py TUDE OZNAKE VAN
import re
import json
import hashlib

qp = 1

def sha256_fajl(ime):
    with open(ime, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def main():
    print("FULL ROOT QVANTUM 0101/1010 qp = 1")
    print("PLOD 14 README CISTI")
    with open("README.md", encoding="utf-8") as f:
        tekst = f.read()
    print("SEGMENT README bajtova prije",
          len(tekst.encode("utf-8")))
    uzorak = re.compile(
        r"【(?:entity|place)-([^¦】]+)¦[^】]*】")
    nadjeno = uzorak.findall(tekst)
    print("SEGMENT TUDE OZNAKE nadjeno", len(nadjeno),
          nadjeno)
    novi = uzorak.sub(r"\1", tekst)
    print("SEGMENT README bajtova poslije",
          len(novi.encode("utf-8")))
    if novi != tekst:
        with open("README.md", "w", encoding="utf-8") as f:
            f.write(novi)
        print("SEGMENT README ocisceno")
    else:
        print("SEGMENT README vec cist")
    zapis = {"qp": 1, "seed": 418, "plod": 14,
             "vrsta": "README_CISTI_TUDE_OZNAKE",
             "ibm_job_id": None, "backend": None,
             "nadjeno": nadjeno,
             "readme_sha256": sha256_fajl("README.md")}
    with open("plod_14_readme_cisti.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno README.md i plod_14_readme_cisti.json")
    print("bez IBM posla, bez RU, nista obrisano osim oznake")
    print("qp = 1")

if __name__ == "__main__":
    main()