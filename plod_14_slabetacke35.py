# plod_14_slabetacke35.py qp=1
# FULL ROOT SLABE TACKE HAMMING SVI SEGMENTI MASTER34 PAR31
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import itertools
from plod_14_lokalni_dokaz2 import dozvoljeni_kolo
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze
from plod_14_master4 import ZABRANJENE
from plod_14_tezinsko_stablo import KORIJENI
import copy

def hamming(a, b):
    return sum(1 for x, y in zip(a, b) if x != y)

def main():
    print("FULL ROOT SLABE TACKE HAMMING SVI SEGMENTI")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 SLABETACKE35 qp=1")
    with open("plod_14_master34.json", encoding="utf-8") as f:
        master = json.load(f)
    with open("plod_14_readout_par31.json",
              encoding="utf-8") as f:
        par = json.load(f)
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska = plod["maska"]
    iste = plod["iste_veze"]
    rang0 = par["top5"][0]
    izbaceni = rang0["izbaceni"]
    aktivni = [v for v in range(156) if v not in izbaceni]
    bitovi = "".join(str(maska[v]) for v in aktivni)
    ogledalo = "".join("1" if b == "0" else "0"
                       for b in bitovi)
    print("SEGMENT HAMMING kubita", len(aktivni),
          "tezina jedinica", bitovi.count("1"),
          "nula", bitovi.count("0"),
          "udaljenost do ogledala",
          hamming(bitovi, ogledalo))
    with open("kalibracija_ibm_kingston.json",
              encoding="utf-8") as f:
        kalibracija = json.load(f)
    cz_mapa = {}
    for kljuc, vrijednost in kalibracija["cz_greska"].items():
        a, b = [int(x) for x in str(kljuc).split("-")]
        cz_mapa[(a, b)] = vrijednost
        cz_mapa[(b, a)] = vrijednost
    readout = {}
    for kljuc, vrijednost in kalibracija["kubiti"].items():
        if isinstance(vrijednost.get("readout"), (int, float)):
            readout[int(kljuc)] = vrijednost["readout"]
    with open("graf_uzivo.json", encoding="utf-8") as f:
        graf = json.load(f)
    edges = [(e[0], e[1])
             for e in graf["backendi"][0]["edges"]]
    iste_skup = set()
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, set(izbaceni), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    grane = grane_od_veza(veze_kolo, kubiti_svi)
    for ime in ["A", "B", "PUNO"]:
        dozvoljeni = sorted(
            dozvoljeni_kolo(ime, maska, grane))
        udaljenosti = [hamming(a, b) for a, b in
                       itertools.combinations(dozvoljeni, 2)]
        print("SEGMENT HAMMING KOLO", ime,
              "dozvoljenih izlaza", len(dozvoljeni),
              "duzina", len(dozvoljeni[0]) if dozvoljeni else 0,
              "najmanja udaljenost",
              min(udaljenosti) if udaljenosti else None,
              "najveca udaljenost",
              max(udaljenosti) if udaljenosti else None)
    detalj = {k["kolo"]: k
              for k in par["rang0_detalj_ab_puno"]}
    for ime in ["A", "B", "PUNO"]:
        k = detalj[ime]
        print("SEGMENT SLABA GRANA", ime,
              "kubita", k["kubita"], "cz", k["cz"],
              "dubina", k["dubina"],
              "suma cz", round(k["suma_cz"], 6),
              "suma readout", round(k["suma_readout"], 6),
              "suma ukupno", round(k["suma_ukupno"], 6),
              "prezivljavanje",
              round(k["prezivljavanje"], 6),
              "najgore cz veze", k["najgore_cz_veze"])
    slabi = sorted(
        aktivni, key=lambda v: readout.get(v, 0.0),
        reverse=True)[:15]
    sigurni0 = set(par["sigurni_bit0"])
    sigurni1 = set(par["sigurni_bit1"])
    for v in slabi:
        grana = "A" if v in grane[0] else "B"
        siguran = v in sigurni0 or v in sigurni1
        print("SEGMENT SLABA TACKA kubit", v,
              "bit", maska[v], "grana", grana,
              "readout", round(readout.get(v, 0.0), 6),
              "siguran za par", siguran,
              "korijen", v in KORIJENI)
    flesh = par["rang0_flesh"]
    print("SEGMENT FLESH KOZA postotak bola",
          round(flesh["koza_postotak_bola"], 2),
          "ZIVCI postotak bola",
          round(flesh["zivci_postotak_bola"], 2),
          "GRANE A", flesh["grana_A"],
          "B", flesh["grana_B"],
          "DISANJE", flesh["disanje_dubina"],
          "ZIVOT", round(flesh["prezivljavanje"], 6))
    nadogradnja = [
        "A grana slabija: pratiti dubinu 78 i skok 18",
        "koza readout bol prvo, zivci cz drugo",
        "slab kubit se mijenja samo sigurnim parom 0 1",
        "grlo i korijeni se ne diraju",
        "Hamming ogledalo cuva vagu 44 44",
        "jedan okrenut bit mora biti vidljiva greska",
    ]
    for red in nadogradnja:
        print("SEGMENT NADOGRADNJA", red)
    zapis = {"qp": 1,
             "hamming_tezina": bitovi.count("1"),
             "hamming_udaljenost_ogledalo":
                 hamming(bitovi, ogledalo),
             "slabi_aktivni": slabi,
             "nadogradnja": nadogradnja,
             "rang0_par": rang0["novi_par"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(
        tekst.encode("utf-8")).hexdigest()
    with open("plod_14_slabetacke35.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_slabetacke35.json sha256",
          zapis["sha256"])
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()