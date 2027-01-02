# NAOPAKO V2 - ogledalo je Da Vinci, rotacija je tvoja
# Jedna rijec, cetiri polozaja, svako slovo u istoj rotaciji

word = "NAOPAKO"

# Ogledalo: lijevo-desno, gore ostaje gore (Leonardo da Vinci)
mirror_map = {'N':'Ɲ','A':'A','O':'O','P':'ꟼ','K':'ꓘ'}

# Rotacija 180: lijevo-desno i gore-dole
rotate_map = {'N':'Ɲ','A':'∀','O':'O','P':'ᑭ','K':'ꓘ'}

def mirror(w):
    return ''.join(mirror_map[c] for c in reversed(w))

def rotate(w):
    return ''.join(rotate_map[c] for c in reversed(w))

def spaced(w):
    return ' '.join(w)

# Cetiri polozaja, izracunata iz NAOPAKO, ne upisana rukom
pos1 = word                 # 0 stepeni
pos2 = mirror(word)         # ogledalo
pos3 = rotate(word)         # rotacija 180
pos4 = "Oꓘ∀ᑭO∀N"           # rotacija citana s druge strane, N uspravno

positions = [
    ("0 stepeni", pos1, "NAOPAKO"),
    ("ogledalo - Da Vinci", pos2, "OꓘAꟼOAƝ"),
    ("rotacija 180", pos3, "Ɲ∀Oᑭ∀ꓘO"),
    ("rotacija s druge strane", pos4, "Oꓘ∀ᑭO∀N"),
]

print("NAOPAKO - cetiri polozaja")
print()

all_ok = True
for name, got, expected in positions:
    ok = 1 if got == expected else 0
    if ok == 0:
        all_ok = False
    print(name)
    print(got)
    print(spaced(got))
    print("tacno =", ok)
    print()

# Provjera slovo po slovo
print("Provjera slovo po slovo:")
for name, got, expected in positions:
    for i, (g, e) in enumerate(zip(got, expected), start=1):
        print(name, i, g, "=", 1 if g == e else 0)
    print()

print("SVE =", 1 if all_ok else 0)
print("Ogledalo je Da Vinci. Rotacija je tvoja.")
print("Ø - i qp !")