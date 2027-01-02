# adi_algoritam.py, qp = 1
# Mjeri sam: git, odziv, simulator. Pise izvjestaj.
# SUBMIT = False zakljucano. Slanje na cip samo na komandu salji.
import subprocess, json, datetime

SUBMIT = False
REPO = "Adi47maker/adi-full-root-156"

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return (r.stdout + r.stderr).strip()

redovi = []
redovi.append("ADI ALGORITAM IZVJESTAJ, qp = 1")
redovi.append("vrijeme: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M"))
redovi.append("SUBMIT = False, nista se ne salje na cip")
redovi.append("git status: " + (run("git status --short") or "cisto"))
redovi.append("jednakost: " + run("git rev-list --left-right --count HEAD...origin/main"))
redovi.append("zadnji commit: " + run("git log --oneline -1"))
redovi.append("fajlova u stablu: " + run('git ls-files | find /c /v ""'))
redovi.append("obavijesti: " + run('gh api notifications --jq "length"'))
redovi.append("odziv: " + run(f"gh repo view {REPO} --json stargazerCount,forkCount,issues"))
views = run(f"gh api repos/{REPO}/traffic/views --jq .count")
clones = run(f"gh api repos/{REPO}/traffic/clones --jq .count")
redovi.append("posjete ukupno: " + views)
redovi.append("kloniranja ukupno: " + clones)
redovi.append("simulator:")
redovi.append(run("python simulator_156_check.py"))
redovi.append("sljedeci korak: procitaj izvjestaj, komanda salji tek kad ti kazes")
redovi.append("qp = 1")

tekst = "\n".join(redovi) + "\n"
open("izvjestaj_algoritam.txt", "w", encoding="utf-8").write(tekst)
print(tekst)
print("izvjestaj zapisan")