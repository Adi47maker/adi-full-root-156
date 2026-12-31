# plan_ab_dokaz.py qp=1
# A/B plan dokazivanja, spremno za dan kad RU dodju
# kolo A bez zastite, kolo B XX zastita, isti korjen 78 isto stablo
# P i Pi odvojeno, F tek od oboje, bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU
import json
import hashlib

SEED = 418
CIP = "ibm_kingston"
SHOTS = 20000

def main():
    print("PLAN AB DOKAZ qp=1 seed", SEED)
    with open("stablo_78.json", encoding="utf-8") as f:
        s = json.load(f)
    print("stablo korjen", s["korjen"], "grana", s["grana_broj"],
          "dubina stabla", s["najveca_dubina"],
          "bolesne", s["bolesne"], "sha256", s["sha256"])
    plan = {
        "qp": 1,
        "seed": SEED,
        "cip": CIP,
        "shots": SHOTS,
        "stablo_sha256": s["sha256"],
        "korjen": s["korjen"],
        "grana": s["grana_broj"],
        "vaga": "0101/1010 78 nula 78 jedinica",
        "kolo_A": {
            "ime": "A bez zastite",
            "dubina_transpile": 56,
            "cz": 155,
            "swap": 0,
            "xx_zastita": False,
            "twirling_seed": SEED,
        },
        "kolo_B": {
            "ime": "B XX zastita",
            "dubina_transpile": 65,
            "cz": 155,
            "swap": 0,
            "xx_zastita": True,
            "xx_dodato_x": 254,
            "cijena_lijeka_dubina": 9,
            "twirling_seed": SEED,
        },
        "mjerenje": {
            "P": "populacija Z baza, uzorak 0101 i 1010 kroz ukupno",
            "Pi": "paritet faza X baza, parno minus neparno kroz ukupno",
            "F": "(P + Pi) / 2, iznad 0.5 DOKAZANO, 0.5 i ispod NIJE_DOKAZANO",
            "prag_korak_dalje": 0.70,
        },
        "redoslijed": [
            "1 lokalna provjera oba kola, swap 0, dubina zapisana",
            "2 poslati kolo A, zapisati Job ID",
            "3 cekati rezultat A, P Pi F odvojeno, JSON CSV SHA-256",
            "4 poslati kolo B, zapisati Job ID",
            "5 cekati rezultat B, P Pi F odvojeno, JSON CSV SHA-256",
            "6 porediti A naspram B, jedna promjena, XX zastita",
            "7 istina se kaze kako jeste, NIJE_DOKAZANO posteno",
        ],
        "pravila": [
            "jedna promjena odjednom, A/B",
            "seed 418 fiksan, korjen 78 po mjerenju",
            "bez JOB bez RU dok Adi ne kaze",
            "originali se ne brisu, lokalno prije IBM",
            "SUM zbir naspram SUMA sustanje, kvacica se ne brise",
            "korjen noge, deblo trup, grane ruke, plodovi mjerenja",
            "losi plodovi opadnu, iz njih novi korjen, dijete se cuva",
        ],
    }
    tekst = json.dumps(plan, ensure_ascii=False, sort_keys=True)
    plan["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plan_ab.json", "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("KOLO A bez zastite dubina 56 cz 155 swap 0")
    print("KOLO B XX zastita dubina 65 cz 155 swap 0 dodato x 254")
    print("shots", SHOTS, "twirling seed", SEED)
    print("P populacija, Pi paritet faza, F (P + Pi) / 2")
    print("iznad 0.5 DOKAZANO, 0.5 i ispod NIJE_DOKAZANO")
    for korak in plan["redoslijed"]:
        print(korak)
    print("snimljeno plan_ab.json sha256", plan["sha256"])
    print("posao nije poslan, RU nisu trosene")
    print("qp = 1")

if __name__ == "__main__":
    main()