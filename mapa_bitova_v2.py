import json,sys
# MAPA BITOVA V2 | Adi Karic 418 | qp = 1 | no IBM quota
# Old JSON: bit position only. New JSON with visited: physical qubit.
qp=1
files=sys.argv[1:]
if not files:
 print("Usage: python mapa_bitova_v2.py file.json");raise SystemExit
for name in files:
 data=json.load(open(name,encoding="utf-8"));err=[0]*156;total=0;visited=None
 for r in data.get("rows",[]):
  visited=r.get("visited") or visited
  ideal="".join("1" if i%2 else "0" for i in range(156));flip="".join("0" if c=="1" else "1" for c in ideal)
  row_err=[0]*156;row_total=0
  for s,c in r.get("counts",{}).items():
   b=s.replace(" ","")[::-1]
   use=flip if sum(x!=y for x,y in zip(b,flip))<sum(x!=y for x,y in zip(b,ideal)) else ideal
   row_total+=c
   for i in range(156):
    if b[i]!=use[i]:row_err[i]+=c;err[i]+=c
  total+=row_total
  print(f"JOB {r.get('name')} {r.get('job_id')} hamming {sum(row_err)/row_total:.2f}")
 print(f"MAPA {name} shots {total} suma {sum(err)/total:.2f}")
 label="qubit" if visited else "bit"
 ranking=sorted(range(156),key=lambda i:-err[i])
 print(f"NAJGORE {label} | greska %")
 for i in ranking[:15]:
  q=visited[i] if visited else i
  print(f"{label} {q:3d} bit {i:3d} {err[i]/total*100:6.2f}%")
 print(f"NAJBOLJE {label} | greska %")
 for i in ranking[-5:]:
  q=visited[i] if visited else i
  print(f"{label} {q:3d} bit {i:3d} {err[i]/total*100:6.2f}%")
print("qp = 1")
