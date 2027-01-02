import glob,json,csv,hashlib,re,os
from datetime import datetime,timezone
qp=1
def key(f):
 m=re.search(r"_v(\d+)_",f);return (int(m.group(1)) if m else 999,f)
files=sorted([f for f in glob.glob("super_full_root_v*.json") if "BACKUP" not in f and "MASTER" not in f],key=key)
service=None
try:
 from qiskit_ibm_runtime import QiskitRuntimeService
 service=QiskitRuntimeService();print("IBM POVEZAN")
except Exception as e:print(f"IBM NIJE POVEZAN {e}")
rows=[]
for path in files:
 with open(path,encoding="utf-8") as f:d=json.load(f)
 vals=[]
 for r in d.get("rows",[]):
  if isinstance(r,dict) and "hamming" in r:vals.append([str(r.get("ime",r.get("centar",""))),round(r["hamming"],2)])
 status="LOKALNO";datum="";backend="ibm_fez"
 if service and d.get("job_id"):
  try:
   job=service.job(d["job_id"]);status=str(job.status());backend=job.backend().name
   if job.creation_date:datum=job.creation_date.isoformat()
  except Exception as e:status=f"IBM GREŠKA {type(e).__name__}"
 m=re.search(r"_v(\d+)_",path);ver=f"v{m.group(1)}" if m else "?"
 rows.append({"verzija":ver,"fajl":path,"job_id":d.get("job_id",""),"backend":backend,"status":status,"datum":datum,"centar":d.get("center",""),"mjerenja":vals})
 print(ver,path,d.get("job_id",""),status,vals)
stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
folder=f"GITHUB_EXPORT_ADI47MAKER_{stamp}";os.makedirs(folder,exist_ok=True)
obj={"autor":"Adi Karić 418","github":"Adi47maker","qp":qp,"bits":"110100010","vaga":"78 = 78","kubiti":156,"eksperimenti":rows}
obj["sha256"]=hashlib.sha256(json.dumps(obj,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
with open(os.path.join(folder,"FULL_ROOT_156Q_MASTER.json"),"w",encoding="utf-8") as f:json.dump(obj,f,ensure_ascii=False,indent=2)
with open(os.path.join(folder,"FULL_ROOT_156Q_TABELA.csv"),"w",newline="",encoding="utf-8") as f:
 w=csv.writer(f);w.writerow(["verzija","fajl","job_id","backend","status","datum","centar","mjerenja"])
 for r in rows:w.writerow([r["verzija"],r["fajl"],r["job_id"],r["backend"],r["status"],r["datum"],r["centar"],r["mjerenja"]])
with open(os.path.join(folder,"README.md"),"w",encoding="utf-8") as f:
 f.write("# FULL ROOT QVANTUM 0101/1010\n\n")
 f.write("- Autor: Adi Karić 418 | GitHub: Adi47maker\n")
 f.write("- qp = 1 | 110100010 = 418 | 78 = 78 | 156 kubita\n")
 f.write(f"- SHA-256: {obj['sha256']}\n\n")
 f.write("| Verzija | Job ID | Backend | Status | Centar |\n|---|---|---|---|---|\n")
 for r in rows:f.write(f"| {r['verzija']} | {r['job_id']} | {r['backend']} | {r['status']} | {r['centar']} |\n")
 f.write("\nCentar 78, dubina 16, sredina 39.71 u v18 istom jobu prema centru 89 sredina 40.57.\n\nqp = 1\n")
print(f"FOLDER {folder}")
print(f"FAJLOVA {len(rows)} SHA {obj['sha256']}")
print("qp = 1")
