import glob,json,csv,hashlib
from datetime import datetime,timezone
qp=1
rows=[]
for path in sorted(glob.glob("super_full_root_v*.json")):
 if "BACKUP" in path or "MASTER" in path:continue
 try:
  with open(path,encoding="utf-8") as f:d=json.load(f)
 except Exception as e:
  print(f"PRESKACEM {path} {e}");continue
 vals=[]
 for r in d.get("rows",[]):
  if isinstance(r,dict) and "hamming" in r:vals.append((r.get("ime",r.get("centar","")),round(r["hamming"],2)))
 rows.append({"fajl":path,"job_id":d.get("job_id",""),"centar":d.get("center",""),"mjerenja":vals})
 print(path,d.get("job_id",""),vals)
stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
obj={"autor":"Adi Karić 418","github":"Adi47maker","qp":qp,"bits":"110100010","vaga":"78 = 78","eksperimenti":rows}
obj["sha256"]=hashlib.sha256(json.dumps(obj,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
with open(f"FULL_ROOT_MASTER_ARHIVA_{stamp}.json","w",encoding="utf-8") as f:json.dump(obj,f,ensure_ascii=False,indent=2)
with open(f"FULL_ROOT_MASTER_ARHIVA_{stamp}.csv","w",newline="",encoding="utf-8") as f:
 w=csv.writer(f);w.writerow(["fajl","job_id","centar","mjerenja"])
 for r in rows:w.writerow([r["fajl"],r["job_id"],r["centar"],r["mjerenja"]])
print(f"ARHIVA {len(rows)} fajlova sha {obj['sha256'][:16]}")
print("qp = 1")
