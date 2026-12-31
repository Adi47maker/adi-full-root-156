# evolucija_covjeka.py qp=1
# linija covjeka, mozak alat vatra jezik
import json
import hashlib

# ime, miliona godina unazad, mozak cm3 okvirno, opis
LINIJA = [
    ("zajednicki predak covjek cimpanza", 6.5, 350,
     "linije se dijele, cimpanza nije predak nego rodjak"),
    ("Sahelanthropus", 7.0, 360,
     "mozda uspravan hod, lobanja pokazuje"),
    ("Ardipithecus", 4.4, 325,
     "hoda i penje se, suma"),
    ("Australopithecus afarensis Lucy", 3.2, 450,
     "hod na dvije noge, mozak jos mali"),
    ("Australopithecus africanus", 2.8, 460,
     "juzna Afrika"),
    ("Homo habilis", 2.3, 650,
     "kameni alat Oldowan"),
    ("Homo erectus", 1.9, 950,
     "izlazi iz Afrike, vatra kasnije, tijelo kao nase"),
    ("Homo heidelbergensis", 0.7, 1250,
     "zajednicki predak sapiens neandertalac okvirno"),
    ("neandertalac", 0.4, 1450,
     "Evropa Azija, alat, ukop, izumire prije 40000"),
    ("Homo sapiens", 0.3, 1350,
     "Afrika, jezik, simboli, umjetnost"),
    ("izlazak iz Afrike", 0.06, 1350,
     "siri se svijetom, mijesa sa neandertalcem malo"),
    ("poljoprivreda", 0.012, 1350,
     "sela gradovi pismo kasnije"),
    ("danas", 0.0, 1350,
     "8 milijardi, alat do kvantnog racunara"),
]

def main():
    print("EVOLUCIJA COVJEKA qp=1")
    print("tacaka", len(LINIJA))
    rezultati = []
    for ime, unazad, mozak, opis in LINIJA:
        print(ime, "miliona godina unazad", unazad,
              "mozak cm3", mozak, opis)
        rezultati.append({"ime": ime,
                          "miliona_godina_unazad": unazad,
                          "mozak_cm3": mozak, "opis": opis})
    print("HOD PRIJE MOZGA")
    print("Lucy hoda 3.2 miliona, mozak 450")
    print("sapiens mozak 1350, puta veci",
          round(1350 / 450, 2))
    print("cimpanza mozak oko 400, DNK razlika oko 1.2 posto")
    print("neandertalac DNK u ljudima izvan Afrike 1 do 2 posto")
    print("ALAT I VATRA")
    print("kameni alat 3.3 miliona godina Lomekwi okvirno")
    print("vatra kontrolisana oko 1 milion godina okvirno")
    print("kuhanje mekana hrana, crijeva kraca, mozak raste")
    print("JEZIK I SIMBOL")
    print("pecinska umjetnost 45000 godina i starije")
    print("pismo oko 5400 godina Sumer")
    print("od pisma do danas udio covjeka posto",
          round(5400 / 300000 * 100, 2))
    zapis = {"qp": 1, "linija": rezultati,
             "fali_jos": ["stanja svih 118",
                          "relativnost E mc2 gama racun",
                          "kvantno racunanje kubit kapije",
                          "DNK kod i proteini"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("evolucija_covjeka.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno evolucija_covjeka.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()