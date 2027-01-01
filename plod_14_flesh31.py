# plod_14_flesh31.py qp=1
# FULL ROOT FLESH31 MJERENJE ZA NADOGRADNJU MASTER READOUT
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib

def main():
    print("FULL ROOT FLESH31 MJERENJE ZA NADOGRADNJU")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 FLESH31 qp=1")
    with open("plod_14_master31.json", encoding="utf-8") as f:
        m = json.load(f)
    kola = {k["kolo"]: k for k in m["kola"]}
    a = kola["A"]
    b = kola["B"]
    puno = kola["PUNO"]
    spirala = m["spirala"]
    suma = puno["suma_ukupno"]
    koza_postotak = 100.0 * puno["suma_readout"] / suma
    zivci_postotak = 100.0 * puno["suma_cz"] / suma
    print("SEGMENT FLESH CIP ukupno 156 zivo", m["kubita"],
          "uklonjeno", len(m["master31_izbaceni"]),
          "vaga", m["vaga_nula"], m["vaga_jedan"])
    print("SEGMENT FLESH MOZAK korijeni", m["korijeni"],
          "KORJEN A", m["korijeni"][0],
          "B", m["korijeni"][1])
    print("SEGMENT FLESH STABLO veze A", a["cz"],
          "B", b["cz"], "PUNO cz", puno["cz"])
    print("SEGMENT FLESH GRANE A", spirala["A_velicina"],
          "B", spirala["B_velicina"],
          "razlika", spirala["razlika_A_B"],
          "najveci skok A", spirala["najveci_skok_A"],
          "B", spirala["najveci_skok_B"])
    print("SEGMENT FLESH GRLO iste veze", m["iste_grlo"],
          "zabranjene", m["zabranjene"])
    print("SEGMENT FLESH KOZA readout suma",
          round(puno["suma_readout"], 6),
          "postotak bola", round(koza_postotak, 2),
          "najgori aktivni", m["najgori_readout_aktivni"])
    print("SEGMENT FLESH ZIVCI cz suma",
          round(puno["suma_cz"], 6),
          "postotak bola", round(zivci_postotak, 2),
          "najgore cz veze", puno["najgore_cz_veze"])
    print("SEGMENT FLESH DISANJE dubina PUNO", puno["dubina"],
          "A", a["dubina"], "B", b["dubina"])
    print("SEGMENT FLESH ZIVOT prezivljavanje",
          round(puno["prezivljavanje"], 6),
          "A", round(a["prezivljavanje"], 6),
          "B", round(b["prezivljavanje"], 6),
          "lokalni dobri", puno["lokalni_dobri"],
          "posteno", m["sve_posteno"])
    print("SEGMENT FLESH SIGURNI bit0", len(m["sigurni_bit0"]),
          m["sigurni_bit0"][:10],
          "bit1", len(m["sigurni_bit1"]),
          m["sigurni_bit1"][:10])
    nadogradnja = []
    if koza_postotak > zivci_postotak:
        nadogradnja.append(
            "READOUT prvo: koza bol veci od zivci bola")
    else:
        nadogradnja.append(
            "CZ prvo: zivci bol veci od koza bola")
    if spirala["razlika_A_B"] != 0:
        nadogradnja.append(
            "GRANE: razlika A B pratiti, vaga mora ostati jednaka")
    if spirala["najveci_skok_A"] > spirala["najveci_skok_B"]:
        nadogradnja.append(
            "STABLO A: najveci skok veci, pratiti dubinu A")
    if a["suma_ukupno"] > b["suma_ukupno"]:
        nadogradnja.append(
            "MASTER A slabija grana od B po sumi")
    else:
        nadogradnja.append(
            "MASTER B slabija grana od A po sumi")
    nadogradnja.append(
        "GRLO se ne dira, korijeni se ne diraju")
    nadogradnja.append(
        "sljedeci par samo siguran 0 1, suma mora pasti")
    for red in nadogradnja:
        print("SEGMENT NADOGRADNJA", red)
    zapis = {"qp": 1, "plod": 14,
             "master31_sha256": m["sha256"],
             "koza_postotak_bola": koza_postotak,
             "zivci_postotak_bola": zivci_postotak,
             "nadogradnja": nadogradnja,
             "flesh": {
                 "cip_zivo": m["kubita"],
                 "vaga": [m["vaga_nula"], m["vaga_jedan"]],
                 "grane": [spirala["A_velicina"],
                           spirala["B_velicina"]],
                 "grlo": m["iste_grlo"],
                 "suma_ukupno": suma,
                 "prezivljavanje": puno["prezivljavanje"]},
             "fali_jos": m["fali_jos"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(
        tekst.encode("utf-8")).hexdigest()
    with open("plod_14_flesh31.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_flesh31.json sha256",
          zapis["sha256"])
    print("bez posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()