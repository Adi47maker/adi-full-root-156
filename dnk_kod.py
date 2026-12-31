# dnk_kod.py qp=1
# DNK 4 slova, 64 kodona, 20 aminokiselina
import json
import hashlib
from itertools import product

# kodon RNK U umjesto T, aminokiselina
KOD = {
    "UUU": "Phe", "UUC": "Phe", "UUA": "Leu", "UUG": "Leu",
    "CUU": "Leu", "CUC": "Leu", "CUA": "Leu", "CUG": "Leu",
    "AUU": "Ile", "AUC": "Ile", "AUA": "Ile", "AUG": "Met",
    "GUU": "Val", "GUC": "Val", "GUA": "Val", "GUG": "Val",
    "UCU": "Ser", "UCC": "Ser", "UCA": "Ser", "UCG": "Ser",
    "CCU": "Pro", "CCC": "Pro", "CCA": "Pro", "CCG": "Pro",
    "ACU": "Thr", "ACC": "Thr", "ACA": "Thr", "ACG": "Thr",
    "GCU": "Ala", "GCC": "Ala", "GCA": "Ala", "GCG": "Ala",
    "UAU": "Tyr", "UAC": "Tyr", "UAA": "Stop", "UAG": "Stop",
    "CAU": "His", "CAC": "His", "CAA": "Gln", "CAG": "Gln",
    "AAU": "Asn", "AAC": "Asn", "AAA": "Lys", "AAG": "Lys",
    "GAU": "Asp", "GAC": "Asp", "GAA": "Glu", "GAG": "Glu",
    "UGU": "Cys", "UGC": "Cys", "UGA": "Stop", "UGG": "Trp",
    "CGU": "Arg", "CGC": "Arg", "CGA": "Arg", "CGG": "Arg",
    "AGU": "Ser", "AGC": "Ser", "AGA": "Arg", "AGG": "Arg",
    "GGU": "Gly", "GGC": "Gly", "GGA": "Gly", "GGG": "Gly",
}

def prevedi(rnk):
    proteini = []
    for i in range(0, len(rnk) - 2, 3):
        kodon = rnk[i:i + 3]
        amino = KOD[kodon]
        proteini.append(amino)
        if amino == "Stop":
            break
    return proteini

def main():
    print("DNK KOD qp=1")
    print("slova DNK A T C G, RNK A U C G")
    print("parovi A T dvije veze, C G tri veze")
    sva = ["".join(p) for p in product("AUGC", repeat=3)]
    print("kodona moguce 4 na 3", len(sva))
    print("kodona u tabeli", len(KOD))
    assert set(sva) == set(KOD.keys())
    amino = sorted(set(v for v in KOD.values() if v != "Stop"))
    print("aminokiselina", len(amino), amino)
    assert len(amino) == 20
    brojanje = {}
    for v in KOD.values():
        brojanje[v] = brojanje.get(v, 0) + 1
    for ime in sorted(brojanje, key=lambda x: -brojanje[x]):
        print(ime, "kodona", brojanje[ime])
    print("start AUG Met, stop UAA UAG UGA")
    primjer = "AUGGCUUUUGGCUAA"
    print("primjer RNK", primjer)
    print("protein", prevedi(primjer))
    assert prevedi(primjer) == ["Met", "Ala", "Phe", "Gly", "Stop"]
    print("DNK u RNK prepisivanje, RNK u protein prevodjenje")
    print("ribosom cita kodon po kodon, tRNK donosi amino")
    print("vise kodona ista amino, greska cesto bez stete")
    print("trece slovo najmanje bitno, vaga zastita")
    print("kod skoro isti bakterija covjek biljka")
    print("zato gen covjeka radi u bakteriji, insulin")
    print("ljudski genom oko 3.2 milijarde slova")
    print("gena oko 20000, kodirajuc dio oko 1.5 posto")
    zapis = {"qp": 1, "kodona": len(KOD),
             "aminokiselina": len(amino),
             "amino_lista": amino,
             "brojanje": brojanje,
             "primjer": primjer,
             "protein": prevedi(primjer),
             "fali_jos": ["entropija i strelica vremena"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("dnk_kod.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno dnk_kod.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()