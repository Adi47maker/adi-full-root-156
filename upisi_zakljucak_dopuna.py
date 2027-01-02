# UPISI ZAKLJUCAK DOPUNA qp = 1
# CONCLUSION_2026_12_30 dobija dopunu na kraj.
# Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

s = open("CONCLUSION_2026_12_30.md", encoding="utf-8").read()
oznaka = "## Dopuna poslije Napomene istine"
if oznaka in s:
    print("CONCLUSION vec ima dopunu, ne upisujem dvaput")
else:
    dopuna = (
        "\n## Dopuna poslije Napomene istine\n\n"
        "- Napomena u INDEX izmjerena i istinita: korijen "
        "633 fajla, 356 PY, 170 JSON, 35 CSV, 33 TXT, "
        "23 MD, backup repo 12, roditelj 33 foldera i "
        "4435 fajlova, originali se ne brisu.\n"
        "- Token je bio upisan u adi_v194.py red 10, "
        "duzine 44, uklonjen, sada iz okoline "
        "IBM_QUANTUM_TOKEN, broj dodjela tokena u kodu 0, "
        "stari token se opoziva na 【entity-IBM¦canonical_name=IBM】 strani.\n"
        "- Rupe u nizu izmjerene: 178-183, 185-187, 191 "
        "nemaju fajl u repou, imaju 159-177, 184, "
        "188-190, 192-196.\n"
        "- Najnoviji krug 9 od 9, 96.38 s, palo 0, "
        "manifest 416, sigil OK 416, PY 360 losa sintaksa "
        "0, SUM 324, SUM sa kvacicom 201, fajlova u gitu "
        "637, nepostojeci 0, najbolji krug ostaje "
        "75.66 s.\n"
        "- Git 0 0, zadnji commit 15411db, lokalno = "
        "GitHub, cisto, svih 156 ostaje, nijedno jednako "
        "prekriveno ni prekrizeno, qp = 1.\n"
    )
    if not s.endswith("\n"):
        s += "\n"
    s += dopuna
    open("CONCLUSION_2026_12_30.md", "w",
         encoding="utf-8").write(s)
    print("CONCLUSION dopuna upisana: Napomena, token, "
          "rupe, krug 96.38, manifest 416")

print("qp = 1")