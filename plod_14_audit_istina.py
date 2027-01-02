# FULL ROOT QVANTUM 0101/1010 qp = 1
# plod_14_audit_istina.py MJERA BEZ MIJENJANJA
import re
import json
import hashlib

qp = 1
FAJLOVI = [
    "plod_14_master50_jedno_kolo.py",
    "plod_14_master51_plitko.py",
    "plod_14_trampolina_priprema.py",
    "plod_14_counts_provjera.py",
    "plod_14_indeks_priprema.py",
    "README.md",
    "INDEKS_PLOD14.md"]
VELIKO = chr(81) + chr(80)
POGRESNA = "RAZRAD" + chr(65)
PROVJERE = {
    "veliko_kljuc": re.compile(r"\b" + VELIKO + r"\b"),
    "pogresna_komanda": re.compile(r"\b" + POGRESNA + r"\b"),
    "tudji_modul": re.compile("network" + chr(120)),
    "parnost_mod": re.compile(r"q\s*%\s*2"),
    "qp_malo": re.compile(r"\bqp\b"),
    "komanda_tocna": re.compile(r"\bRAZRADI\b")}

def sha256_fajl(ime):
    try:
        with open(ime, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None

def main():
    print("FULL ROOT QVANTUM 0101/1010 qp = 1")
    print("PLOD 14 AUDIT ISTINA")
    greske = []
    izvjestaj = []
    for ime in FAJLOVI:
        try:
            with open(ime, encoding="utf-8") as f:
                tekst = f.read()
        except FileNotFoundError:
            print("SEGMENT FAJL nema", ime)
            greske.append("nema " + ime)
            continue
        broj = {k: len(p.findall(tekst))
                for k, p in PROVJERE.items()}
        print("SEGMENT FAJL", ime, broj)
        izvjestaj.append({"fajl": ime, "broj": broj,
                          "sha256": sha256_fajl(ime)})
        for lose in ["veliko_kljuc", "pogresna_komanda",
                     "tudji_modul", "parnost_mod"]:
            if broj[lose] > 0:
                greske.append(ime + " ima " + lose +
                              " " + str(broj[lose]))
    cisto = len(greske) == 0
    print("SEGMENT AUDIT cisto", cisto, "greske", greske)
    zapis = {"qp": 1, "seed": 418, "plod": 14,
             "vrsta": "AUDIT_ISTINA_BEZ_MIJENJANJA",
             "ibm_job_id": None, "backend": None,
             "izvjestaj": izvjestaj, "cisto": cisto,
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False,
                       sort_keys=True)
    zapis["sha256"] = hashlib.sha256(
        tekst.encode("utf-8")).hexdigest()
    with open("plod_14_audit_istina.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_audit_istina.json")
    print("bez IBM posla, bez RU, nista mijenjano")
    print("qp = 1")

if __name__ == "__main__":
    main()