# zavrsna_svi.py qp=1
# provjera svih json, sha256 i qp=1
import json
import hashlib
import glob
import os

def provjeri_sha(zapis):
    if "sha256" not in zapis:
        return "nema sha256"
    kopija = dict(zapis)
    sacuvani = kopija.pop("sha256")
    tekst = json.dumps(kopija, ensure_ascii=False, sort_keys=True)
    racun = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    if racun == sacuvani:
        return "sha256 OK"
    return "sha256 NE VALJA"

def main():
    print("ZAVRSNA SVI qp=1")
    fajlovi = sorted(glob.glob("*.json"))
    print("json fajlova", len(fajlovi))
    ok = 0
    bez_sha = []
    losi = []
    bez_qp = []
    rezultati = []
    for ime in fajlovi:
        if ime == "zavrsna_svi.json":
            continue
        try:
            with open(ime, encoding="utf-8") as f:
                zapis = json.load(f)
        except Exception as greska:
            print(ime, "NE CITA SE", greska)
            losi.append(ime)
            continue
        if not isinstance(zapis, dict):
            print(ime, "nije rjecnik, preskacem sha")
            bez_sha.append(ime)
            continue
        sha = provjeri_sha(zapis)
        qp = zapis.get("qp", "nema")
        print(ime, sha, "qp", qp,
              "velicina", os.path.getsize(ime))
        rezultati.append({"ime": ime, "sha": sha,
                          "qp": str(qp)})
        if sha == "sha256 OK":
            ok += 1
        elif sha == "nema sha256":
            bez_sha.append(ime)
        else:
            losi.append(ime)
        if qp != 1:
            bez_qp.append(ime)
    print("sha256 OK", ok)
    print("bez sha256", len(bez_sha), bez_sha)
    print("sha256 ne valja", len(losi), losi)
    print("qp nije 1", len(bez_qp), bez_qp)
    print("py fajlova", len(glob.glob("*.py")))
    zapis = {"qp": 1, "json_fajlova": len(fajlovi),
             "sha256_ok": ok, "bez_sha": bez_sha,
             "losi": losi, "bez_qp": bez_qp,
             "rezultati": rezultati,
             "fali_jos": []}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("zavrsna_svi.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno zavrsna_svi.json sha256", zapis["sha256"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()