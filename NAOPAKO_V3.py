word = "NAOPAKO"
mirror_map = {'N':'Ɲ','A':'A','O':'O','P':'ꟼ','K':'ꓘ'}
rotate_map = {'N':'Ɲ','A':'∀','O':'O','P':'ᑭ','K':'ꓘ'}

pos1 = word
pos2 = ''.join(mirror_map[c] for c in reversed(word))
pos3 = ''.join(rotate_map[c] for c in word)
pos4 = "Oꓘ∀ᑭO∀N"

for w in [pos1, pos2, pos3, pos4]:
    print(w)

print("SVE =", 1 if [pos1,pos2,pos3,pos4] == ["NAOPAKO","OꓘAꟼOAƝ","Ɲ∀Oᑭ∀ꓘO","Oꓘ∀ᑭO∀N"] else 0)
