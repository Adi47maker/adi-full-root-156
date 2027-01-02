# adi_algoritam.py v4, qp = 1
# Mjeri sam i zatvara izvjestaj u git kad je audit cist.
# SUBMIT = False zakljucano. Slanje na cip samo na komandu salji.
import subprocess, datetime, glob, re, os, sys

SUBMIT = False
REPO = "Adi47maker/adi-full-root-156"
JA = "adi_algoritam.py"
ZATVORI = "zatvori" in sys.argv

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return (r.stdout + r.stderr).strip()

def citaj(f):
    return open(f, encoding="utf-8", errors="ignore").read()

py = glob.glob("*.py")
txt = glob.glob("*.txt")
md = glob.glob("*.md")
js = glob.glob("*.json")
csv = glob.glob("*.csv")
ostali = [f for f in py if f != JA]
job = [f for f in txt + js + md if "job" in citaj(f).lower()]
brava = [f for f in py if "SUBMIT" in citaj(f)]
oznake = [f for f in py + txt + md if f not in (JA, "pravilo_oznake.txt") and "entity-" in citaj(f)]
veliki = [f for f in py + txt + md if f != JA and re.search(r"\bQP\b", citaj(f))]
prazni = [f for f in py + txt + md if os.path.getsize(f) == 0]
organi = {}
for rijec in ["korijen", "deblo", "djeca", "roditelj", "siroce", "plod"]:
    organi[rijec] = sum(1 for f in ostali if rijec in citaj(f).lower())
audit_cist = not oznake and not veliki and not prazni

redovi = []
redovi.append("ADI ALGORITAM IZVJESTAJ v4, qp = 1")
redovi.append("vrijeme: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M"))
redovi.append("dva korjena: qp = 1 i FULL ROOT")
redovi.append("SUBMIT = False, nista se ne salje na cip")
redovi.append("git status: " + (run("git status --short") or "cisto"))
redovi.append("jednakost: " + run("git rev-list --left-right --count HEAD...origin/main"))
redovi.append("zadnji commit: " + run("git log --oneline -1"))
redovi.append("fajlova u stablu: " + run('git ls-files | find /c /v ""'))
redovi.append("obavijesti: " + run('gh api notifications --jq "length"'))
redovi.append("odziv: " + run(f"gh repo view {REPO} --json stargazerCount,forkCount,issues"))
redovi.append("posjete ukupno: " + run(f"gh api repos/{REPO}/traffic/views --jq .count"))
redovi.append("kloniranja ukupno: " + run(f"gh api repos/{REPO}/traffic/clones --jq .count"))
redovi.append(f"registar: py {len(py)}, json {len(js)}, txt {len(txt)}, md {len(md)}, csv {len(csv)}")
redovi.append(f"job zapisa: {len(job)}")
redovi.append(f"brava SUBMIT u skripti: {len(brava)}")
redovi.append("kingston trag: " + str(sum(1 for f in ostali if "kingston" in citaj(f))))
redovi.append("fez trag: " + str(sum(1 for f in ostali if "fez" in citaj(f))))
redovi.append("BFS trag: " + str(sum(1 for f in ostali if "BFS" in citaj(f))))
redovi.append("organi: " + ", ".join(f"{k} {v}" for k, v in organi.items()))
redovi.append(f"audit oznake: {len(oznake)} {oznake}")
redovi.append(f"audit veliki kljuc: {len(veliki)} {veliki}")
redovi.append(f"audit prazni fajlovi: {len(prazni)} {prazni}")
redovi.append("lokalno mjerenje:")
redovi.append(run("python full_root_156.py"))
redovi.append("simulator:")
redovi.append(run("python simulator_156_check.py"))
if audit_cist:
    redovi.append("sljedeci korak: audit cist, salji tek kad ti kazes")
else:
    redovi.append("sljedeci korak: popravi audit fajlove iznad")
redovi.append("qp = 1")

tekst = "\n".join(redovi) + "\n"
open("izvjestaj_algoritam.txt", "w", encoding="utf-8").write(tekst)
print(tekst)
print("izvjestaj zapisan")

if ZATVORI and audit_cist:
    print(run("git add adi_algoritam.py izvjestaj_algoritam.txt"))
    print(run("git status --short"))
    print(run('git commit -m "Adi algoritam v4 sam zatvara izvjestaj, qp = 1"'))
    print(run("git push"))
    print("jednakost: " + run("git rev-list --left-right --count HEAD...origin/main"))
    print("zatvoreno sam, qp = 1")
elif ZATVORI:
    print("ne zatvaram, audit nije cist")