# MJERI JSON TOKOVI qp = 1
# Isti JSON, 1 tok naspram 4 toka. Bez JOB, bez RU.
import json
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor

sys.stdout.reconfigure(encoding="utf-8")
qp = 1

def provjeri_jedan(f):
    try:
        json.loads(open(f, "rb").read())
        return None
    except Exception as e:
        return (f, str(e)[:80])

def main():
    print("qp =", qp)
    u_gitu = subprocess.check_output(
        ["git", "ls-files"], text=True,
        encoding="utf-8").splitlines()
    js = [f for f in u_gitu if f.endswith(".json")]
    print("JSON ukupno:", len(js))

    pocetak = time.time()
    lose = [x for x in map(provjeri_jedan, js) if x]
    print("1 tok: ne ucitava se:", len(lose),
          "trajanje:", round(time.time() - pocetak, 2), "s")

    pocetak = time.time()
    with ProcessPoolExecutor(max_workers=4) as ex:
        lose = [x for x in ex.map(provjeri_jedan, js,
                                  chunksize=4) if x]
    print("4 toka: ne ucitava se:", len(lose),
          "trajanje:", round(time.time() - pocetak, 2), "s")
    for x in lose[:20]:
        print(" JSON", x)
    print("qp = 1")

if __name__ == "__main__":
    main()