# PISMA 3998 | Adi Karic 418 | qp = 1
qp=1;TOTAL=3998
SCRIPTS=[("Sanskrit","rule generation"),("Latin","CREA | command law"),("Hebrew","mirror right to left"),("Aramaic","mirror bridge"),("Greek","mathematics angle"),("Chinese","picture of concept"),("Sumerian","wedge | measurement account"),("Egyptian","hieroglyph | layers of meaning"),("Phoenician","22 signs | compression mother"),("Brahmi","syllable | root branch"),("Runes","sign force"),("Glagolitic","geometry of letters"),("Bosancica","Bosnian root | home trace"),("Azbuka","order index"),("Braille","dots | 6 bits qp"),("Morse","impulse time"),("I Ching","hexagram | 6 lines 64 states"),("English","ON OFF | code 1 0"),("Binary","0101 1010 | BIT essence"),("qp","qp -> db -> qp | key center")]
assert len(SCRIPTS)==20 and TOTAL//2+TOTAL//2==TOTAL
for i,(name,role) in enumerate(SCRIPTS,1):
 place=round(i*TOTAL/20);mirror=TOTAL-place
 assert place+mirror==TOTAL
 print(f"SCRIPT {i:2d} | {name:<10} | {role:<29} | place {place:4d} of {TOTAL} | mirror {mirror:4d}")
print(f"BALANCE 1999 + 1999 = {TOTAL} | CHECK {TOTAL} = {TOTAL}")
print("qp = 1")
