# kvantno_kapije.py qp=1
# bit kubit, H X Z CNOT CZ, Bell, 01 i 10 isto vrijeme
import json
import hashlib
import math
import numpy as np

H = np.array([[1, 1], [1, -1]], dtype=complex) / math.sqrt(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
I = np.eye(2, dtype=complex)
CNOT = np.array([[1, 0, 0, 0],
                 [0, 1, 0, 0],
                 [0, 0, 0, 1],
                 [0, 0, 1, 0]], dtype=complex)
CZ = np.diag([1, 1, 1, -1]).astype(complex)

def pokazi(ime, stanje, oznake):
    print(ime)
    rezultati = []
    for oznaka, amplituda in zip(oznake, stanje):
        vjerovatnoca = abs(amplituda) ** 2
        print(" ", oznaka, "amplituda",
              round(amplituda.real, 4), round(amplituda.imag, 4),
              "vjerovatnoca", round(vjerovatnoca, 4))
        rezultati.append({"oznaka": oznaka,
                          "amplituda_real": amplituda.real,
                          "amplituda_imag": amplituda.imag,
                          "vjerovatnoca": vjerovatnoca})
    zbir = sum(abs(a) ** 2 for a in stanje)
    print("  zbir vjerovatnoca", round(zbir, 10))
    assert abs(zbir - 1) < 1e-10
    return rezultati

def main():
    print("KVANTNO KAPIJE qp=1")
    print("BIT 0 ili 1, jedno od dvoje")
    print("KUBIT alfa 0 plus beta 1, alfa kvadrat plus beta kvadrat = 1")
    nula = np.array([1, 0], dtype=complex)
    jedan = np.array([0, 1], dtype=complex)
    zapis = {"qp": 1}
    zapis["H_na_0"] = pokazi("H na 0 superpozicija", H @ nula, ["0", "1"])
    zapis["H_na_1"] = pokazi("H na 1 minus faza", H @ jedan, ["0", "1"])
    zapis["X_na_0"] = pokazi("X na 0 okret", X @ nula, ["0", "1"])
    zapis["Z_na_plus"] = pokazi("Z na plus daje minus",
                                 Z @ (H @ nula), ["0", "1"])
    zapis["HH_nazad"] = pokazi("H pa H nazad na 0",
                                H @ H @ nula, ["0", "1"])
    nula_nula = np.kron(nula, nula)
    bell = CNOT @ np.kron(H, I) @ nula_nula
    zapis["bell_00_11"] = pokazi("Bell H pa CNOT, 00 i 11",
                                  bell, ["00", "01", "10", "11"])
    stanje_01_10 = np.kron(I, X) @ bell
    zapis["stanje_01_10"] = pokazi("01 i 10 u isto vrijeme",
                                    stanje_01_10,
                                    ["00", "01", "10", "11"])
    minus = CZ @ np.kron(H, H) @ nula_nula
    zapis["CZ_plus_plus"] = pokazi("CZ na plus plus, minus na 11",
                                    minus, ["00", "01", "10", "11"])
    print("CNOT okrece drugi samo kad je prvi 1")
    print("CZ stavlja minus samo na 11, faza")
    print("Bell mjerenje: prvi odlucuje drugi, uvijek isti")
    print("01 10 mjerenje: uvijek razliciti, vaga")
    print("mjerenje rusi superpoziciju u jedan ishod")
    print("156 kubita stanja 2 na 156, ne moze se ispisati")
    print("2 na 156 log10", round(156 * math.log10(2), 2))
    zapis["stanja_156_log10"] = 156 * math.log10(2)
    zapis["fali_jos"] = ["stanja svih 118",
                         "DNK kod i proteini",
                         "entropija i strelica vremena"]
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("kvantno_kapije.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno kvantno_kapije.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()