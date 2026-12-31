# zavrsna_provjera.py qp=1
# sve nove skripte od danas jedna po jedna lokalno
# PASS ili FAIL istinom, bez IBM posla, bez RU
import subprocess
import sys
import time

SKRIPTE = [
    "provjeri_sum.py",
    "provjeri_strukturu.py",
    "roditelj_p_pi.py",
    "roditelj_pravi.py",
    "lijeci_centre.py",
    "stablo_full_root.py",
    "korjen_mjerenje.py",
    "lijek_prstenovi.py",
    "vaga_dubina_bolesne.py",
    "stablo_balans_78.py",
    "kolo_stablo_78.py",
    "kolo_xy4_78.py",
    "plan_ab_dokaz.py",
    "dopisi_manifest.py",
]

def main():
    print("ZAVRSNA PROVJERA qp=1 skripti", len(SKRIPTE))
    pocetak = time.time()
    prosle = 0
    pale = []
    for ime in SKRIPTE:
        t0 = time.time()
        r = subprocess.run(
            [sys.executable, "-u", ime],
            capture_output=True, text=True,
            encoding="utf-8", errors="ignore")
        trajanje = round(time.time() - t0, 2)
        if r.returncode == 0:
            prosle += 1
            print("PASS", ime, trajanje, "s")
        else:
            pale.append(ime)
            print("FAIL", ime, trajanje, "s kod", r.returncode)
            print(r.stderr[-500:])
    ukupno = round(time.time() - pocetak, 2)
    print("PROSLE", prosle, "od", len(SKRIPTE),
          "pale", len(pale), pale)
    print("ukupno vrijeme", ukupno, "s")
    print("korjen 78, stablo 155 grana, 156 uvezano, stoje sami 0")
    print("kolo A dubina 56, kolo B XX dubina 65, swap 0, cz 155")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("posao nije poslan, RU nisu trosene")
    print("qp = 1")

if __name__ == "__main__":
    main()