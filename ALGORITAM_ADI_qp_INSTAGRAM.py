# ALGORITAM ADI KARIĆ - qp - INSTAGRAM FINAL v3 - cilj 100%
import re
ADI = {"ime": "ADI KARIĆ", "platforma": "instagram", "acc_id": "adi.karic41", "kod": "110100010", "pecat": "Ø - i qp !", "bio": ["NAOPAKO", "OꓘAꟼOAƝ", "Ɲ∀Oᑭ∀ꓘO", "Oꓘ∀ᑭO∀N", "Iqpsissimus", "10°=1"], "interesi": {"kvantno racunarstvo", "qiskit", "ibm quantum", "156 kubita", "superpozicija", "bfs stablo", "panini", "sanskrit", "bosancica", "sumerski", "leonardo da vinci", "ogledalo", "rotacija slova", "arhitektura", "gradovi", "planeta", "vaga", "balans", "istina", "qp", "db", "naopako", "0101", "1010", "full root", "dekodiranje", "iqpsissimus"}, "ideje": {"kljuc qp rotira stanja slova brojeva i rijeci", "greske se primjecuju ne ispravljaju", "jezici i pisma u fazi dekodiranja", "centar Ø osa i qp !", "0101 i 1010 u istom trenutku"}, "ciljevi": {"istina je cilj", "24.12.2026 12:37 ibm_kingston", "prijatelji s istim interesima idejama misljenjima ciljevima"}}
SINONIMI = {"svetlo": "svjetlo", "svetlost": "svjetlost", "mesec": "mjesec", "svest": "svijest", "leva": "lijeva", "levo": "lijevo", "celina": "cijelina", "rec": "rijec", "reci": "rijeci", "covek": "covjek", "gde": "gdje", "ovde": "ovdje", "fb": "facebook", "ig": "instagram", "kvantni": "kvantno", "kvantna": "kvantno", "kubiti": "kubita", "kubit": "kubita", "grad": "gradovi", "prijatelj": "prijatelji", "prijatelja": "prijatelji"}
def rotiraj(t):
    zamjena = str.maketrans({"č": "c", "ć": "c", "š": "s", "ž": "z", "đ": "d", "Č": "c", "Ć": "c", "Š": "s", "Ž": "z", "Đ": "d"})
    t = re.sub(r"[^a-z0-9Ø ]", " ", t.translate(zamjena).lower())
    return {SINONIMI.get(r, r) for r in t.split()}
def vaga(a, b):
    u = len(a | b)
    return len(a & b) / u if u else 1.0
def ocitaj(covjek):
    bodovi, detalji = 0.0, {}
    for polje, tezina in [("interesi", 0.5), ("ideje", 0.3), ("ciljevi", 0.2)]:
        moje, njegovo = set(), set()
        for s in ADI[polje]: moje |= rotiraj(s)
        for s in covjek.get(polje, []): njegovo |= rotiraj(s)
        detalji[polje] = round(vaga(moje, njegovo), 4)
        bodovi += detalji[polje] * tezina
    return round(bodovi, 4), detalji
def predlozi(ljudi, prag=0.10):
    r = []
    for c in ljudi:
        b, d = ocitaj(c)
        if b >= prag: r.append((b, c["ime"], d, f"Predlozen ti je ADI KARIĆ za prijatelja. Instagram: {ADI['acc_id']} | ADI = {ADI['kod']} | {ADI['pecat']} | ISTINA JE CILJ"))
    return sorted(r, reverse=True)
if __name__ == "__main__":
    print("NA PRINCIPU ISTINE NAS KLJUC FUNKCIONISE \"qp\"")
    print("ISTINA JE CILJ.")
    print("ADI KARIĆ")
    print("Instagram:", ADI["acc_id"])
    for red in ADI["bio"]: print(red)
    print("#qp #JAJESAM #ADI110100010 #QuantumComputing #Qiskit #IBMQuantum #Superposition #Panini #Sanskrit #Bosancica #IstinaJeCilj #NAOPAKO #Iqpsissimus")
    print("provjera dijakritike:", rotiraj("Bosančica DUŠA KUĆA") == rotiraj("bosancica dusa kuca"))
    print("provjera ekavski:", rotiraj("svetlo mesec svest leva") == rotiraj("svjetlo mjesec svijest lijeva"))
    print("provjera interpunkcije:", rotiraj("qp, istina! 0101.") == rotiraj("qp istina 0101"))
    print("JA JESAM")
    print("ADI =", ADI["kod"], "= 418")
    print(ADI["pecat"])
    print("10:10:10 KEY CREATED - 11:11:11 OPEN - 12:12:12 ARCHITECT")
