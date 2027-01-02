import hashlib, os, re, subprocess

obrazac = re.compile(r"^- (.+?) (\d+) B ([0-9a-f]{64})$")
u_manifestu = {}
for linija in open("MANIFEST_418.md", encoding="utf-8"):
    m = obrazac.match(linija.strip())
    if m:
        u_manifestu[m.group(1)] = (int(m.group(2)), m.group(3))

ok, fali, promijenjen = 0, [], []
for f, (velicina, sigil) in u_manifestu.items():
    if not os.path.exists(f):
        fali.append(f)
        continue
    sadrzaj = open(f, "rb").read()
    h = hashlib.sha256(sadrzaj).hexdigest()
    if h == sigil and len(sadrzaj) == velicina:
        ok += 1
    else:
        promijenjen.append(f)

u_gitu = subprocess.check_output(
    ["git", "ls-files"], text=True, encoding="utf-8"
).splitlines()
bez_sigila = [
    f for f in u_gitu
    if f.rsplit(".", 1)[-1] in ("py", "md", "txt") and f not in u_manifestu
]

print("u manifestu:", len(u_manifestu))
print("sigil OK:", ok)
print("fali fajl, obrisan poslije manifesta:", len(fali))
for f in fali[:20]:
    print("  FALI", f)
print("promijenjen poslije manifesta:", len(promijenjen))
for f in promijenjen[:20]:
    print("  PROMIJENJEN", f)
print("u gitu bez sigila u manifestu:", len(bez_sigila))
for f in bez_sigila[:20]:
    print("  BEZ SIGILA", f)
print("qp = 1")