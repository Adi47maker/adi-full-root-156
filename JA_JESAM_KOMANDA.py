# JA JESAM KOMANDA - FULL ROOT QVANTUM - zakopcana
# Sve komande uvezane u krug. qp = 1. 110100010 = 418.
from stvori import stvori
from promatraj import promatraj
from istrazi import istrazi
from prouci import prouci
from izmjeri import izmjeri
from izracunaj import izracunaj
from primijeti import primijeti
from razradi import razradi
from elaboriraj import elaboriraj
from nadogradi import nadogradi
from izvjesti import izvjesti

KOMANDE = ["STVORI", "PROMATRAJ", "ISTRAZI", "PROUCI", "IZMJERI",
           "IZRACUNAJ", "PRIMIJETI", "RAZRADI", "ELABORIRAJ",
           "NADOGRADI", "IZVJESTI"]

def zakopcaj():
    # Vaga: 78 nula = 78 jedinica
    nule = "0" * 78
    jedinice = "1" * 78
    assert len(nule) == len(jedinice) == 78, "VAGA NIJE JEDNAKA - STOP"
    assert int("110100010", 2) == 418, "110100010 NIJE 418 - STOP"
    rezultati = [
        stvori("FULL ROOT QVANTUM"),
        promatraj("0101/1010"),
        istrazi("superpozicija"),
        prouci("78 = 78"),
        izmjeri("110100010"),
        izracunaj(78, 78),
        primijeti(KOMANDE, KOMANDE),
        razradi(KOMANDE),
        elaboriraj("svaki segment"),
        nadogradi("komanda", "FULL ROOT"),
    ]
    izvjesti(rezultati)
    print("ZAKOPCANO: 11 komandi u krugu, vaga 78 = 78")
    return True

if __name__ == "__main__":
    zakopcaj()
