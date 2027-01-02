# cijena_ru.py qp=1
# 【entity-IBM¦canonical_name=IBM】 formula 2 + 0.00035 * executions, executions = kola * shots
# posezanje na granicu 10000000 executions
# bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU
import json
import hashlib
import math

SEED = 418
KOLA = 4
RU_MJESEC = 180
MJESECI_GODINA = 12
OVERHEAD = 2
PO_IZVRSENJU = 0.00035
GRANICA_EXECUTIONS = 10000000

def cijena(kola, shots, poslova):
    executions = kola * shots
    return poslova * OVERHEAD + PO_IZVRSENJU * executions

def main():
    print("CIJENA RU qp=1 seed", SEED)
    print("formula 2 + 0.00035 * executions po poslu")
    print("kola", KOLA, "RU mjesec", RU_MJESEC,
          "RU godina", RU_MJESEC * MJESECI_GODINA)
    print("granica executions", GRANICA_EXECUTIONS)
    scenariji = []
    for shots in [10000, 20000, 50000, 100000, 200000, 400000,
                  800000, 1250000, 2500000]:
        executions = KOLA * shots
        odvojeno = cijena(KOLA, shots, KOLA)
        zajedno = cijena(KOLA, shots, 1)
        mjeseci = math.ceil(zajedno / RU_MJESEC)
        print("shots", shots, "executions", executions,
              "ispod granice", executions <= GRANICA_EXECUTIONS)
        print("  4 odvojena posla RU", round(odvojeno, 2),
              "1 posao 4 kola RU", round(zajedno, 2),
              "mjeseci za zajedno", mjeseci)
        scenariji.append({
            "shots": shots,
            "executions": executions,
            "odvojeno_ru": round(odvojeno, 2),
            "zajedno_ru": round(zajedno, 2),
            "mjeseci_zajedno": mjeseci,
        })
    print("POSEZANJE NA GRANICU 10000000")
    for kola, shots in [(4, 2500000), (2, 5000000), (1, 10000000)]:
        executions = kola * shots
        c = cijena(kola, shots, 1)
        print("kola", kola, "shots", shots,
              "executions", executions,
              "na granici", executions == GRANICA_EXECUTIONS,
              "RU", round(c, 2),
              "mjeseci", math.ceil(c / RU_MJESEC))
    print("IZNAD GRANICE 4 kola shots 10000000")
    executions = 4 * 10000000
    c_jedan = cijena(1, 10000000, 1)
    print("executions", executions,
          "ispod granice", executions <= GRANICA_EXECUTIONS,
          "mora poslova", 4,
          "svaki RU", round(c_jedan, 2),
          "ukupno RU", round(4 * c_jedan, 2),
          "mjeseci", math.ceil(4 * c_jedan / RU_MJESEC))
    print("PROLAZI U JEDNOM MJESECU 180 RU")
    for shots in [20000, 50000, 100000, 200000]:
        jedan = cijena(KOLA, shots, 1)
        puta = int(RU_MJESEC // jedan)
        print("shots", shots, "jedan prolaz 4 kola RU", round(jedan, 2),
              "prolaza u mjesecu", puta)
    zapis = {
        "qp": 1, "seed": SEED, "kola": KOLA,
        "ru_mjesec": RU_MJESEC,
        "ru_godina": RU_MJESEC * MJESECI_GODINA,
        "granica_executions": GRANICA_EXECUTIONS,
        "formula": "2 + 0.00035 * executions po poslu",
        "scenariji": scenariji,
        "stanje": "PROCJENA_NIJE_DOKAZANO",
    }
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("cijena_ru.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno cijena_ru.json sha256", zapis["sha256"])
    print("procjena, tacan RU kaze tek posao")
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()