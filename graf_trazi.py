# graf_trazi.py qp=1
# trazi coupling graf u lokalnim fajlovima, bez IBM bez RU
import json
import hashlib
import glob
import os

RIJECI = ["coupling_map", "coupling", "edges",
          "susjedi", "kingston", "fez", "heron"]

GRANICA_BAJTA = 20 * 1024 * 1024

def main():
    print("GRAF TRAZI qp=1")
    fajlovi = sorted(glob.glob("*.py") + glob.glob("*.json"))
    fajlovi = [f for f in fajlovi
               if f not in ("graf_trazi.py", "graf_trazi.json")]
    print("fajlova za pretragu", len(fajlovi))
    print("rijeci", RIJECI)
    rezultati = []
    preskoceno = []
    for ime in fajlovi:
        velicina = os.path.getsize(ime)
        if velicina > GRANICA_BAJTA:
            preskoceno.append(ime)
            continue
        try:
            with open(ime, encoding="utf-8",
                      errors="ignore") as f:
                tekst = f.read().lower()
        except Exception as greska:
            print("ne cita se", ime, greska)
            continue
        brojanje = {}
        for rijec in RIJECI:
            broj = tekst.count(rijec)
            if broj > 0:
                brojanje[rijec] = broj
        if brojanje:
            rezultati.append({"ime": ime,
                              "velicina": velicina,
                              "brojanje": brojanje})
    rezultati.sort(
        key=lambda x: -x["brojanje"].get("coupling_map", 0)
        - x["brojanje"].get("coupling", 0))
    print("fajlova sa pogotkom", len(rezultati))
    print("preskoceno preveliko", len(preskoceno), preskoceno)
    print("PRVIH 30 PO COUPLING")
    for zapis_fajla in rezultati[:30]:
        print(zapis_fajla["ime"],
              "velicina", zapis_fajla["velicina"],
              zapis_fajla["brojanje"])
    sa_mapom = [r["ime"] for r in rezultati
                if "coupling_map" in r["brojanje"]]
    print("fajlova sa coupling_map", len(sa_mapom))
    print(sa_mapom[:20])
    zapis = {"qp": 1, "fajlova": len(fajlovi),
             "sa_pogotkom": len(rezultati),
             "preskoceno": preskoceno,
             "prvih_30": rezultati[:30],
             "sa_coupling_map": sa_mapom,
             "fali_jos": ["izvuci pravi graf iz najboljeg fajla",
                          "USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("graf_trazi.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno graf_trazi.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()