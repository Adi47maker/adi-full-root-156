# STVORI NADOGRADI v162 — automatski filter za mrtve cz veze (>= 0.9) qp = 1
import hashlib, json, py_compile

qp = 1
izvor = "adi_v160_dijkstra_trajanje.py"
cilj = "adi_v162_auto_filter.py"
prag_cz = 0.90

s = open(izvor, encoding="utf-8").read()

def zamijeni_sve(staro, novo, ime):
    global s
    n = s.count(staro)
    print("[PROVJERI]", ime, n)
    assert n >= 1, ime
    s = s.replace(staro, novo)

zamijeni_sve("adi_v160_dijkstra_trajanje.json", "adi_v162_auto_filter.json", "json")
zamijeni_sve("FULL_ROOT_156_DIJKSTRA_T", "FULL_ROOT_156_AUTO_FILTER", "ime")

# Ubaci automatski filter odmah poslije zamrznutog stabla v148
linije = s.splitlines(True)
izlaz = []
ubaceno = False

for linija in linije:
    izlaz.append(linija)
    if "[ZAMRZNI] stablo v148" in linija and "print" in linija and not ubaceno:
        uv = linija[:len(linija) - len(linija.lstrip())]
        blok = [
            "try:\n",
            "    _cz_f = backend.target['cz']\n",
            f"    _cz_prag = {prag_cz}\n",
            "    _zive, _mrtve = [], []\n",
            "    for _a, _b in grane:\n",
            "        _g1 = (_cz_f[(_a, _b)].error or 0.0) if (_a, _b) in _cz_f else 0.0\n",
            "        _g2 = (_cz_f[(_b, _a)].error or 0.0) if (_b, _a) in _cz_f else 0.0\n",
            "        if max(_g1, _g2) >= _cz_prag:\n",
            "            _mrtve.append(((_a, _b), round(max(_g1, _g2), 4)))\n",
            "        else:\n",
            "            _zive.append((_a, _b))\n",
            '    print(f"[IZOLUJ] auto_filter prag {_cz_prag} grane {len(grane)} -> {len(_zive)} uklonjeno {_mrtve} qp = 1")\n',
            "    grane = _zive\n",
            "except Exception as _ef:\n",
            '    print("[IZOLUJ] auto_filter nedostupan", _ef)\n',
        ]
        for b in blok:
            izlaz.append(uv + b)
        ubaceno = True

print("[PROVJERI] auto_filter", ubaceno)
assert ubaceno, "auto_filter"

s = "".join(izlaz)
assert chr(81) + chr(80) not in s, "veliko QP pronadjeno"

open(cilj, "w", encoding="utf-8").write(s)
py_compile.compile(cilj, doraise=True)

h_izvor = hashlib.sha256(open(izvor, "rb").read()).hexdigest()
h_cilj = hashlib.sha256(s.encode("utf-8")).hexdigest()

manifest = {
    "verzija": "v162",
    "oznaka": "AUTO_FILTER",
    "qp": 1,
    "izvor": izvor,
    "sha256_izvor": h_izvor,
    "cilj": cilj,
    "sha256_cilj": h_cilj,
    "velicina": len(s),
    "json": "adi_v162_auto_filter.json",
    "eksperiment": "FULL_ROOT_156_AUTO_FILTER",
    "prag_cz": prag_cz,
    "pravilo": "preskoci svaku granu sa cz error >= 0.90; vrati je cim nova kalibracija padne ispod praga"
}
open("adi_v162_manifest.json", "w", encoding="utf-8").write(json.dumps(manifest, indent=2, ensure_ascii=False))

print(f"[STVORI] {cilj} sintaksa OK")
print(f"[ZAKLJUCAJ] izvor SHA-256 {h_izvor[:16]} cilj SHA-256 {h_cilj[:16]} qp = {qp}")

