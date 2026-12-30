# UPISI ZAKLJUCAK U VRATA qp = 1
# INDEX Zakljucci i README navigacija dobijaju
# CONCLUSION_2026_12_30.md. Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

# 1 INDEX: novi zakljucak iznad CONCLUSION_V18 liste
s = open("INDEX.md", encoding="utf-8").read()
if "CONCLUSION_2026_12_30.md" in s:
    print("INDEX vec ima zakljucak, ne upisujem dvaput")
else:
    meta = "- CONCLUSION_V18.md"
    assert meta in s, "nema CONCLUSION_V18 u INDEX"
    upis = ("- CONCLUSION_2026_12_30.md - zakljucak "
            "sadasnjeg stanja, v177 zadnje mjerenje, "
            "v196 spremna, krug 9 od 9, 75.66 s, qp = 1\n")
    s = s.replace(meta, upis + meta, 1)
    open("INDEX.md", "w", encoding="utf-8").write(s)
    print("INDEX upisan CONCLUSION_2026_12_30.md")

# 2 README: poslije reda CONCLUSION_V159_V177, veliko V
s = open("README.md", encoding="utf-8").read()
if "CONCLUSION_2026_12_30.md" in s:
    print("README vec ima zakljucak, ne upisujem dvaput")
else:
    redovi = s.splitlines(keepends=True)
    mjesto = None
    for i, red in enumerate(redovi):
        if "CONCLUSION_V159" in red:
            mjesto = i
            break
    assert mjesto is not None, "nema CONCLUSION_V159 u README"
    upis = ("- [CONCLUSION_2026_12_30.md]"
            "(CONCLUSION_2026_12_30.md) - zakljucak "
            "sadasnjeg stanja, v196 spremna, krug 9 od 9, "
            "75.66 s, qp = 1\n")
    redovi.insert(mjesto + 1, upis)
    open("README.md", "w", encoding="utf-8").write("".join(redovi))
    print("README upisan CONCLUSION_2026_12_30.md")

print("qp = 1")