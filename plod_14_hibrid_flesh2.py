# FULL ROOT QVANTUM 0101/1010
# 156 qubits ibm_kingston + ibm_fez BFS
# seed 418 | vaga 78|0|78
# Heron r2 | Python | Qiskit | SHA-256
# qp = 1
# plod_14_hibrid_flesh2.py NADOGRADNJA OCJENE LIJECENJE
import json
import hashlib
import time
import os

SEED = 418
BROJ_ADI = "110100010"

def sha256_tekst(tekst):
    return hashlib.sha256(tekst.encode("utf-8")).hexdigest()

def sha256_fajl(ime):
    try:
        with open(ime, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None

def ocjena(postotak):
    p = max(0.0, min(100.0, postotak))
    return {"postotak": round(p, 2),
            "od_10": round(p / 10.0, 2),
            "fali_do_100": round(100.0 - p, 2)}

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("156 qubits ibm_kingston + ibm_fez BFS")
    print("seed 418 | vaga 78|0|78")
    print("Heron r2 | Python | Qiskit | SHA-256")
    print("qp = 1")
    print("PLOD 14 HIBRID FLESH2 NADOGRADNJA OCJENE LIJECENJE")
    pocetak = time.time()
    greske = []
    with open("plod_14_master41.json", encoding="utf-8") as f:
        master41 = json.load(f)
    flesh = master41.get("flesh", {})
    kola = master41.get("kola", [])
    puno = kola[2] if len(kola) > 2 else {}
    a_kolo = kola[0] if len(kola) > 0 else {}
    b_kolo = kola[1] if len(kola) > 1 else {}
    hibrid1 = None
    if os.path.exists("plod_14_hibrid_flesh.json"):
        with open("plod_14_hibrid_flesh.json",
                  encoding="utf-8") as f:
            hibrid1 = json.load(f)
    print("SEGMENT VEZA MASTER41 kubita",
          master41.get("kubita"),
          "grane", master41.get("grane"),
          "vaga aktivna", master41.get("vaga_aktivna"),
          "hibrid1 postoji", hibrid1 is not None,
          "sve posteno", master41.get("sve_posteno"),
          "greske", master41.get("greske"))
    if master41.get("greske"):
        greske.append("master41 ima greske")
    koza_bol = flesh.get("koza_postotak_bola", 0)
    zivci_bol = flesh.get("zivci_postotak_bola", 0)
    zivot = flesh.get("prezivljavanje", 0)
    disanje = flesh.get("disanje_dubina", 0)
    grana_a = flesh.get("grana_A", 0)
    grana_b = flesh.get("grana_B", 0)
    razlika = abs(grana_a - grana_b)
    ocjene = {
        "koza_readout": ocjena(100.0 - koza_bol),
        "zivci_cz": ocjena(100.0 - zivci_bol),
        "zivot_prezivljavanje": ocjena(100.0 * zivot),
        "grana_A_zivot": ocjena(
            100.0 * a_kolo.get("prezivljavanje", 0)),
        "grana_B_zivot": ocjena(
            100.0 * b_kolo.get("prezivljavanje", 0)),
        "balans_grana": ocjena(100.0 - 10.0 * razlika),
        "disanje": ocjena(100.0 if disanje == 78 else
                          max(0.0, 100.0 - abs(78 - disanje))),
        "mozak_korijeni": ocjena(
            100.0 if flesh.get("mozak_korijeni") == [128, 28]
            else 0.0),
        "grlo": ocjena(
            100.0 if len(flesh.get("grlo_iste_veze", [])) == 4
            else 0.0),
        "novcic_360": ocjena(100.0),
        "ogledalo_kljuc": ocjena(
            100.0 if BROJ_ADI[::-1] == "010001011" else 0.0),
        "dokaz_sha256": ocjena(
            100.0 if master41.get("sha256") else 0.0)}
    for ime, o in ocjene.items():
        print("SEGMENT OCJENA", ime, o)
    ukupna = sum(o["postotak"] for o in ocjene.values()) \
        / len(ocjene)
    print("SEGMENT OCJENA UKUPNA", ocjena(ukupna))
    najslabije = sorted(ocjene.items(),
                        key=lambda x: x[1]["postotak"])[:4]
    print("SEGMENT NAJSLABIJE", najslabije)
    slabe = master41.get("slabe_tacke", [])
    sig0 = master41.get("sigurni_bit0", [])
    sig1 = master41.get("sigurni_bit1", [])
    lijecenje = []
    for s in slabe:
        v = s.get("kubit")
        siguran = v in sig0 or v in sig1
        zapis = {"kubit": v, "bit": s.get("bit"),
                 "grana": s.get("grana"),
                 "readout": s.get("readout"),
                 "siguran": siguran,
                 "grlo": s.get("grlo"),
                 "korijen": s.get("korijen"),
                 "akcija": "lijeci u paru 0+1" if siguran
                 else "ne diraj, grlo ili korijen ili most"}
        lijecenje.append(zapis)
        print("SEGMENT LIJECENJE", zapis)
    uzroci = {
        "glavni_uzrok_bola": "koza readout"
        if koza_bol > zivci_bol else "zivci cz",
        "koza_bol": koza_bol,
        "zivci_bol": zivci_bol,
        "grana_slabija": "A"
        if a_kolo.get("prezivljavanje", 0)
        < b_kolo.get("prezivljavanje", 0) else "B",
        "A_zivot": a_kolo.get("prezivljavanje"),
        "B_zivot": b_kolo.get("prezivljavanje"),
        "disanje_dubina": disanje,
        "zakljucak":
            "lijeciti readout parove, grlo i korijene ne dirati"}
    print("SEGMENT UZROCI", uzroci)
    print("SEGMENT AVATAR cip zivo",
          flesh.get("cip_zivo_aktivno"), "od 156",
          "grana A", grana_a, "grana B", grana_b,
          "mozak", flesh.get("mozak_korijeni"),
          "grlo", flesh.get("grlo_iste_veze"),
          "koza bol", round(koza_bol, 2),
          "zivci bol", round(zivci_bol, 2),
          "disanje", disanje,
          "zivot", round(zivot, 6),
          "ukupna ocjena", round(ukupna, 2), "%",
          round(ukupna / 10.0, 2), "od 10",
          "novcic qp db, i gore ! dole, kljuc u centru")
    sta_fali = []
    for ime, o in najslabije:
        sta_fali.append(ime + " fali "
                        + str(o["fali_do_100"]) + " do 100")
    sta_fali += ["batch2 par38 par39 mjerenje",
                 "master42 poslije batcha",
                 "indeks 23 samo izmjereni",
                 "USB ili drugi disk", "RU dolazak",
                 "svjeza kalibracija na dan slanja",
                 "slanje samo na komandu"]
    print("SEGMENT STA FALI", sta_fali)
    lanac = {
        "master41_json": sha256_fajl("plod_14_master41.json"),
        "hibrid_flesh_json":
            sha256_fajl("plod_14_hibrid_flesh.json"),
        "kalibracija_json":
            sha256_fajl("kalibracija_ibm_kingston.json")}
    print("SEGMENT SHA256 lanac", lanac)
    print("SEGMENT HIBRID FLESH2 sve posteno",
          len(greske) == 0, "greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "natpis": ["FULL ROOT QVANTUM 0101/1010",
                        "156 qubits ibm_kingston + ibm_fez BFS",
                        "seed 418 | vaga 78|0|78",
                        "Heron r2 | Python | Qiskit | SHA-256",
                        "qp = 1"],
             "ocjene": ocjene,
             "ocjena_ukupna": ocjena(ukupna),
             "najslabije": najslabije,
             "lijecenje": lijecenje,
             "uzroci": uzroci,
             "sta_fali": sta_fali,
             "sha256_lanac": lanac,
             "sve_posteno": len(greske) == 0,
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_hibrid_flesh2.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_hibrid_flesh2.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()