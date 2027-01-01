# FULL ROOT QVANTUM 0101/1010 qp = 1
# plod_14_napravi51.py master50 -> master51 plitko
with open("plod_14_master50_jedno_kolo.py",
          encoding="utf-8") as f:
    linije = f.readlines()
izlaz = []
preskoci_sljedecu = False
uklonjeno = 0
for linija in linije:
    s = linija.strip()
    if preskoci_sljedecu:
        preskoci_sljedecu = False
        uklonjeno += 1
        continue
    if s.startswith("t = twirl.get"):
        uklonjeno += 1
        continue
    if s in ('if "x" in t:', 'if "z" in t:'):
        preskoci_sljedecu = True
        uklonjeno += 1
        continue
    linija = linija.replace("master50", "master51")
    linija = linija.replace("MASTER50", "MASTER51")
    linija = linija.replace("jedno_kolo", "plitko")
    linija = linija.replace("JEDNO KOLO", "PLITKO KOLO")
    linija = linija.replace(
        '"SEGMENT TWIRLING seed 418 veza"',
        '"SEGMENT TWIRLING PLAN seed 418 veza"')
    izlaz.append(linija)
tekst = "".join(izlaz)
tekst = tekst.replace(
    'print("SEGMENT TWIRLING PLAN seed 418 veza", len(twirl))',
    'print("SEGMENT TWIRLING PLAN seed 418 veza", '
    'len(twirl), "vrata van kola, plan za sampler")')
with open("plod_14_master51_plitko.py", "w",
          encoding="utf-8") as f:
    f.write(tekst)
print("FULL ROOT QVANTUM 0101/1010 qp = 1")
print("napravljeno plod_14_master51_plitko.py")
print("uklonjeno twirling linija", uklonjeno)
print("ocekivano 9")