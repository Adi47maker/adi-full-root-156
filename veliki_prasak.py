# veliki_prasak.py qp=1
# vremenska linija od Planckovog vremena do danas
import json
import hashlib
import math

GODINA = 365.25 * 24 * 3600
STAROST = 13.787e9 * GODINA

# ime, sekunde od pocetka, temperatura K okvirno, opis
DOGADJAJI = [
    ("Planckovo vrijeme", 5.391247e-44, 1.416784e32,
     "gravitacija i kvanti zajedno, ne znamo prije"),
    ("inflacija pocetak", 1e-36, 1e28,
     "svemir se siri brze od svjetlosti"),
    ("inflacija kraj", 1e-32, 1e27,
     "energija prelazi u cestice"),
    ("kvark gluon plazma", 1e-12, 1e15,
     "kvarkovi slobodni, elektroslaba sila se dijeli"),
    ("protoni i neutroni", 1e-6, 1e13,
     "kvarkovi se zatvaraju u protone i neutrone"),
    ("neutrini se odvajaju", 1, 1e10,
     "slaba sila prestaje drzati neutrine"),
    ("elektroni i pozitroni anihiliraju", 10, 5e9,
     "ostaje visak elektrona, materija pobjedjuje"),
    ("prva jezgra H He Li", 180, 1e9,
     "nukleosinteza, 75 posto H 25 posto He masa"),
    ("atomi nastaju CMB", 380000 * GODINA, 3000,
     "elektroni se vezu, svjetlost slobodna"),
    ("tamno doba", 10e6 * GODINA, 60,
     "nema zvijezda, samo gas hladi se"),
    ("prve zvijezde", 200e6 * GODINA, 20,
     "velike zvijezde, prvi tezi elementi"),
    ("prve galaksije", 400e6 * GODINA, 15,
     "galaksije se spajaju i rastu"),
    ("Mlijecni put disk", 8e9 * GODINA, 5,
     "nasa galaksija dobija oblik"),
    ("Sunce i Zemlja", 9.23e9 * GODINA, 3,
     "prije 4.6 milijardi godina"),
    ("zivot na Zemlji", 9.9e9 * GODINA, 3,
     "prije oko 3.8 milijardi godina"),
    ("kisik u atmosferi", 11.4e9 * GODINA, 3,
     "prije 2.4 milijarde godina, fotosinteza"),
    ("slozeni zivot", 13.2e9 * GODINA, 2.8,
     "prije 541 milion godina, kambrij"),
    ("dinosaurusi izumiru", 13.721e9 * GODINA, 2.73,
     "prije 66 miliona godina, asteroid"),
    ("covjek Homo sapiens", STAROST - 300000 * GODINA, 2.725,
     "prije 300000 godina"),
    ("danas", STAROST, 2.725,
     "13.787 milijardi godina, tamna energija ubrzava"),
]

def main():
    print("VELIKI PRASAK qp=1")
    print("dogadjaja", len(DOGADJAJI))
    print("starost svemira sekunde", STAROST)
    rezultati = []
    for ime, sekunde, temperatura, opis in DOGADJAJI:
        log = math.log10(sekunde)
        udio = sekunde / STAROST * 100
        print(ime, "sekunde", sekunde, "log10", round(log, 2),
              "udio starosti posto", udio,
              "temperatura K", temperatura, opis)
        rezultati.append({"ime": ime, "sekunde": sekunde,
                          "log10": log, "udio_posto": udio,
                          "temperatura_k": temperatura,
                          "opis": opis})
    print("prva jezgra u 180 sekundi, atomi tek 380000 godina")
    print("razlog atomi cekaju hladjenje na 3000 K")
    print("covjek udio starosti posto",
          (STAROST - 300000 * GODINA) / STAROST * 100)
    print("covjekovo vrijeme prema svemiru posto",
          300000 / 13.787e9 * 100)
    zapis = {"qp": 1, "starost_sekunde": STAROST,
             "dogadjaji": rezultati,
             "fali_jos": ["stanja svih 118",
                          "skala pritiska i gustine",
                          "zivot zvijezde od oblaka do ostatka",
                          "zivot Zemlje geoloska skala"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("veliki_prasak.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno veliki_prasak.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()