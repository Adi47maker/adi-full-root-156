# bozoni_sile.py qp=1
# bozoni nosioci sila, cetiri sile, domet
import json
import hashlib

BOZONI = [
    ("foton", "elektromagnetna", 0, 0, "beskonacan",
     "svjetlost, veze elektrona i jezgra, hemija"),
    ("gluon", "jaka", 0, 0, "oko 1 fm u jezgru",
     "drzi kvarkove, 8 vrsta, boja naboj"),
    ("W plus", "slaba", 1, 80377, "oko 0.001 fm",
     "beta raspad, d postaje u"),
    ("W minus", "slaba", -1, 80377, "oko 0.001 fm",
     "beta raspad suprotno"),
    ("Z", "slaba", 0, 91188, "oko 0.001 fm",
     "slaba bez promjene naboja"),
    ("Higgs", "masa", 0, 125250, "raspada odmah",
     "polje daje masu cestica"),
    ("graviton pretpostavljen", "gravitacija", 0, 0, "beskonacan",
     "nije nadjen, opsta relativnost opisuje"),
]

SILE = [
    ("jaka", 1.0, "drzi jezgro protiv odbijanja protona"),
    ("elektromagnetna", 1 / 137, "atomi, molekule, svjetlost"),
    ("slaba", 1e-6, "raspad, Sunce gori polako"),
    ("gravitacija", 1e-38, "planete, zvijezde, galaksije"),
]

def main():
    print("BOZONI SILE qp=1")
    print("bozona", len(BOZONI))
    rezultati = {}
    for ime, sila, naboj, masa, domet, uloga in BOZONI:
        print(ime, "sila", sila, "naboj", naboj,
              "masa MeV", masa, "domet", domet, uloga)
        rezultati[ime] = {"sila": sila, "naboj": naboj,
                          "masa_mev": masa, "domet": domet,
                          "uloga": uloga}
    print("CETIRI SILE JACINA")
    for ime, jacina, uloga in SILE:
        print("sila", ime, "relativna jacina", jacina, uloga)
    print("ZASTO JEZGRO DRZI")
    print("protoni se odbijaju elektromagnetno")
    print("gluon jaka sila jaca na maloj udaljenosti")
    print("izvan jezgra jaka brzo nestaje, domet oko 1 fm")
    print("ZASTO SUNCE GORI POLAKO")
    print("proton mora postati neutron kroz W bozon")
    print("slaba sila spora, vodik traje milijarde godina")
    print("MASA")
    print("Higgs polje, top kvark najvise osjeca, 172760 MeV")
    print("foton i gluon masa 0, idu brzinom svjetlosti")
    print("proton masa 938 MeV, kvarkovi samo oko 9 MeV")
    print("ostatak mase je energija gluona, E mc2")
    udio = 9 / 938 * 100
    print("udio kvarkova u masi protona posto", round(udio, 2))
    zapis = {"qp": 1, "bozoni": rezultati,
             "sile": [{"ime": i, "jacina": j, "uloga": u}
                      for i, j, u in SILE],
             "udio_kvarkova_proton_posto": round(udio, 2),
             "fali_jos": ["stanja svih 118",
                          "lanci raspada U-238 do Pb-206",
                          "masa defekt E mc2 racun",
                          "standardni model cijela tabela"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("bozoni_sile.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno bozoni_sile.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()