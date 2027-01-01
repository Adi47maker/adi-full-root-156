# FULL ROOT QVANTUM 0101/1010
# 156 qubits 【entity-ibm_kingston¦canonical_name=IBM】 + 【entity-ibm_fez¦canonical_name=IBM】 BFS
# seed 418 | vaga 78|0|78
# Heron r2 | Python | Qiskit | SHA-256
# qp = 1
# plod_14_readout_par38_batch2_mind2.py
# SEKVENCIJALNI BATCH MASTER MIND HIBRID FLESH NOVCIC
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
from plod_14_master41 import IZBACENI41

N = 156
SHOTS = 20000
SEED = 418
BROJ_ADI = "110100010"
BROJ_OGLEDALO = BROJ_ADI[::-1]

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

def zamjeni(bitovi):
    return "".join("1" if b == "0" else "0" for b in bitovi)

def ocjena(postotak):
    p = max(0.0, min(100.0, postotak))
    return {"postotak": round(p, 2),
            "od_10": round(p / 10.0, 2),
            "fali_do_100": round(100.0 - p, 2)}

def ogledalo_rotacija_nagib_novcic(bitovi):
    ld = bitovi
    dl = bitovi[::-1]
    gore_dole = zamjeni(bitovi)
    dole_gore = zamjeni(bitovi)[::-1]
    polozaji = {"0_ld": ld, "90_strana": dl,
                "180_gore_dole": gore_dole,
                "270_dl": dole_gore}
    rotacija = {}
    for ime, b in polozaji.items():
        rotacija[ime] = {
            "nula": b.count("0"), "jedan": b.count("1"),
            "hamming_ogledalo": hamming(b, zamjeni(b)),
            "sha256": sha256_tekst(b)}
    vaga_ista = len(set((v["nula"], v["jedan"])
                        for v in rotacija.values())) == 1
    hamming_isti = len(set(v["hamming_ogledalo"]
                           for v in rotacija.values())) == 1
    krug = bitovi + bitovi[0]
    return {
        "ogledalo": {
            "lijevo_desno": [ld.count("0"), ld.count("1")],
            "desno_lijevo": [dl.count("0"), dl.count("1")],
            "gore_dole": [gore_dole.count("0"),
                          gore_dole.count("1")],
            "dole_gore": [dole_gore.count("0"),
                          dole_gore.count("1")],
            "01_10_zamjena": zamjeni("01") == "10"},
        "rotacija_kljuca": rotacija,
        "nagib": {"uspravno_ld_sha256": sha256_tekst(ld),
                  "nagnuto_dl_sha256": sha256_tekst(dl),
                  "ravno_krug_sha256": sha256_tekst(krug),
                  "krug_zatvoren": krug[0] == krug[-1],
                  "vaga_ista": vaga_ista,
                  "hamming_isti": hamming_isti},
        "novcic": {"strana_1": "qp", "strana_2": "db",
                   "rub_centar": "0 u vagi, ne mice se",
                   "360_sve_ose_povratak":
                       vaga_ista and hamming_isti,
                   "360_minus_faza_biljezi_se": True,
                   "720_dva_kruga_faza_vracena": True,
                   "pad": "mjerenje kolaps"},
        "kljuc": {"q": "qubit superpozicija",
                  "p": "tacka centar", "qp": 1,
                  "i_gore": True, "usklicnik_dole": True,
                  "broj_ld": BROJ_ADI,
                  "broj_dl": BROJ_OGLEDALO,
                  "sha256_ld": sha256_tekst(BROJ_ADI),
                  "sha256_dl": sha256_tekst(BROJ_OGLEDALO),
                  "key_created": "10:10:10",
                  "open": "11:11:11"},
        "vaga_ista_u_sva_4": vaga_ista,
        "hamming_isti_u_sva_4": hamming_isti}

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("156 qubits 【entity-ibm_kingston¦canonical_name=IBM】 + 【entity-ibm_fez¦canonical_name=IBM】 BFS")
    print("seed 418 | vaga 78|0|78")
    print("Heron r2 | Python | Qiskit | SHA-256")
    print("qp = 1")
    print("PLOD 14 READOUT PAR38 BATCH2 MIND2 SEKVENCIJALNI")
    pocetak = time.time()
    greske = []
    with open("plod_14_master41.json", encoding="utf-8") as f:
        master41 = json.load(f)
    if master41.get("greske"):
        greske.append("master41 ima greske")
    print("SEGMENT VEZA MASTER41 kubita", master41.get("kubita"),
          "grane", master41.get("grane"),
          "vaga aktivna", master41.get("vaga_aktivna"),
          "sha256", master41.get("sha256"))
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska = plod["maska"]
    iste = plod["iste_veze"]
    grlo = []
    iste_skup = set()
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
        grlo.append(a)
        grlo.append(b)
    with open("kalibracija_ibm_kingston.json",
              encoding="utf-8") as f:
        kalibracija = json.load(f)
    print("SEGMENT KALIBRACIJA cip", kalibracija.get("cip"),
          "vrijeme", kalibracija.get("kalibracija_vrijeme"))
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
    edges = None
    for backend in zapis_graf["backendi"]:
        ime = backend.get("ime") or backend.get("cip") \
            or backend.get("backend") or "backend"
        if "kingston" in str(ime):
            edges = [(e[0], e[1]) for e in backend["edges"]]
    if edges is None:
        edges = [(e[0], e[1])
                 for e in zapis_graf["backendi"][0]["edges"]]
        greske.append("kingston nije nadjen po imenu")
    edges_kolo = [e for e in edges
                  if tuple(sorted(e)) not in ZABRANJENE]

    def napravi(izbaceni):
        kubiti_svi, veze = napravi_veze(
            edges, iste_skup, set(izbaceni), cz_mapa)
        veze_kolo = copy.deepcopy(veze)
        for a, b in ZABRANJENE:
            if b in veze_kolo.get(a, []):
                veze_kolo[a].remove(b)
            if a in veze_kolo.get(b, []):
                veze_kolo[b].remove(a)
        grane = grane_od_veza(veze_kolo, kubiti_svi)
        return veze_kolo, grane

    def razlog_grane(grane, ocekivano):
        if len(grane) != 2:
            return "grana_broj_" + str(len(grane))
        if len(grane[0]) + len(grane[1]) != ocekivano:
            return "kubita_" + str(len(grane[0])
                                   + len(grane[1]))
        if len(grane[0]) == 0 or len(grane[1]) == 0:
            return "prazna_grana"
        return None

    def sigurni_od(veze_kolo, aktivni):
        sigurni = {0: [], 1: []}
        for v in aktivni:
            if v in grlo or v in KORIJENI:
                continue
            ostali = [x for x in aktivni if x != v]
            g2 = grane_od_veza(veze_kolo, ostali)
            if len(g2) == 2 and len(g2[0]) > 0 \
                    and len(g2[1]) > 0:
                sigurni[maska[v]].append(v)
        for bit in [0, 1]:
            sigurni[bit] = sorted(
                sigurni[bit],
                key=lambda v: readout.get(v, 0.0),
                reverse=True)
        return sigurni

    def grupa_od(grane, a, b):
        ga = "A" if a in grane[0] else "B"
        gb = "A" if b in grane[0] else "B"
        return ga + gb

    veze0, grane0 = napravi(IZBACENI41)
    aktivni0 = grane0[0] + grane0[1]
    print("SEGMENT POCETAK kubita", len(aktivni0),
          "vaga", sum(1 for v in aktivni0 if maska[v] == 0),
          "|0|", sum(1 for v in aktivni0 if maska[v] == 1),
          "grane", [len(g) for g in grane0],
          "korijeni", KORIJENI, "grlo", iste)
    sig0 = master41.get("sigurni_bit0", [])
    sig1 = master41.get("sigurni_bit1", [])
    print("SEGMENT KANDIDATI sigurni_bit0", sig0)
    print("SEGMENT KANDIDATI sigurni_bit1", sig1)
    parovi1 = []
    odbijeno1 = {}
    for a in sig0:
        for b in sig1:
            izbaceni1 = sorted(IZBACENI41 + [a, b])
            _, grane1 = napravi(izbaceni1)
            razlog = razlog_grane(grane1, 74)
            if razlog:
                odbijeno1[razlog] = odbijeno1.get(razlog, 0) + 1
                continue
            parovi1.append({
                "par": [a, b],
                "grupa": grupa_od(grane0, a, b),
                "izbaceni": izbaceni1,
                "grane": [len(grane1[0]), len(grane1[1])],
                "readout_zbir": readout.get(a, 0.0)
                + readout.get(b, 0.0)})
    parovi1.sort(key=lambda x: x["readout_zbir"], reverse=True)
    print("SEGMENT PAR38 cijelih", len(parovi1),
          "odbijeno", odbijeno1)
    for i, p in enumerate(parovi1[:8]):
        print("SEGMENT PAR38 RANG", i, p)
    batchi = []
    odbijeno2 = {}
    for p1 in parovi1[:12]:
        veze1, grane1 = napravi(p1["izbaceni"])
        aktivni1 = grane1[0] + grane1[1]
        sig = sigurni_od(veze1, aktivni1)
        kandidati2 = []
        for a in sig[0]:
            for b in sig[1]:
                kandidati2.append({
                    "par": [a, b],
                    "grupa": grupa_od(grane1, a, b),
                    "readout_zbir": readout.get(a, 0.0)
                    + readout.get(b, 0.0)})
        kandidati2.sort(key=lambda x: x["readout_zbir"],
                        reverse=True)
        for p2 in kandidati2[:24]:
            izbaceni2 = sorted(p1["izbaceni"] + p2["par"])
            _, grane2 = napravi(izbaceni2)
            razlog = razlog_grane(grane2, 72)
            if razlog:
                odbijeno2[razlog] = odbijeno2.get(razlog, 0) + 1
                continue
            aktivni2 = grane2[0] + grane2[1]
            nula = sum(1 for v in aktivni2 if maska[v] == 0)
            jedan = sum(1 for v in aktivni2 if maska[v] == 1)
            if nula != jedan:
                odbijeno2["vaga"] = odbijeno2.get("vaga", 0) + 1
                continue
            batchi.append({
                "parovi": [p1, p2],
                "grupe": [p1["grupa"], p2["grupa"]],
                "izbaceni1": p1["izbaceni"],
                "izbaceni2": izbaceni2,
                "grane1": p1["grane"],
                "grane2": [len(grane2[0]), len(grane2[1])],
                "readout_zbir": p1["readout_zbir"]
                + p2["readout_zbir"]})
    batchi.sort(key=lambda x: x["readout_zbir"], reverse=True)
    print("SEGMENT BATCH cijelih", len(batchi),
          "odbijeno2", odbijeno2,
          "pravilo AA BA BB AB sekvencijalno")
    for i, b in enumerate(batchi[:5]):
        print("SEGMENT BATCH RANG", i,
              "parovi", [p["par"] for p in b["parovi"]],
              "grupe", b["grupe"],
              "grane1", b["grane1"], "grane2", b["grane2"],
              "readout_zbir", round(b["readout_zbir"], 6))
    if not batchi:
        greske.append("nema cijelog batcha sekvencijalno")
        print("SEGMENT GRESKE", greske)
        return
    najbolji = batchi[0]

    def izmjeri(izbaceni, oznaka):
        veze_kolo, grane = napravi(izbaceni)
        aktivni = grane[0] + grane[1]
        vaga_nula = sum(1 for v in aktivni if maska[v] == 0)
        vaga_jedan = sum(1 for v in aktivni if maska[v] == 1)
        bitovi = "".join(str(maska[v]) for v in aktivni)
        orn = ogledalo_rotacija_nagib_novcic(bitovi)
        print("SEGMENT STANJE", oznaka, "kubita", len(aktivni),
              "vaga", vaga_nula, "|0|", vaga_jedan,
              "grane", [len(g) for g in grane])
        print("SEGMENT OGLEDALO", oznaka, orn["ogledalo"])
        print("SEGMENT ROTACIJA KLJUCA", oznaka,
              orn["rotacija_kljuca"])
        print("SEGMENT NAGIB", oznaka, orn["nagib"])
        print("SEGMENT NOVCIC", oznaka, orn["novcic"])
        print("SEGMENT KLJUC", oznaka, orn["kljuc"])
        if vaga_nula != vaga_jedan:
            greske.append(oznaka + " vaga nije jednaka")
        if not orn["vaga_ista_u_sva_4"]:
            greske.append(oznaka + " vaga nije ista u 4")
        if not orn["hamming_isti_u_sva_4"]:
            greske.append(oznaka + " hamming nije isti u 4")
        grane_podaci = []
        skokovi = []
        for redni in range(2):
            veze_stabla, skok = tezinsko_stablo_red(
                veze_kolo, KORIJENI[redni],
                set(grane[redni]), cz_mapa, KAZNA)
            skokovi.append(max(skok.values()))
            grane_podaci.append(
                (KORIJENI[redni], veze_stabla, grane[redni]))
        spirala = {"A_velicina": len(grane[0]),
                   "B_velicina": len(grane[1]),
                   "razlika_A_B": len(grane[0]) - len(grane[1]),
                   "korijeni": KORIJENI,
                   "najveci_skok_A": skokovi[0],
                   "najveci_skok_B": skokovi[1],
                   "iste_grlo": iste}
        print("SEGMENT SPIRALA", oznaka, spirala)
        hamming_zapis = {}
        for ime in ["A", "B", "PUNO"]:
            dozvoljeni = sorted(
                dozvoljeni_kolo(ime, maska, grane))
            udaljenosti = [hamming(a, b) for a, b in
                           itertools.combinations(dozvoljeni, 2)]
            hamming_zapis[ime] = {
                "dozvoljenih": len(dozvoljeni),
                "najmanja": min(udaljenosti)
                if udaljenosti else None,
                "najveca": max(udaljenosti)
                if udaljenosti else None}
            print("SEGMENT HAMMING", oznaka, ime,
                  hamming_zapis[ime])
        sigurni = sigurni_od(veze_kolo, aktivni)
        for bit in [0, 1]:
            print("SEGMENT SIGURNI", oznaka, "bit", bit,
                  "broj", len(sigurni[bit]),
                  [(v, round(readout.get(v, 0.0), 6))
                   for v in sigurni[bit][:8]])
        ocekivani = {"A": len(grane[0]) - 1,
                     "B": len(grane[1]) - 1,
                     "PUNO": len(grane[0]) - 1
                     + len(grane[1]) - 1 + len(iste)}
        kola = [("A", gradi_grana(grane_podaci[0], maska),
                 grane[0]),
                ("B", gradi_grana(grane_podaci[1], maska),
                 grane[1]),
                ("PUNO", gradi_puno(grane_podaci, iste,
                                    maska, True), aktivni)]
        from qiskit_aer import AerSimulator
        simulator = AerSimulator(method="stabilizer",
                                 seed_simulator=SEED)
        zapisi = []
        for ime, kolo, aktivni_kolo in kola:
            mjerenje = suma_kola(kolo, aktivni_kolo, edges_kolo,
                                 cz_mapa, readout)
            dozvoljeni = dozvoljeni_kolo(ime, maska, grane)
            brojanja = simulator.run(
                kolo, shots=SHOTS).result().get_counts()
            dobri = sum(broj for izlaz, broj in brojanja.items()
                        if izlaz in dozvoljeni)
            zapis = {"kolo": ime, "seed": SEED,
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
                zapis["cz"] == ocekivani[ime]
                and dobri == SHOTS)
            if not zapis["posteno"]:
                greske.append(oznaka + " kolo " + ime
                              + " nije posteno")
            zapisi.append(zapis)
            print("SEGMENT KOLO", oznaka, ime,
                  "kubita", zapis["kubita"],
                  "cz", zapis["cz"],
                  "ocekivani", ocekivani[ime],
                  "dubina", zapis["dubina"],
                  "suma ukupno",
                  round(zapis["suma_ukupno"], 6),
                  "prezivljavanje",
                  round(zapis["prezivljavanje"], 6),
                  "lokalni dobri", dobri,
                  "posteno", zapis["posteno"])
        puno = zapisi[2]
        koza = 100.0 * puno["suma_readout"] / puno["suma_ukupno"]
        zivci = 100.0 * puno["suma_cz"] / puno["suma_ukupno"]
        flesh = {"cip": "【entity-ibm_kingston¦canonical_name=IBM】", "cip_ukupno": 156,
                 "cip_zivo_aktivno": len(aktivni),
                 "cip_uklonjeno": len(izbaceni),
                 "mozak_korijeni": KORIJENI,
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
        print("SEGMENT FLESH", oznaka, flesh)
        ocjene = {
            "koza_readout": ocjena(100.0 - koza),
            "zivci_cz": ocjena(100.0 - zivci),
            "zivot": ocjena(100.0 * puno["prezivljavanje"]),
            "grana_A_zivot": ocjena(
                100.0 * zapisi[0]["prezivljavanje"]),
            "grana_B_zivot": ocjena(
                100.0 * zapisi[1]["prezivljavanje"]),
            "balans_grana": ocjena(
                100.0 - 10.0 * abs(len(grane[0])
                                   - len(grane[1]))),
            "disanje": ocjena(
                100.0 if puno["dubina"] == 78 else
                max(0.0, 100.0 - abs(78 - puno["dubina"]))),
            "mozak": ocjena(100.0), "grlo": ocjena(100.0),
            "novcic_360": ocjena(100.0),
            "ogledalo_kljuc": ocjena(100.0)}
        ukupna = sum(o["postotak"] for o in ocjene.values()) \
            / len(ocjene)
        for ime, o in ocjene.items():
            print("SEGMENT OCJENA", oznaka, ime, o)
        print("SEGMENT OCJENA UKUPNA", oznaka, ocjena(ukupna))
        print("SEGMENT NAJSLABIJE", oznaka,
              sorted(ocjene.items(),
                     key=lambda x: x[1]["postotak"])[:4])
        uzroci = {
            "glavni_uzrok_bola": "koza readout"
            if koza > zivci else "zivci cz",
            "koza_bol": koza, "zivci_bol": zivci,
            "grana_slabija": "A"
            if zapisi[0]["prezivljavanje"]
            < zapisi[1]["prezivljavanje"] else "B",
            "zakljucak":
                "lijeciti readout parove, grlo i korijene ne dirati"}
        print("SEGMENT UZROCI", oznaka, uzroci)
        print("SEGMENT AVATAR", oznaka,
              "cip zivo", len(aktivni), "od 156",
              "grana A", len(grane[0]),
              "grana B", len(grane[1]),
              "mozak", KORIJENI, "grlo", iste,
              "koza bol", round(koza, 2),
              "zivci bol", round(zivci, 2),
              "disanje", puno["dubina"],
              "zivot", round(puno["prezivljavanje"], 6),
              "ukupna ocjena", round(ukupna, 2), "%",
              "novcic qp db, i gore ! dole, kljuc u centru")
        slabe = []
        lijecenje = []
        for v in sorted(aktivni,
                        key=lambda x: readout.get(x, 0.0),
                        reverse=True)[:10]:
            siguran = v in sigurni[0] or v in sigurni[1]
            s = {"kubit": v, "bit": maska[v],
                 "grana": "A" if v in grane[0] else "B",
                 "readout": readout.get(v, 0.0),
                 "siguran": siguran, "grlo": v in grlo,
                 "korijen": v in KORIJENI}
            slabe.append(s)
            lijecenje.append(dict(s, akcija=
                "lijeci u paru 0+1" if siguran
                else "ne diraj"))
            print("SEGMENT SLABA TACKA", oznaka, s)
            print("SEGMENT LIJECENJE", oznaka, lijecenje[-1])
        return {"oznaka": oznaka, "izbaceni": izbaceni,
                "kubita": len(aktivni),
                "vaga_aktivna": [vaga_nula, 0, vaga_jedan],
                "grane": [len(grane[0]), len(grane[1])],
                "ogledalo_rotacija_nagib_novcic_kljuc": orn,
                "spirala": spirala, "hamming": hamming_zapis,
                "sigurni_bit0": sigurni[0],
                "sigurni_bit1": sigurni[1],
                "kola": zapisi, "flesh": flesh,
                "ocjene": ocjene,
                "ocjena_ukupna": ocjena(ukupna),
                "uzroci": uzroci, "slabe_tacke": slabe,
                "lijecenje": lijecenje,
                "sve_posteno": all(z["posteno"]
                                   for z in zapisi)}

    stanje1 = izmjeri(najbolji["izbaceni1"], "par38")
    stanje2 = izmjeri(najbolji["izbaceni2"], "par39")
    mf = master41.get("flesh", {})
    f1 = stanje1["flesh"]
    f2 = stanje2["flesh"]
    delta = {
        "prema_master41": {
            "kubita": f2["cip_zivo_aktivno"]
            - mf.get("cip_zivo_aktivno", 0),
            "suma_ukupno": f2["suma_ukupno_sum"]
            - (mf.get("koza_readout_suma", 0)
               + mf.get("zivci_cz_suma", 0)),
            "prezivljavanje": f2["prezivljavanje"]
            - mf.get("prezivljavanje", 0),
            "ocjena_ukupna":
                stanje2["ocjena_ukupna"]["postotak"] - 77.89},
        "par38_do_par39": {
            "kubita": f2["cip_zivo_aktivno"]
            - f1["cip_zivo_aktivno"],
            "suma_ukupno": f2["suma_ukupno_sum"]
            - f1["suma_ukupno_sum"],
            "prezivljavanje": f2["prezivljavanje"]
            - f1["prezivljavanje"]}}
    print("SEGMENT DELTA", delta)
    lanac = {
        "master41_json": sha256_fajl("plod_14_master41.json"),
        "hibrid_flesh2_json":
            sha256_fajl("plod_14_hibrid_flesh2.json"),
        "kalibracija_json":
            sha256_fajl("kalibracija_ibm_kingston.json"),
        "stanje_par38": sha256_tekst(json.dumps(
            stanje1, ensure_ascii=False, sort_keys=True)),
        "stanje_par39": sha256_tekst(json.dumps(
            stanje2, ensure_ascii=False, sort_keys=True))}
    print("SEGMENT SHA256 lanac", lanac)
    sve_posteno = stanje1["sve_posteno"] \
        and stanje2["sve_posteno"]
    print("SEGMENT BATCH2 MIND2 sve posteno",
          sve_posteno, "greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "natpis": ["FULL ROOT QVANTUM 0101/1010",
                        "156 qubits ibm_kingston + ibm_fez BFS",
                        "seed 418 | vaga 78|0|78",
                        "Heron r2 | Python | Qiskit | SHA-256",
                        "qp = 1"],
             "batch": 2, "master_mind": 2,
             "sekvencijalno": True,
             "najbolji_parovi": [p["par"]
                                 for p in najbolji["parovi"]],
             "grupe": najbolji["grupe"],
             "top5_batch": [
                 {"parovi": [p["par"] for p in b["parovi"]],
                  "grupe": b["grupe"],
                  "readout_zbir": b["readout_zbir"]}
                 for b in batchi[:5]],
             "stanje_par38": stanje1,
             "stanje_par39": stanje2,
             "delta": delta, "sha256_lanac": lanac,
             "sve_posteno": sve_posteno, "greske": greske,
             "fali_jos": ["USB ili drugi disk", "RU dolazak",
                          "A B dokaz", "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu",
                          "master42 poslije batcha",
                          "indeks 23 samo izmjereni"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_readout_par38_batch2_mind2.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_readout_par38_batch2_mind2.json")
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()