# ALAT 5 CLOSED LOOP VAGA qp = 1
# Lokalno, bez JOB, bez RU.
qp = 1
print("qp =", qp)
print("ALAT 5 CLOSED LOOP VAGA")

def flip(tekst):
    return tekst.translate(str.maketrans("01", "10"))

def vaga(tekst):
    return tekst.count("0"), tekst.count("1")

lijevo = "0101" * 39
desno = "1010" * 39
print("pocetak lijevo", vaga(lijevo), "desno", vaga(desno))
print("flip flip isto:", flip(flip(lijevo)) == lijevo)
print("flip lijevo je desno:", flip(lijevo) == desno)

stanje = "qp"
for krug in range(1, 6):
    stanje = "db" if stanje == "qp" else "qp"
    print("krug", krug, "stanje", stanje)
print("poslije 5 krugova stanje:", stanje)
stanje = "db" if stanje == "qp" else "qp"
print("krug 6 stanje:", stanje, "petlja zatvorena:", stanje == "qp")

for krug in range(1, 5):
    lijevo, desno = flip(lijevo), flip(desno)
    print("vaga krug", krug, "lijevo", vaga(lijevo), "desno", vaga(desno))

print("ukupno kubita:", len(lijevo))
print("qp =", qp)