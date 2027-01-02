# FULL ROOT QVANTUM 0101/1010
# 156 qubits ibm_kingston + ibm_fez BFS
# seed 418 | vaga 78|0|78
# Heron r2 | Python | Qiskit | SHA-256
# qp = 1
# plod_14_master39.py VEZA PAR35 SMJER LD DL
import json
import hashlib
import time
import copy
import itertools
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze
from plod_14_puno_barrier import gradi_puno
from plod_14_puno_nivo1 import gradi_grana
from plod_14_lokalni_dokaz2 import dozvoljeni_kolo
from plod_14_bez111112 import suma_kola
from plod_14_tezinsko_stablo import KORIJENI
from plod_14_tezinsko_stablo2 import tezinsko_stablo_red
from plod_14_greedy_veze import KAZNA
from plod_14_master4 import ZABRANJENE
from plod_14_master35 import bfs_centar
from plod_14_master38 import IZBACENI38

N = 156
SHOTS = 20000
SEED = 418
IZBACENI39 = sorted(IZBACENI38 + [149, 150])

def sha256_tekst(tekst):
    return hashlib.sha256(tekst.encode("utf-8")).hexdigest()

def sha256_fajl(ime):
    try:
        with open(ime, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None

def hamming(a, b):
    return sum(1 for x, y in zip(a, b) if x != y)

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("156 qubits ibm_kingston + ibm_fez BFS")
    print("seed 418 | vaga 78|0|78")
    print("Heron r2 | Python | Qiskit | SHA-256")
    print("qp = 1")
    print("PLOD 14 MASTER39 VEZA PAR35 SMJER LD DL VAGA4040")
    pocetak_vrijeme = time.time()
    greske = []
    if len(IZBACENI39) != len(set(IZBACENI39)):
        greske.append("duplikat u IZBACENI39")
    with open("plod_14_readout_par35.json",
              encoding="utf-8") as f:
        par35 = json.load(f)
    rang0 = par35["top5"][0]
    veza = {"par35_novi_par": rang0["novi_par"],
            "par35_grupa": rang0.get("grupa_lijeka"),
            "par35_izbaceni_jednaki":
                sorted(rang0["izbaceni"]) == IZBACENI39,
            "par35_smjer": par35.get("smjer_ld_dl"),
            "par35_greske": par35.get("greske"),
            "par35_sha256": par35.get("sha256")}
    print("SEGMENT VEZA PAR35", veza)
    if rang0["novi_par"] != [149, 150]:
        greske.append("par35 rang0 nije 149 150")
    if rang0.get("grupa_lijeka") != "AA":
        greske.append("par35 rang0 nije AA")
    if not veza["par35_izbaceni_jednaki"]:
        greske.append("IZBACENI39 nije kao par35 rang0")
    if par35.get("greske"):
        greske.append("par35 ima greske")
    with open("plod_14_master38.json", encoding="utf-8") as f:
        master38 = json.load(f)
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
    print("SEGMENT VAGA CIJELA", maska_list.count(0),
          "|0|", maska_list.count(1))
    with open("kalibracija_ibm_kingston.json",
              encoding="utf-8") as f:
        kalibracija = json.load(f)
    print("SEGMENT KALIBRACIJA cip", kalibracija.get("cip"),
          "vrijeme", kalibracija.get("kalibracija_vrijeme"),
          "sha256", kalibracija.get("sha256"))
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
        zapis_graf = json.load(f)
    bfs_zapis = {}
    edges = None
    for backend in zapis_graf["backendi"]:
        ime = backend.get("ime") or backend.get("cip") \
            or backend.get("backend") or "backend"
        veze_grafa = [(e[0], e[1]) for e in backend["edges"]]
        centar, ekscentricitet, zbir = bfs_centar(veze_grafa)
        bfs_zapis[ime] = {"veza": len(veze_grafa),
                          "centar": centar,
                          "ekscentricitet": ekscentricitet,
                          "zbir_udaljenosti": zbir}
        print("SEGMENT BFS", ime, bfs_zapis[ime])
        if "kingston" in str(ime):
            edges = veze_grafa
    if edges is None:
        edges = [(e[0], e[1])
                 for e in zapis_graf["backendi"][0]["edges"]]
        greske.append("kingston nije nadjen po imenu")
    iste_skup = set()
    grlo = []
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
        grlo.append(a)
        grlo.append(b)
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, set(IZBACENI39), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    edges_kolo = [e for e in edges
                  if tuple(sorted(e)) not in ZABRANJENE]
    grane = grane_od_veza(veze_kolo, kubiti_svi)
    aktivni = grane[0] + grane[1]
    vaga_nula = sum(1 for v in aktivni if maska_list[v] == 0)
    vaga_jedan = sum(1 for v in aktivni if maska_list[v] == 1)
    if vaga_nula != vaga_jedan:
        greske.append("aktivna vaga nije jednaka")
    if len(aktivni) != 80:
        greske.append("aktivnih nije 80")
    bitovi_ld = "".join(str(maska_list[v]) for v in aktivni)
    bitovi_dl = bitovi_ld[::-1]
    ogledalo_ld = "".join("1" if b == "0" else "0"
                          for b in bitovi_ld)
    ogledalo_dl = ogledalo_ld[::-1]
    smjer = {
        "ld_tezina": bitovi_ld.count("1"),
        "dl_tezina": bitovi_dl.count("1"),
        "ld_nula": bitovi_ld.count("0"),
        "dl_nula": bitovi_dl.count("0"),
        "ld_hamming_ogledalo":
            hamming(bitovi_ld, ogledalo_ld),
        "dl_hamming_ogledalo":
            hamming(bitovi_dl, ogledalo_dl),
        "ld_sha256_maska": sha256_tekst(bitovi_ld),
        "dl_sha256_maska": sha256_tekst(bitovi_dl),
        "ld_sha256_ogledalo": sha256_tekst(ogledalo_ld),
        "dl_sha256_ogledalo": sha256_tekst(ogledalo_dl),
        "vaga_ista_u_oba_smjera":
            bitovi_ld.count("1") == bitovi_dl.count("1")
            and bitovi_ld.count("0") == bitovi_dl.count("0"),
        "hamming_isti_u_oba_smjera":
            hamming(bitovi_ld, ogledalo_ld)
            == hamming(bitovi_dl, ogledalo_dl)}
    print("SEGMENT SMJER LD DL", smjer)
    if not smjer["vaga_ista_u_oba_smjera"]:
        greske.append("vaga nije ista u oba smjera")
    if not smjer["hamming_isti_u_oba_smjera"]:
        greske.append("hamming nije isti u oba smjera")
    print("SEGMENT MASTER39 izbaceni", IZBACENI39,
          "kubita", len(aktivni),
          "vaga aktivna", vaga_nula, "|0|", vaga_jedan,
          "grane", [len(g) for g in grane],
          "korijeni", KORIJENI, "kazna", KAZNA,
          "iste grlo", iste, "zabranjene", ZABRANJENE)
    hamming_zapis = {}
    for ime in ["A", "B", "PUNO"]:
        dozvoljeni = sorted(
            dozvoljeni_kolo(ime, maska_list, grane))
        udaljenosti = [hamming(a, b) for a, b in
                       itertools.combinations(dozvoljeni, 2)]
        hamming_zapis[ime] = {
            "dozvoljenih": len(dozvoljeni),
            "najmanja": min(udaljenosti) if udaljenosti else None,
            "najveca": max(udaljenosti) if udaljenosti else None}
        print("SEGMENT HAMMING", ime, hamming_zapis[ime])
    sigurni = {0: [], 1: []}
    for v in aktivni:
        if v in grlo or v in KORIJENI:
            continue
        ostali = [x for x in aktivni if x != v]
        if len(grane_od_veza(veze_kolo, ostali)) == 2:
            sigurni[maska_list[v]].append(v)
    for bit in [0, 1]:
        sigurni[bit] = sorted(
            sigurni[bit],
            key=lambda v: readout.get(v, 0.0), reverse=True)
        print("SEGMENT SIGURNI BIT", bit,
              "broj", len(sigurni[bit]),
              [(v, round(readout.get(v, 0.0), 6))
               for v in sigurni[bit][:10]])
    slabe = []
    for v in sorted(aktivni,
                    key=lambda x: readout.get(x, 0.0),
                    reverse=True)[:15]:
        zapis_slabe = {
            "kubit": v, "bit": maska_list[v],
            "grana": "A" if v in grane[0] else "B",
            "readout": readout.get(v, 0.0),
            "siguran": v in sigurni[0] or v in sigurni[1],
            "grlo": v in grlo, "korijen": v in KORIJENI}
        slabe.append(zapis_slabe)
        print("SEGMENT SLABA TACKA", zapis_slabe)
    grane_podaci = []
    skokovi = []
    for redni in range(2):
        veze_stabla, skok = tezinsko_stablo_red(
            veze_kolo, KORIJENI[redni],
            set(grane[redni]), cz_mapa, KAZNA)
        skokovi.append(max(skok.values()))
        print("SEGMENT GRANA", redni,
              "velicina", len(grane[redni]),
              "korijen", KORIJENI[redni],
              "veza stabla", len(veze_stabla),
              "najveci skok", max(skok.values()))
        grane_podaci.append(
            (KORIJENI[redni], veze_stabla, grane[redni]))
    spirala = {"A_velicina": len(grane[0]),
               "B_velicina": len(grane[1]),
               "razlika_A_B": len(grane[0]) - len(grane[1]),
               "korijeni": KORIJENI,
               "najveci_skok_A": skokovi[0],
               "najveci_skok_B": skokovi[1],
               "iste_grlo": iste,
               "zabranjene": [list(z) for z in ZABRANJENE]}
    print("SEGMENT SPIRALA", spirala)
    ocekivani = {"A": len(grane[0]) - 1,
                 "B": len(grane[1]) - 1,
                 "PUNO": len(grane[0]) - 1
                 + len(grane[1]) - 1 + len(iste)}
    kola = [("A", gradi_grana(grane_podaci[0], maska_list),
             grane[0]),
            ("B", gradi_grana(grane_podaci[1], maska_list),
             grane[1]),
            ("PUNO", gradi_puno(grane_podaci, iste,
                                maska_list, True), aktivni)]
    from qiskit_aer import AerSimulator
    simulator = AerSimulator(method="stabilizer",
                             seed_simulator=SEED)
    zapisi = []
    for ime, kolo, aktivni_kolo in kola:
        mjerenje = suma_kola(kolo, aktivni_kolo, edges_kolo,
                             cz_mapa, readout)
        dozvoljeni = dozvoljeni_kolo(ime, maska_list, grane)
        brojanja = simulator.run(
            kolo, shots=SHOTS).result().get_counts()
        dobri = sum(broj for izlaz, broj in brojanja.items()
                    if izlaz in dozvoljeni)
        zapis = {"kolo": ime, "nivo": 1, "seed": SEED,
                 "kubita": len(aktivni_kolo),
                 "cz": mjerenje["cz"],
                 "ocekivani_cz": ocekivani[ime],
                 "dubina": mjerenje["dubina"],
                 "suma_cz": mjerenje["suma_cz_greske"],
                 "suma_readout":
                     mjerenje["suma_readout_greske"],
                 "suma_ukupno": mjerenje["suma_ukupno"],
                 "prezivljavanje":
                     mjerenje["prezivljavanje_ukupno"],
                 "najgore_cz_veze":
                     mjerenje["najgore_cz_veze"],
                 "lokalni_dobri": dobri, "shots": SHOTS}
        zapis["posteno"] = (
            zapis["cz"] == ocekivani[ime] and dobri == SHOTS)
        if not zapis["posteno"]:
            greske.append("kolo " + ime + " nije posteno")
        zapisi.append(zapis)
        print("SEGMENT KOLO", ime, "kubita", zapis["kubita"],
              "cz", zapis["cz"], "ocekivani", ocekivani[ime],
              "dubina", zapis["dubina"],
              "suma cz", round(zapis["suma_cz"], 6),
              "suma readout", round(zapis["suma_readout"], 6),
              "suma ukupno", round(zapis["suma_ukupno"], 6),
              "prezivljavanje",
              round(zapis["prezivljavanje"], 6),
              "lokalni dobri", dobri,
              "posteno", zapis["posteno"])
    puno = zapisi[2]
    koza = 100.0 * puno["suma_readout"] / puno["suma_ukupno"]
    zivci = 100.0 * puno["suma_cz"] / puno["suma_ukupno"]
    flesh = {"cip": "ibm_kingston", "cip_ukupno": 156,
             "cip_zivo_aktivno": len(aktivni),
             "cip_uklonjeno": len(IZBACENI39),
             "mozak_korijeni": KORIJENI,
             "stablo_veze_A": zapisi[0]["cz"],
             "stablo_veze_B": zapisi[1]["cz"],
             "grana_A": len(grane[0]),
             "grana_B": len(grane[1]),
             "grlo_iste_veze": iste,
             "koza_readout_suma": puno["suma_readout"],
             "koza_postotak_bola": koza,
             "zivci_cz_suma": puno["suma_cz"],
             "zivci_postotak_bola": zivci,
             "disanje_dubina": puno["dubina"],
             "suma_ukupno_sum": puno["suma_ukupno"],
             "prezivljavanje": puno["prezivljavanje"]}
    print("SEGMENT FLESH", flesh)
    print("SEGMENT AVATAR cip zivo", len(aktivni), "od 156",
          "grana A", len(grane[0]), "grana B", len(grane[1]),
          "mozak", KORIJENI, "grlo", iste,
          "koza bol", round(koza, 2),
          "zivci bol", round(zivci, 2),
          "disanje", puno["dubina"],
          "zivot", round(puno["prezivljavanje"], 6))
    mf = master38.get("flesh", {})
    delta = {
        "kubita": flesh["cip_zivo_aktivno"]
        - mf.get("cip_zivo_aktivno", 0),
        "suma_ukupno": flesh["suma_ukupno_sum"]
        - (mf.get("koza_readout_suma", 0)
           + mf.get("zivci_cz_suma", 0)),
        "prezivljavanje": flesh["prezivljavanje"]
        - mf.get("prezivljavanje", 0),
        "koza_postotak": flesh["koza_postotak_bola"]
        - mf.get("koza_postotak_bola", 0),
        "grana_A": flesh["grana_A"] - mf.get("grana_A", 0),
        "grana_B": flesh["grana_B"] - mf.get("grana_B", 0),
        "disanje": flesh["disanje_dubina"]
        - mf.get("disanje_dubina", 0)}
    print("SEGMENT DELTA MASTER38", delta)
    lanac = {
        "master38_json": sha256_fajl("plod_14_master38.json"),
        "par35_json": sha256_fajl("plod_14_readout_par35.json"),
        "kalibracija_json":
            sha256_fajl("kalibracija_ibm_kingston.json")}
    print("SEGMENT SHA256 lanac", lanac)
    print("SEGMENT SHA256 izbaceni",
          sha256_tekst(json.dumps(IZBACENI39)))
    sve_posteno = all(z["posteno"] for z in zapisi)
    print("SEGMENT MASTER39 sve posteno", sve_posteno,
          "greske", greske)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "natpis": ["FULL ROOT QVANTUM 0101/1010",
                        "156 qubits ibm_kingston + ibm_fez BFS",
                        "seed 418 | vaga 78|0|78",
                        "Heron r2 | Python | Qiskit | SHA-256",
                        "qp = 1"],
             "veza_par35": veza, "smjer_ld_dl": smjer,
             "delta_master38": delta,
             "vaga_cijela": [maska_list.count(0), 0,
                             maska_list.count(1)],
             "vaga_aktivna": [vaga_nula, 0, vaga_jedan],
             "bfs": bfs_zapis, "hamming": hamming_zapis,
             "master39_izbaceni": IZBACENI39,
             "sha256_lanac": lanac,
             "sha256_izbaceni":
                 sha256_tekst(json.dumps(IZBACENI39)),
             "zabranjene": [list(z) for z in ZABRANJENE],
             "korijeni": KORIJENI, "kazna": KAZNA,
             "kubita": len(aktivni),
             "grane": [len(g) for g in grane],
             "spirala": spirala, "flesh": flesh,
             "slabe_tacke": slabe,
             "sigurni_bit0": sigurni[0],
             "sigurni_bit1": sigurni[1],
             "iste_grlo": iste, "kola": zapisi,
             "sve_posteno": sve_posteno, "greske": greske,
             "fali_jos": ["USB ili drugi disk", "RU dolazak",
                          "A B dokaz", "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_master39.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_master39.json")
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()