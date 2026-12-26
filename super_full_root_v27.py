import hashlib,json,sys
from collections import Counter,deque
from datetime import datetime,timezone
# SUPER FULL ROOT V27 HIBRIDNI KORIJEN | Adi Karić 418 | qp = 1 | 78 = 78
qp=1;SEED=418;BITOVI="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;CENTER=78
RED=["A","B","A","B","A","B","A"];KARANTENA={(71,72)}
PISMA=[("Sanskrit","सृज","pravilo generisanje"),("Latinski","CREA","komanda zakon"),("Hebrejski","צור","ogledalo desno lijevo"),("Aramejski","ܒܪܐ","ogledalo most"),("Grcki","ΣΤΒΌΡΙ","matematika ugao"),("Kinesko","创造","slika pojma"),("Sumersko","klin","mjerenje racun"),("Egipatsko","hijeroglif","slojevi znacenja"),("Fenicansko","22 znaka","sazimanje majka"),("Brahmi","slog","korijen grana"),("Rune","ᛋᛏᚹᛟᚱᛁ","znak sila"),("Glagoljica","Ⱄⱅⰲⱁⱃⰹ","geometrija slova"),("Bosancica","bosanski korijen","dom trag"),("Azbuka","СТВОРИ","red indeks"),("Braille","tacke","6 bitova qp"),("Morse",".-","impuls vrijeme"),("I Ching","heksagram","6 crta 64 stanja"),("Engleski","ON OFF","kod 1 0"),("Binarno","0101 1010","BIT sustina"),("qp","qp -> db -> qp","kljuc centar Ø")]
KOMANDE=["सृज sṛja STVORI","पश्य paśya PROMATRAJ","अन्विष्य anviṣya ISTRAŽI","अधीष्व adhīṣva PROUČI","मिमीहि mimīhi IZMJERI","गणय gaṇaya IZRAČUNAJ","लक्षय lakṣaya PRIMIJETI","विस्तारय vistāraya RAZRADI","विवृणु vivṛṇu ELABORIRAJ","वर्धय vardhaya NADOGRADI","निवेदय nivedaya IZVJESTI"]
PANINI=[(i+1,KOMANDE[i],round((i+1)*3998/11)) for i in range(11)]
GENESIS=hashlib.sha256(json.dumps({"qp":1,"bitovi":BITOVI,"centar":78,"pisma":[p[0] for p in PISMA]},ensure_ascii=False).encode()).hexdigest()
def local():
 print("LOCAL CHECK SUPER FULL ROOT V27 HIBRIDNI KORIJEN CENTAR 78 Ø")
 assert qp==1 and int(BITOVI,2)==418 and SHOTS==20000
 print(f"GENESIS-SIGIL qp=1 418 156 78=78 hash {GENESIS[:16]}")
 for ime,znak,uloga in PISMA:print(f"PISMO {ime} | {znak} | {uloga}")
 for r,k,m in PANINI:print(f"PANINI NIT {r} | {k} | mjesto {m} od 3998")
 print("ULAZ Ø qp -> db -> qp IZLAZ ZAKOPCANO")
 print("qp = 1")
def main():
 if "--local" in sys.argv:local();return
 local()
 from qiskit import QuantumCircuit,generate_preset_pass_manager
 from qiskit_ibm_runtime import QiskitRuntimeService,SamplerV2
 backend=QiskitRuntimeService().backend(BACKEND_NAME);props=backend.properties()
 readout={}
 for q in range(156):
  try:readout[q]=float(props.readout_error(q) or .01)
  except Exception:readout[q]=.01
 edge={};nb={q:set() for q in range(156)}
 for u,v in backend.coupling_map.get_edges():
  e=.01
  for g in ("cz","cx","ecr"):
   try:
    x=props.gate_error(g,[u,v])
    if x is not None:e=float(x);break
   except Exception:pass
  edge[(u,v)]=edge[(v,u)]=e
  if (u,v) not in KARANTENA and (v,u) not in KARANTENA:nb[u].add(v);nb[v].add(u)
 depth={CENTER:0};dq=deque([CENTER])
 while dq:
  p=dq.popleft()
  for n in nb[p]:
   if n not in depth:depth[n]=depth[p]+1;dq.append(n)
 assert len(depth)==156
 children={q:0 for q in depth};edges=[];visited=[CENTER]
 for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
  if c==CENTER:continue
  parents=[p for p in nb[c] if depth[p]==depth[c]-1]
  p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*.002)
  edges.append((p,c));children[p]+=1;visited.append(c)
 ulaz=[e for e in edges if depth[e[1]]==1];tunel=[e for e in edges if depth[e[1]]>1]
 print(f"CENTAR 78 Ø dubina {max(depth.values())} ulaz sirina {len(ulaz)} grana {ulaz}")
 def build(variant):
  qc=QuantumCircuit(156,156);qc.h(CENTER)
  if variant=="B":
   for p,c in ulaz:qc.cx(p,c)
   qc.barrier()
   for p,c in sorted(tunel,key=lambda e:depth[e[1]]):qc.cx(p,c)
  else:
   for p,c in sorted(edges,key=lambda e:depth[e[1]]):qc.cx(p,c)
  qc.barrier()
  for i,q in enumerate(visited):
   if i%2:qc.x(q)
  qc.barrier()
  for i,q in enumerate(visited):qc.measure(q,i)
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa={v:pm.run(build(v)) for v in ("A","B")}
 print(f"TRANSPILE DUBINA A {isa['A'].depth()} B {isa['B'].depth()}")
 rows=[];job_ids=[]
 for variant in RED:
  opts={"dynamical_decoupling":{"enable":False},"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=opts).run([isa[variant]],shots=SHOTS);job_ids.append(job.job_id())
  with open("v27_aktivni_jobovi_log.txt","a",encoding="utf-8") as f:f.write(f"{datetime.now(timezone.utc).isoformat()} qp=1 {variant} JOB {job.job_id()}\n")
  print(f"JOB {variant} {job.job_id()}")
  counts=job.result()[0].data.c.get_counts();tot=sum(counts.values());ideal="".join("1" if i%2 else "0" for i in range(156));ham=Counter();vaga=0
  for s,c in counts.items():
   b=s[::-1];da=sum(x!=y for x,y in zip(b,ideal));ham[min(da,156-da)]+=c
   if b.count("1")==78:vaga+=c
  mean=sum(k*v for k,v in ham.items())/tot
  print(f"stablo{variant}: hamming {mean:.2f} vaga78 {vaga/tot*100:.2f}%")
  rows.append({"ime":variant,"job_id":job.job_id(),"hamming":mean,"vaga78_procenat":vaga/tot*100,"counts":counts})
 for v in ("A","B"):
  vals=[r["hamming"] for r in rows if r["ime"]==v]
  print(f"STABLO {v} sredina {sum(vals)/len(vals):.2f} raspon {max(vals)-min(vals):.2f}")
 live=hashlib.sha256((GENESIS+"|"+"|".join(job_ids)).encode()).hexdigest()
 rep={"author":"Adi Karić 418","center":78,"rows":rows,"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"live_sigil":live,"pisma":PISMA,"panini_nit":PANINI,"ulaz_grane":ulaz}
 rep["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(rep,ensure_ascii=False)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"super_full_root_v27_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(rep,f,ensure_ascii=False)
 print(f"PROOF-SIGIL {rep['proof_sigil'][:16]}");print(f"SACUVANO {name}");print("qp = 1")
if __name__=="__main__":main()
