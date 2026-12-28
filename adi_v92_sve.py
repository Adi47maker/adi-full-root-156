import argparse
import hashlib
import inspect
import json
import os
import time
from collections import deque
from pathlib import Path

# FULL ROOT 0101/1010 MAX SVE | ibm_kingston | 156 kubita | 78=78 | sjeme 418 | qp = 1

BROJ_KUBITA = 156
BROJ_CENTARA = 37
BEZ_H_BROJ = 24
BALANS_NULA = 78
BALANS_JEDAN = 78
SJEME = 418
SHOTOVI = 200000
GRANICA_DRIFTA = 0.08
CIP = "ibm_kingston"
qp = 1

KOMANDE = ["STVORI", "PROMATRAJ", "ISTRAŽI", "PROUČI", "IZMJERI", "IZRAČUNAJ",
           "PRIMIJETI", "RAZRADI", "ELABORIRAJ", "NADOGRADI", "IZVJESTI", "BLJESAK"]

ABECEDA = ["A","B","C","Č","Ć","D","Dž","Đ","E","F","G","H","I","J","K","L","Lj",
           "M","N","Nj","O","P","R","S","Š","T","U","V","Z","Ž"]

PISMA = {
    "bosanska_latinica": ("L->R", "komande_i_utf8"),
    "bosancica": ("L->R", "identitet_i_arhiv"),
    "glagoljica": ("L->R", "slovo_jednako_broj"),
    "azbuka": ("L->R", "jedan_glas_jedan_znak"),
    "arebica": ("R->L", "bosansko_ogledalo"),
    "devanagari_panini": ("L->R", "gramatika_pravila"),
    "grcko": ("L->R", "formule_zbir_vs_smetnja"),
    "latinsko_kapital": ("L->R", "kapije_H_X_CX"),
    "rune_futhark": ("L->R", "topologija_BFS"),
    "egipatsko": ("L->R|R->L", "tipovi_i_Oko"),
    "sumersko": ("L->R", "bilans_JSON_CSV"),
    "kinesko_hanzi": ("L->R|gore->dole", "gusti_simbol"),
    "abjad_korijen": ("R->L", "porodice_funkcija"),
    "sigil_sha256": ("L->R", "zamrznuti_dokaz"),
    "binarni_01": ("R->L|L->R", "izlaz_156_kubita"),
    "fenicko": ("R->L", "korijen_alfabeta"),
    "aramejsko": ("R->L", "most_pisama"),
    "sirijsko": ("R->L", "drugo_ogledalo"),
    "koptsko": ("L->R", "mjesavina_sistema"),
    "armensko": ("L->R", "precizna_grana"),
    "gruzijsko": ("L->R", "oblik_topologija"),
    "etiopsko": ("L->R", "slog_i_faza"),
    "tibetansko": ("gore->dole", "dubina_slaganja"),
    "mongolsko": ("gore->dole", "treci_smjer"),
    "hangul": ("L->R", "blok_centar_grane"),
    "japanska_kana": ("L->R", "jedan_znak_jedan_slog"),
    "tifinagh": ("L->R|R->L", "geometrija"),
    "ogham": ("L->R", "grane_na_osi"),
    "brajevo": ("L->R", "tacka_je_bit"),
    "morze": ("vrijeme", "tacka_crta_kroz_smetnju"),
    "ipa_fonetski": ("L->R", "tacan_izgovor"),
    "matematicko": ("L->R", "straza_logika"),
    "muzicko": ("L->R", "faza_frekvencija"),
    "hemijsko": ("L->R", "flesh_molekule"),
    "stecak_znak": ("slika", "determinativ_kamen"),
}

ATOMI = {"H": (1.008, 1), "C": (12.011, 6), "N": (14.007, 7),
         "O": (15.999, 8), "P": (30.974, 15), "S": (32.06, 16)}
MOLEKULE = {"voda": {"H": 2, "O": 1}, "glicin": {"C": 2, "H": 5, "N": 1, "O": 2}}

class Oko:
    """Svjedok: cita samu skriptu, biljezi fazu, vrijeme, funkciju."""
    def __init__(self, putanja):
        self.putanja = Path(putanja)
        self.pocetak = time.time()
        self.zapisi = []
        self.code_sigil = self._sigil_sebe()

    def _sigil_sebe(self):
        try:
            return hashlib.sha256(self.putanja.read_bytes()).hexdigest()
        except Exception:
            return hashlib.sha256(b"lokalno").hexdigest()

    def zabiljezi(self, faza, podaci):
        self.zapisi.append({
            "t_sek": round(time.time() - self.pocetak, 3),
            "funkcija": inspect.stack()[1].function,
            "faza": faza, "podaci": podaci,
        })

    def provjeri_sebe(self):
        sada = self._sigil_sebe()
        ok = sada == self.code_sigil
        self.zabiljezi("SAMOPROVJERA", {"ok": ok, "sigil": sada[:16]})
        return ok

def napravi_sigil(tekst):
    return hashlib.sha256(tekst.encode("utf-8")).hexdigest()

def ogledalo(tekst):
    """Da Vinci: L->R i R->L, vidljivo =="""
    gore = tekst[::-1]
    return {"dole_LR": tekst, "gore_RL": gore,
            "duzina": f"{len(tekst)} == {len(gore)} -> {len(tekst) == len(gore)}",
            "povrat_360": f"{gore[::-1]} == {tekst} -> {gore[::-1] == tekst}"}

def bfs(susjedi, pocetak):
    udaljenost, roditelj, red = {pocetak: 0}, {pocetak: None}, deque([pocetak])
    while red:
        cvor = red.popleft()
        for sljedeci in sorted(susjedi[cvor]):
            if sljedeci not in udaljenost:
                udaljenost[sljedeci] = udaljenost[cvor] + 1
                roditelj[sljedeci] = cvor
                red.append(sljedeci)
    return udaljenost, roditelj

# 12 KOMANDI, svaka svoja funkcija
def stvori_mapu(susjedi, greska_citanja):
    """[1] STVORI A37"""
    centri = [min(range(156), key=lambda q: greska_citanja[q])]
    while len(centri) < BROJ_CENTARA:
        kandidati = [q for q in range(156) if q not in centri]
        centri.append(max(kandidati, key=lambda q:
                      min(bfs(susjedi, c)[0][q] for c in centri) * 10 - greska_citanja[q]))
    dodjela = {}
    for centar in centri:
        udaljenost, roditelj = bfs(susjedi, centar)
        for q in range(156):
            if q not in dodjela or udaljenost[q] < dodjela[q][1]:
                dodjela[q] = (centar, udaljenost[q], roditelj[q])
    grane = sorted({(dodjela[q][2], q) for q in range(156)
                    if q not in centri and dodjela[q][2] is not None})
    return centri, grane

def promatraj_cip(backend_naziv, kubita):
    """[2] PROMATRAJ"""
    return {"cip": backend_naziv, "kubita": kubita, "qp": qp}

def istrazi_sektore(centri, grane):
    """[3] ISTRAŽI"""
    return {"centara": len(centri), "grana": len(grane), "povezano": len(centri) + len(grane)}

def prouci_molekulu(ime, sastav):
    """[4] PROUČI flesh"""
    masa = sum(ATOMI[a][0] * n for a, n in sastav.items())
    elektroni = sum(ATOMI[a][1] * n for a, n in sastav.items())
    return {"molekula": ime, "masa": round(masa, 4), "elektroni": elektroni}

def izmjeri_smetnju(hamming, smetnja_citanja):
    """[5] IZMJERI ŠUM"""
    return {"hamming": round(hamming, 4),
            "smetnja_citanja": round(smetnja_citanja, 4),
            "smetnja_veza": round(max(0.0, hamming - smetnja_citanja), 4)}

def izracunaj_zbir(vrijednosti):
    """[6] IZRAČUNAJ SUM"""
    return float(sum(vrijednosti))

def primijeti_drift(pocetni, zavrsni, granica=GRANICA_DRIFTA):
    """[7] PRIMIJETI"""
    drift = abs(zavrsni - pocetni)
    return {"drift": round(drift, 4), "drift_ok": drift < granica,
            "vidljivo": f"{drift:.4f} < {granica} -> {drift < granica}"}

def razradi_segmente():
    """[8] RAZRADI"""
    return {"komandi": len(KOMANDE), "slova_komandi": int(izracunaj_zbir(len(k) for k in KOMANDE)),
            "abeceda": len(ABECEDA), "pisama": len(PISMA)}

def elaboriraj_rezultat(podaci):
    """[9] ELABORIRAJ"""
    return {k: v for k, v in podaci.items()}

def nadogradi_analizu(hamming, smetnja_citanja, pop_zero, parity_even):
    """[10] NADOGRADI"""
    fidelnost = (pop_zero + parity_even) / 2
    rezultat = izmjeri_smetnju(hamming, smetnja_citanja)
    rezultat["F"] = round(fidelnost, 6)
    rezultat["status"] = "NIJE_DOKAZANO" if fidelnost < 0.5 else "KANDIDAT_ZA_PROVJERU"
    return rezultat

def izvjesti_utf8(putanja, podaci):
    """[11] IZVJESTI"""
    return bljesni_zapis(putanja, podaci)

def bljesni_zapis(putanja, podaci):
    """[12] BLJESAK FLASH"""
    tekst = json.dumps(podaci, ensure_ascii=False, indent=2, sort_keys=True)
    sigil = napravi_sigil(tekst)
    zapis = dict(podaci, FLASH_SIGIL=sigil, qp=qp)
    with open(putanja, "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.flush(); os.fsync(f.fileno())
    print(f"[12] BLJESAK FLASH-SIGIL {sigil[:16]} qp = 1")
    return sigil

def provjeri_strazu(sirina, zamjene, nule, jedinice, povezani):
    return sirina == 156 and zamjene == 0 and nule == 78 and jedinice == 78 and povezani == 156

def lokalno():
    oko = Oko(__file__)
    print(f"CODE-SIGIL {oko.code_sigil[:16]} qp = 1")
    susjedi = {q: set() for q in range(156)}
    for q in range(155):
        susjedi[q].add(q + 1); susjedi[q + 1].add(q)
    centri, grane = stvori_mapu(susjedi, [0.01] * 156)
    print("[1] STVORI", len(centri), "centara", len(grane), "grana")
    print("[2] PROMATRAJ", promatraj_cip(CIP, 156))
    print("[3] ISTRAŽI", istrazi_sektore(centri, grane))
    molekule = [prouci_molekulu(i, s) for i, s in MOLEKULE.items()]
    print("[4] PROUČI flesh", molekule)
    print("[5] IZMJERI smetnja", izmjeri_smetnju(6.21, 2.90))
    print("[6] IZRAČUNAJ zbir slova", int(izracunaj_zbir(len(k) for k in KOMANDE)))
    print("[7] PRIMIJETI", primijeti_drift(6.21, 6.25))
    print("[8] RAZRADI", razradi_segmente())
    print("[9] ELABORIRAJ ogledalo", ogledalo("IZVJESTI"))
    print("[10] NADOGRADI", nadogradi_analizu(6.21, 2.90, 0.0, 0.4998))
    print("STRAZA", provjeri_strazu(156, 0, 78, 78, 156), "78 == 78 -> True")
    oko.zabiljezi("LOKALNO_GOTOVO", {"centara": len(centri)})
    oko.provjeri_sebe()
    izvjesti_utf8("adi_v92_sve.json", {
        "projekat": "FULL_ROOT_156_MAX_SVE", "komande": KOMANDE,
        "centri": centri, "broj_grana": len(grane), "molekule": molekule,
        "pisama": len(PISMA), "abeceda": len(ABECEDA),
        "oko_trag": oko.zapisi, "code_sigil": oko.code_sigil,
        "status": "LOKALNO_NIJE_DOKAZANO_NA_CIPU", "sjeme": SJEME,
    })
    print("[11] IZVJESTI adi_v92_sve.json sacuvan")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--lokalno", action="store_true")
    argumenti = parser.parse_args()
    lokalno()