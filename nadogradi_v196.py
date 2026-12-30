# NADOGRADI V196 qp = 1
# Mijenja samo kopiju adi_v196_teret_puls.py.
# Kolo se ne dira. Svaka izmjena se provjerava.
from pathlib import Path

qp = 1
print("qp =", qp)

put = Path("adi_v196_teret_puls.py")
tekst = put.read_text(encoding="utf-8")

izmjene = [
    ("FULL ROOT V85 156 KUBITA",
     "FULL ROOT V196 TERET PULS 156 KUBITA"),
    ("|V85|156|A38-23|NOH24",
     "|V196|156|A38-23|NOH24"),
    ('"version":"V85"',
     '"version":"V196"'),
    ('name=f"adi_v85_{stamp}.json"',
     'name=f"adi_v196_{stamp}.json"'),
]

for staro, novo in izmjene:
    broj = tekst.count(staro)
    print(staro, "nadjeno", broj)
    assert broj >= 1, staro
    tekst = tekst.replace(staro, novo)

veza = '''report["veza"]={
 "coupling":{str(q):sorted(neighbors[q]) for q in range(N_QUBITS)},
 "readout":{str(q):readout[q] for q in range(N_QUBITS)},
 "edge_error":{f"{a}-{b}":edge[(a,b)] for (a,b) in sorted(edge)},
 "maps":{v:{"depth":maps[v][0],
            "owner":{str(q):maps[v][1][q] for q in range(N_QUBITS)},
            "owner_center":{str(q):CENTERS[v][maps[v][1][q]] for q in range(N_QUBITS)},
            "edges":maps[v][2],
            "members":maps[v][3],
            "centers":CENTERS[v]} for v in ("B","C")},
 "puls":{"0101_snaga_iz_v85":74.2412,"1010_snaga_iz_v85":74.6592,
         "razlika":0.4180,"vaga":"78|0|78","qp":1}}
'''

sidro = "proof_rows="
broj = tekst.count(sidro)
print(sidro, "nadjeno", broj)
assert broj == 1
tekst = tekst.replace(sidro, veza + " " + sidro)
put.write_text(tekst, encoding="utf-8")
print("adi_v196_teret_puls.py nadogradjena")
print("qp = 1")
