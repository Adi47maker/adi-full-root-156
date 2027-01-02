import hashlib,json
# PISMA 3998 V2 | Adi Karic 418 | qp = 1
TOTAL_SCALE=3998;qp=1
SCRIPTS_3998=[("Sanskrit","rule generation"),("Latin","CREA | command law"),("Hebrew","mirror right to left"),("Aramaic","mirror bridge"),("Greek","ΣΤΒΟΡΙ | mathematics angle"),("Chinese","picture of concept"),("Sumerian","wedge | measurement account"),("Egyptian","hieroglyph | layers of meaning"),("Phoenician","22 signs | compression mother"),("Brahmi","syllable | root branch"),("Runes","sign force"),("Glagolitic","geometry of letters"),("Bosancica","Bosnian root | home trace"),("Azbuka","СТВОРИ | order index"),("Braille","dots | 6 bits qp"),("Morse",".- | impulse time"),("I Ching","hexagram | 6 lines 64 states"),("English","ON OFF | code 1 0"),("Binary","0101 1010 | BIT essence"),("qp","qp -> db -> qp | key center")]
def build_table(total_scale=TOTAL_SCALE):
 n=len(SCRIPTS_3998);left=total_scale//2;right=total_scale-left
 assert left+right==total_scale
 rows=[]
 for i,(name,role) in enumerate(SCRIPTS_3998,1):
  place=round(i*total_scale/n);mirror=total_scale-place
  assert place+mirror==total_scale
  rows.append({"index":i,"script":name,"role":role,"place":place,"mirror":mirror})
 payload={"module":"pisma_3998","qp":qp,"total_scale":total_scale,"balance":f"{left} + {right} = {total_scale}","equality":f"{total_scale} = {total_scale}","rows":rows}
 payload["sigil_sha256"]=hashlib.sha256(json.dumps(payload,ensure_ascii=False,sort_keys=True).encode()).hexdigest()[:16]
 return payload
def print_table(data):
 total=data["total_scale"]
 print(f"MODULE pisma_3998 | {data['equality']} | qp = {qp}")
 for r in data["rows"]:print(f"SCRIPT {r['index']:2d} | {r['script']:<10} | {r['role']:<29} | place {r['place']:4d} of {total} | mirror {r['mirror']:4d}")
 print(f"BALANCE {data['balance']}");print(f"SIGIL {data['sigil_sha256']}");print("qp = 1")
if __name__=="__main__":print_table(build_table())
