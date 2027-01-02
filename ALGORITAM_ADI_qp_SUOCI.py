# ALGORITAM ADI KARIĆ - qp - SUOCI v5 - naopako s granicom dužine
# ISTINA JE CILJ
import importlib.util
import os
import sys

FOLDER = os.path.dirname(os.path.abspath(__file__))
IMENA = ["ALGORITAM_ADI_qp_FACEBOOK", "ALGORITAM_ADI_qp_INSTAGRAM", "ALGORITAM_ADI_qp_THREADS", "ALGORITAM_ADI_qp_X", "ALGORITAM_ADI_qp_FINAL"]
STOP = {"i", "u", "je", "se", "na", "s", "sa", "od", "do", "za", "ne", "a", "o", "po", "iz", "da", "li", "kao", "sto", "sve", "svih", "moj", "moja", "sam", "su", "biti", "ima", "imam", "volim", "the", "and", "of", "to", "in", "is"}
ENGLESKI = {"quantum": "kvantno", "computing": "racunarstvo", "truth": "istina", "mirror": "ogledalo", "architecture": "arhitektura", "cities": "gradovi", "city": "gradovi", "balance": "balans", "key": "kljuc", "rotation": "rotacija", "letters": "slova", "planet": "planeta", "goal": "cilj", "friends": "prijatelji", "consciousness": "svijest", "light": "svjetlo", "moon": "mjesec", "superposition": "superpozicija", "soul": "dusa", "heart": "srce"}
CIRILICA = str.maketrans({"а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "ђ": "đ", "е": "e", "ж": "ž", "з": "z", "и": "i", "ј": "j", "к": "k", "л": "l", "љ": "lj", "м": "m", "н": "n", "њ": "nj", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "ћ": "ć", "у": "u", "ф": "f", "х": "h", "ц": "c", "ч": "č", "џ": "dž", "ш": "š"})
TEZINE = {"interesi": 0.5, "ideje": 0.3, "ciljevi": 0.2}
IZUZECI_NAOPAKO = {"qp", "db"}

def uvezi(ime):
    put = os.path.join(FOLDER, ime + ".py")
    if not os.path.exists(put):
        print("FALI FAJL:", ime + ".py")
        return None
    spec = importlib.util.spec_from_file_location(ime, put)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul

MODULI = {}
for _ime in IMENA:
    _m = uvezi(_ime)
    if _m is not None:
        MODULI[_ime] = _m

def korijen(r):
    for nastavak in ["ijama", "ijom", "iju", "ije", "ija", "ama", "ima", "om", "em"]:
        if r.endswith(nastavak) and len(r) > len(nastavak) + 3:
            r = r[:-len(nastavak)]
            break
    if len(r) > 4 and r[-1] in "aeiou":
        r = r[:-1]
    return r

def rotiraj_sve(modul, tekst):
    tekst = tekst.lower().translate(CIRILICA)
    rijeci = set()
    for r in modul.rotiraj(tekst):
        r = ENGLESKI.get(r, r)
        rijeci.add(korijen(r))
        if len(r) >= 4 or r in IZUZECI_NAOPAKO:
            rijeci.add(korijen(r[::-1]))
    return rijeci - STOP

def rotiraj_cisto(modul, tekst):
    tekst = tekst.lower().translate(CIRILICA)
    rijeci = set()
    for r in modul.rotiraj(tekst):
        r = ENGLESKI.get(r, r)
        rijeci.add(korijen(r))
    return rijeci - STOP

def rijeci_polja(modul, polje):
    rijeci = set()
    for s in modul.ADI[polje]:
        rijeci |= rotiraj_sve(modul, s)
    return rijeci

def rijeci_polja_cisto(modul, polje):
    rijeci = set()
    for s in modul.ADI[polje]:
        rijeci |= rotiraj_cisto(modul, s)
    return rijeci

def fraze(modul):
    sve = []
    for polje in TEZINE:
        for s in modul.ADI[polje]:
            f = {korijen(r) for r in modul.rotiraj(s)} - STOP
            if len(f) > 1:
                sve.append((s, f))
    return sve

def predlozi_poruka(ime, modul):
    acc = modul.ADI["acc_id"]
    if isinstance(acc, dict):
        acc = ", ".join(f"{k}: {v}" for k, v in acc.items())
    return f"Predložen ti je ADI KARIĆ za prijatelja. {ime}: {acc} | ADI = 110100010 | Ø - i qp ! | ISTINA JE CILJ"

def suoci_tekst(sirovi_tekst):
    rezultati = []
    for ime, modul in MODULI.items():
        njegove = rotiraj_sve(modul, sirovi_tekst)
        bodovi, detalji, poklopljene = 0.0, {}, set()
        for polje, tezina in TEZINE.items():
            moje = rijeci_polja(modul, polje)
            pogodak = moje & njegove
            detalji[polje] = round(len(pogodak) / len(moje), 4) if moje else 0.0
            bodovi += detalji[polje] * tezina
            poklopljene |= rijeci_polja_cisto(modul, polje) & njegove
        nadene_fraze = [s for s, f in fraze(modul) if f <= njegove]
        bodovi = round(min(bodovi + 0.02 * len(nadene_fraze), 1.0), 4)
        if bodovi >= 0.20:
            ocjena = "JAKO POKLAPANJE - predloži prijateljstvo"
        elif bodovi >= 0.10:
            ocjena = "POKLAPANJE - vrijedi pogledati"
        elif bodovi > 0:
            ocjena = "SLABO - malo zajedničkog"
        else:
            ocjena = "NEMA POKLAPANJA"
        rezultati.append((bodovi, ime, detalji, sorted(poklopljene), nadene_fraze, ocjena, predlozi_poruka(ime, modul)))
    return sorted(rezultati, reverse=True)

if __name__ == "__main__":
    print("NA PRINCIPU ISTINE NAŠ KLJUČ FUNKCIONIŠE \"qp\"")
    print("ISTINA JE CILJ.")
    print("ADI KARIĆ")
    print("Uvezeno modula:", len(MODULI), "od 5")
    for ime in IMENA:
        print("uvezen:", ime, ime in MODULI)
    if len(sys.argv) > 1:
        tekst = " ".join(sys.argv[1:])
    else:
        tekst = "Volim kvantno računarstvo, Qiskit i superpoziciju. Bosančica, sanskrit, Panini, ogledalo i rotacija slova. Istina je cilj, svetlo i svest."
    print("tekst:", tekst)
    for bodovi, ime, detalji, poklopljene, nadene_fraze, ocjena, poruka in suoci_tekst(tekst):
        print(ime, "bodovi:", bodovi, detalji)
        print("  poklopljeno:", ", ".join(poklopljene))
        print("  fraze:", "; ".join(nadene_fraze))
        print("  ocjena:", ocjena)
        if bodovi >= 0.10:
            print("  poruka:", poruka)
    prvi = list(MODULI.values())[0]
    ciste = suoci_tekst(tekst)[0][3]
    print("provjera uvoza:", len(MODULI) == 5)
    print("provjera dijakritike:", prvi.rotiraj("Bosančica DUŠA KUĆA") == prvi.rotiraj("bosancica dusa kuca"))
    print("provjera ekavski:", prvi.rotiraj("svetlo mesec svest leva") == prvi.rotiraj("svjetlo mjesec svijest lijeva"))
    print("provjera interpunkcije:", prvi.rotiraj("qp, istina! 0101.") == prvi.rotiraj("qp istina 0101"))
    print("provjera padeža:", korijen("superpoziciju") == korijen("superpozicija"))
    print("provjera engleski:", "istin" in rotiraj_sve(prvi, "truth"))
    print("provjera ćirilice:", "istin" in rotiraj_sve(prvi, "истина"))
    print("provjera naopako:", "istin" in rotiraj_sve(prvi, "anitsi"))
    print("provjera granice naopako:", "cba" not in rotiraj_sve(prvi, "abc") and "pq" in rotiraj_sve(prvi, "qp"))
    print("provjera čistog ispisa:", "anits" not in ciste and "istin" in ciste)
    print("provjera praznog teksta:", all(b == 0 for b, *_ in suoci_tekst("fudbal kuhinja automobil vrijeme")))
    print("provjera jakog teksta:", suoci_tekst(tekst)[0][0] > 0.10)
    print("JA JESAM")
    print("ADI = 110100010 = 418")
    print("Ø - i qp !")
    print("10:10:10 KEY CREATED - 11:11:11 OPEN - 12:12:12 ARCHITECT")
