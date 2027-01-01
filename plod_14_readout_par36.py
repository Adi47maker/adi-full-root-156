# FULL ROOT QVANTUM 0101/1010
# 156 qubits 【entity-ibm_kingston¦canonical_name=IBM】 + 【entity-ibm_fez¦canonical_name=IBM】 BFS
# seed 418 | vaga 78|0|78
# Heron r2 | Python | Qiskit | SHA-256
# qp = 1
# plod_14_readout_par36.py LIJEK AA SMJER LD DL VEZA MASTER39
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
from plod_14_master39 import IZBACENI39
from plod_14_readout_par import ocijeni

N = 156
SHOTS = 20000
SEED = 418
OSNOVA_DODATNI = [131, 116, 48, 100, 12, 11, 72, 106, 32, 119, 58, 86, 101, 102, 145, 130, 24, 114, 0, 138, 115, 1, 2, 99, 18, 31, 133, 132, 6, 5, 87, 97, 30, 80, 85, 71, 70, 60, 4, 108, 16, 3, 22, 23, 135, 134, 155, 139, 14, 13, 153, 154, 20, 84, 36, 21, 95, 94, 19, 15, 34, 35, 39, 33, 141, 140, 151, 152, 149, 150]
REDOSLIJED_LIJEKA = {"AA": 0, "BA": 1, "BB": 2, "AB": 3}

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

def detalj_ab_puno(izbaceni, edges, iste_skup, iste,
                   maska_list, cz_mapa, readout, simulator):
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, set(izbaceni), cz_mapa)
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
    grane_podaci = []
    skokovi = []
    for redni in range(2):
        veze_stabla, skok = tezinsko_stablo_red(
            veze_kolo, KORIJENI[redni],
            set(grane[redni]), cz_mapa, KAZNA)
        skokovi.append(max(skok.values()))
        grane_podaci.append(
            (KORIJENI[redni], veze_stabla, grane[redni]))
    kola = [("A", gradi_grana(grane_podaci[0], maska_list),
             grane[0]),
            ("B", gradi_grana(grane_podaci[1], maska_list),
             grane[1]),
            ("PUNO", gradi_puno(grane_podaci, iste,
                                maska_list, True), aktivni)]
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
                 "dubina": mjerenje["dubina"],
                 "suma_cz": mjerenje["suma_cz_greske"],
                 "suma_readout":
                     mjerenje["suma_readout_greske"],
                 "suma_ukupno": mjerenje["suma_ukupno"],
                 "prezivljavanje":
                     mjerenje["prezivljavanje_ukupno"],
                 "najgore_cz_veze":
                     mjerenje["najgore_cz_veze"],
                 "lokalni_dobri": dobri, "shots": SHOTS,
                 "posteno": dobri == SHOTS}
        zapisi.append(zapis)
        print("SEGMENT DETALJ KOLO", ime,
              "kubita", zapis["kubita"], "cz", zapis["cz"],
              "dubina", zapis["dubina"],
              "suma cz", round(zapis["suma_cz"], 6),
              "suma readout", round(zapis["suma_readout"], 6),
              "suma ukupno", round(zapis["suma_ukupno"], 6),
              "prezivljavanje",
              round(zapis["prezivljavanje"], 6),
              "lokalni dobri", dobri,
              "posteno", zapis["posteno"])
    spirala = {"A_velicina": len(grane[0]),
               "B_velicina": len(grane[1]),
               "razlika_A_B": len(grane[0]) - len(grane[1]),
               "korijeni": KORIJENI,
               "najveci_skok_A": skokovi[0],
               "najveci_skok_B": skokovi[1],
               "iste_grlo": iste,
               "zabranjene": [list(z) for z in ZABRANJENE]}
    print("SEGMENT SPIRALA", spirala)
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
    puno = zapisi[2]
    koza = 100.0 * puno["suma_readout"] / puno["suma_ukupno"]
    zivci = 100.0 * puno["suma_cz"] / puno["suma_ukupno"]
    flesh = {"cip": "【entity-ibm_kingston¦canonical_name=IBM】", "cip_ukupno": 156,
             "cip_zivo_aktivno": len(aktivni),
             "cip_uklonjeno": len(izbaceni),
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
             "prezivljavanje": puno["prezivljavanje"],
             "lokalni_dobri": puno["lokalni_dobri"]}
    print("SEGMENT FLESH", flesh)
    print("SEGMENT AVATAR cip zivo", len(aktivni), "od 156",
          "grana A", len(grane[0]), "grana B", len(grane[1]),
          "mozak", KORIJENI, "grlo", iste,
          "koza bol", round(koza, 2),
          "zivci bol", round(zivci, 2),
          "disanje", puno["dubina"],
          "zivot", round(puno["prezivljavanje"], 6))
    return zapisi, spirala, flesh, hamming_zapis, smjer

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("156 qubits 【entity-ibm_kingston¦canonical_name=IBM】 + 【entity-ibm_fez¦canonical_name=IBM】 BFS")
    print("seed 418 | vaga 78|0|78")
    print("Heron r2 | Python | Qiskit | SHA-256")
    print("qp = 1")
    print("PLOD 14 READOUT PAR36 LIJEK AA SMJER VAGA3939")
    pocetak_vrijeme = time.time()
    greske = []
    with open("plod_14_master39.json", encoding="utf-8") as f:
        master39 = json.load(f)
    veza = {
        "master39_izbaceni_jednaki":
            master39.get("master39_izbaceni") == IZBACENI39,
        "osnova_dio_master39":
            set(OSNOVA_DODATNI).issubset(set(IZBACENI39)),
        "master39_bez_osnove":
            sorted(set(IZBACENI39) - set(OSNOVA_DODATNI)),
        "master39_vaga_aktivna":
            master39.get("vaga_aktivna"),
        "master39_smjer": master39.get("smjer_ld_dl"),
        "master39_greske": master39.get("greske")}
    print("SEGMENT VEZA MASTER39", veza)
    if not veza["master39_izbaceni_jednaki"]:
        greske.append("IZBACENI39 nije kao master39 json")
    if not veza["osnova_dio_master39"]:
        greske.append("OSNOVA nije dio IZBACENI39")
    if master39.get("greske"):
        greske.append("master39 ima greske")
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
    osnova = ocijeni(OSNOVA_DODATNI, edges, iste_skup, iste,
                     maska_list, cz_mapa, readout)
    print("SEGMENT OSNOVA MASTER39 kubita", osnova["kubita"],
          "vaga", osnova["vaga_nula"], "|0|",
          osnova["vaga_jedan"], "velicine", osnova["velicine"],
          "cz", osnova["cz"], "dubina", osnova["dubina"],
          "suma ukupno", round(osnova["suma_ukupno"], 6),
          "prezivljavanje",
          round(osnova["prezivljavanje"], 6))
    if osnova["kubita"] != 80:
        greske.append("osnova nije 80 kubita")
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, set(IZBACENI39), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    aktivni = [v for v in range(N) if v not in IZBACENI39]
    grane = grane_od_veza(veze_kolo, kubiti_svi)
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
    rezultati = []
    for a in sigurni[0]:
        for b in sigurni[1]:
            r = ocijeni(OSNOVA_DODATNI + [a, b], edges,
                        iste_skup, iste, maska_list,
                        cz_mapa, readout)
            if r is not None:
                ga = "A" if a in grane[0] else "B"
                gb = "A" if b in grane[0] else "B"
                r["novi_par"] = [a, b]
                r["grupa_lijeka"] = ga + gb
                rezultati.append(r)
    rezultati = sorted(
        rezultati,
        key=lambda x: (REDOSLIJED_LIJEKA[x["grupa_lijeka"]],
                       x["suma_ukupno"]))
    print("SEGMENT CIJELIH PAROVA", len(rezultati),
          "pravilo AA BA BB AB")
    from qiskit_aer import AerSimulator
    simulator = AerSimulator(method="stabilizer",
                             seed_simulator=SEED)
    zapisi = []
    for rang in range(min(5, len(rezultati))):
        r = rezultati[rang]
        dozvoljeni = dozvoljeni_kolo(
            "PUNO", maska_list, r["grane"])
        brojanja = simulator.run(
            r["kolo"], shots=SHOTS).result().get_counts()
        dobri = sum(broj for izlaz, broj in brojanja.items()
                    if izlaz in dozvoljeni)
        zapis = {"rang": rang, "novi_par": r["novi_par"],
                 "grupa_lijeka": r["grupa_lijeka"],
                 "izbaceni": r["izbaceni"],
                 "kubita": r["kubita"],
                 "vaga_nula": r["vaga_nula"],
                 "vaga_jedan": r["vaga_jedan"],
                 "velicine": r["velicine"],
                 "cz": r["cz"], "dubina": r["dubina"],
                 "suma_cz": r["suma_cz"],
                 "suma_readout": r["suma_readout"],
                 "suma_ukupno": r["suma_ukupno"],
                 "prezivljavanje": r["prezivljavanje"],
                 "najgore_cz_veze": r["najgore_cz_veze"],
                 "lokalni_dobri": dobri, "shots": SHOTS}
        zapisi.append(zapis)
        print("SEGMENT RANG", rang,
              "grupa", r["grupa_lijeka"],
              "novi par", r["novi_par"],
              "kubita", r["kubita"],
              "vaga", r["vaga_nula"], "|0|", r["vaga_jedan"],
              "velicine", r["velicine"],
              "cz", r["cz"], "dubina", r["dubina"],
              "suma ukupno", round(r["suma_ukupno"], 6),
              "prezivljavanje",
              round(r["prezivljavanje"], 6),
              "lokalni dobri", dobri)
    detalj = []
    spirala = {}
    flesh = {}
    hamming_zapis = {}
    smjer = {}
    delta = {}
    if zapisi:
        detalj, spirala, flesh, hamming_zapis, smjer = \
            detalj_ab_puno(zapisi[0]["izbaceni"], edges,
                           iste_skup, iste, maska_list,
                           cz_mapa, readout, simulator)
        if not smjer["vaga_ista_u_oba_smjera"]:
            greske.append("vaga nije ista u oba smjera")
        if not smjer["hamming_isti_u_oba_smjera"]:
            greske.append("hamming nije isti u oba smjera")
        mf = master39.get("flesh", {})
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
        print("SEGMENT DELTA MASTER39 RANG0", delta)
    lanac = {
        "master39_json": sha256_fajl("plod_14_master39.json"),
        "par35_json": sha256_fajl("plod_14_readout_par35.json"),
        "kalibracija_json":
            sha256_fajl("kalibracija_ibm_kingston.json")}
    print("SEGMENT SHA256 lanac", lanac)
    print("SEGMENT GRESKE", greske)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "natpis": ["FULL ROOT QVANTUM 0101/1010",
                        "156 qubits ibm_kingston + ibm_fez BFS",
                        "seed 418 | vaga 78|0|78",
                        "Heron r2 | Python | Qiskit | SHA-256",
                        "qp = 1"],
             "pravilo_lijeka": "AA BA BB AB",
             "smjer_ld_dl": smjer,
             "veza_master39": veza,
             "delta_master39_rang0": delta,
             "master39_izbaceni": IZBACENI39,
             "bfs": bfs_zapis, "hamming": hamming_zapis,
             "sha256_lanac": lanac, "greske": greske,
             "slabe_tacke": slabe,
             "kalibracija_cip": kalibracija.get("cip"),
             "kalibracija_vrijeme":
                 kalibracija.get("kalibracija_vrijeme"),
             "zabranjene": [list(z) for z in ZABRANJENE],
             "korijeni": KORIJENI, "kazna": KAZNA,
             "iste_grlo": iste,
             "sigurni_bit0": sigurni[0],
             "sigurni_bit1": sigurni[1],
             "cijelih_parova": len(rezultati),
             "top5": zapisi,
             "rang0_detalj_ab_puno": detalj,
             "rang0_spirala": spirala,
             "rang0_flesh": flesh,
             "fali_jos": ["USB ili drugi disk", "RU dolazak",
                          "A B dokaz", "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_readout_par36.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_readout_par36.json")
    print("fali jos", zapis["fali_jos"])
    print("bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()