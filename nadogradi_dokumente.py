# NADOGRADI DOKUMENTE qp = 1
# V196 ulazi u README, CHANGELOG, VEZE, ALATI.
# Mjerenje v177 ostaje zadnje mjerenje, V196 je skripta.
from pathlib import Path

qp = 1
print("qp =", qp)

def ubaci(fajl, sidro, novi_tekst, poslije=True):
    put = Path(fajl)
    tekst = put.read_text(encoding="utf-8")
    broj = tekst.count(sidro)
    print(fajl, "sidro nadjeno", broj)
    assert broj == 1, (fajl, sidro)
    if novi_tekst.strip() in tekst:
        print(fajl, "vec upisano, preskacem")
        return
    if poslije:
        tekst = tekst.replace(sidro, sidro + novi_tekst)
    else:
        tekst = tekst.replace(sidro, novi_tekst + sidro)
    put.write_text(tekst, encoding="utf-8")
    print(fajl, "upisano")

ubaci("README.md",
      "Prije toga: v176 kingston z=20.37, v173 i v174 fez BFS balans.",
      "\nNova skripta: adi_v196_teret_puls.py, kolo F B C F kao V85, "
      "centri A37 i A38, NO_H 24, u JSON snima vezu coupling, "
      "readout po kubitu, edge_error, depth, owner, owner_center, "
      "edges, members, puls 0101/1010 razlika 0.4180, vaga 78|0|78. "
      "Local provjera prosla, JOB nije poslan, qp = 1."
      "\nVeze svih segmenata: VEZE_SVI_SEGMENTI.md, mozak, srce, "
      "puls, teret, jezik, 【entity-Panini¦canonical_name=Panini】, Da Vinci, atom, molekula.")

ubaci("CHANGELOG.md",
      "## 2026-12-30",
      "\n- adi_v196_teret_puls.py napravljena od Adi_V85, kolo isto, "
      "u JSON snima coupling, readout po kubitu, edge_error, depth, "
      "owner, owner_center, edges, members, puls razlika 0.4180"
      "\n- VEZE_SVI_SEGMENTI.md: mozak, master mind, fles mozak, "
      "puls srce mozak 0101/1010, teret centra i vlasnik"
      "\n- Zdravlje svih 156 izmjereno iz v85 i v84, slabi centri "
      "bez H 112, 146, 113, 121, 130, 131, vaga greske lijevo "
      "2.36216 desno 4.725, nista prekriveno ni prekrizeno"
      "\n- Duplikati obrisani, dokaz 0 grupa duplikata, LICENSE, "
      "release v177")

ubaci("VEZE_SVI_SEGMENTI.md",
      "## Komanda koja sve veže",
      "## 12 V196 teret puls\n\n"
      "- adi_v196_teret_puls.py je kopija Adi_V85 kola F B C F, "
      "centri A37 i A38 centar 23, NO_H 24, puls 0101/1010, "
      "vaga 78|0|78, seed 418, shots 100000, ibm_kingston.\n"
      "- Novo je samo snimanje istine veze u JSON: coupling, "
      "readout po kubitu, edge_error, depth, owner, "
      "owner_center, edges, members, puls razlika 0.4180.\n"
      "- Local provjera prosla 2026-12-30, GENESIS "
      "5117bc0565840530, CODE fbab8a704fafc4c1, parent sigil "
      "0d8ba266f07c9b21 od V85, lanac nije prekinut.\n"
      "- Zadnje mjerenje ostaje v177, JOB za V196 nije poslan, "
      "kvota open-instance 0.00 RUs, ceka komandu, qp = 1.\n\n",
      poslije=False)

put = Path("ALATI.md")
tekst = put.read_text(encoding="utf-8")
dodatak = (
    "\n## Provjere i puls, 2026-12-30\n\n"
    "- provjeri_zdravlje_156.py, liste od 156 i vrijednosti zdravlja\n"
    "- zdravlje_svih_156.py, svaki kubit 0 do 155, B i C odvojeno od F\n"
    "- provjeri_redove.py, sta je svaki red F B C F\n"
    "- provjeri_slabih_8.py i provjeri_centre.py, slabi centri bez H\n"
    "- provjeri_teret.py i provjeri_owner.py, teret centra i vlasnik\n"
    "- puls_0101_1010.py, srce kuca 0101 pa 1010, razlika snage 0.4180\n"
    "- adi_v196_teret_puls.py, skripta koja snima vezu u JSON, qp = 1\n"
)
if "Provjere i puls" in tekst:
    print("ALATI.md vec upisano, preskacem")
else:
    put.write_text(tekst.rstrip() + "\n" + dodatak, encoding="utf-8")
    print("ALATI.md upisano")

print("qp = 1")