# entropija.py qp=1
# entropija S k log W, strelica vremena
import json
import hashlib
import math
from math import comb

KB = 1.380649e-23

def entropija(W):
    return KB * math.log(W)

def main():
    print("ENTROPIJA qp=1")
    print("S = k log W, W broj mikroskopskih nacina")
    print("k Boltzmann J/K", KB)
    print("NOVCICI, glava 0 pismo 1, kao kubiti mjerenje")
    rezultati = []
    for n in [2, 4, 10, 20, 100, 156]:
        ukupno = 2 ** n
        pola = n // 2
        nacina_pola = comb(n, pola)
        udio_pola = nacina_pola / ukupno
        print("n", n, "ukupno stanja 2 na n", ukupno,
              "nacina pola pola", nacina_pola,
              "udio pola", round(udio_pola, 4),
              "S ukupno / k", round(n * math.log(2), 2))
        rezultati.append({"n": n, "ukupno": str(ukupno),
                          "nacina_pola": str(nacina_pola),
                          "udio_pola": udio_pola})
    print("156 novcica 78 i 78 nacina", comb(156, 78))
    print("udio 78 78", comb(156, 78) / 2 ** 156)
    print("sve nule samo 1 nacin, udio", 1 / 2 ** 156)
    print("zato vaga 78 78 najvjerovatnija, kraj najrjedji")
    print("GAS U KUTIJI")
    for cestica in [10, 100, 1000]:
        vjerovatnoca_sve_lijevo = (0.5) ** cestica
        print("cestica", cestica,
              "sve lijevo vjerovatnoca", vjerovatnoca_sve_lijevo)
    print("gas se siri sam, ne skuplja se sam")
    print("TOPLOTA")
    print("toplota ide toplo u hladno, ne obrnuto sama")
    print("led u vodi se topi, voda se ne ledi sama topla")
    print("motor ne moze svu toplotu u rad, Carnot granica")
    for toplo, hladno in [(600, 300), (1000, 300), (373, 273)]:
        efikasnost = 1 - hladno / toplo
        print("toplo K", toplo, "hladno K", hladno,
              "Carnot najvise", round(efikasnost, 4))
    print("ZIVOT I ENTROPIJA")
    print("celija red iznutra, nered izbacuje vani")
    print("Sunce daje nisku entropiju svjetlost")
    print("Zemlja vraca visoku entropiju toplotu u svemir")
    print("zivot ne krsi drugi zakon, placa racun vani")
    print("STRELICA VREMENA")
    print("zakoni cestica rade naprijed i nazad")
    print("ali pocetak svemira niska entropija")
    print("od tada nered raste, to je smjer vremena")
    print("sjecamo se proslog, ne buduceg")
    print("crna rupa entropija na horizontu, povrsina")
    print("kraj svemira toplotna smrt okvirno, sve isto")
    zapis = {"qp": 1, "novcici": rezultati,
             "udio_78_78": comb(156, 78) / 2 ** 156,
             "fali_jos": []}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("entropija.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno entropija.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("imenovani segmenti zavrseni lokalno")
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()