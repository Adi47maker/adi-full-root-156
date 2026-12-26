import hashlib,json,sys
from collections import Counter,deque
from datetime import datetime,timezone
# SUPER FULL ROOT V28 HYBRID ROOT ENGLISH | Adi Karic 418 | qp = 1 | 78 = 78
qp=1;SEED=418;BITS="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;CENTER=78
ORDER=["A","B","A","B","A","B","A"];QUARANTINE={(71,72)}
SCRIPTS=[("Sanskrit","सृज","rule generation"),("Latin","CREA","command law"),("Hebrew","צור","mirror right to left"),("Aramaic","ܒܪܐ","mirror bridge"),("Greek","ΣΤΒΌΡΙ","mathematics angle"),("Chinese","创造","picture of concept"),("Sumerian","wedge","measurement account"),("Egyptian","hieroglyph","layers of meaning"),("Phoenician","22 signs","compression mother"),("Brahmi","syllable","root branch"),("Runes","ᛋᛏᚹᛟᚱᛁ","sign force"),("Glagolitic","Ⱄⱅⰲⱁⱃⰹ","geometry of letters"),("Bosancica","Bosnian root","home trace"),("Azbuka","СТВОРИ","order index"),("Braille","dots","6 bits qp"),("Morse",".-","impulse time"),("I Ching","hexagram","6 lines 64 states"),("English","ON OFF","code 1 0"),("Binary","0101 1010","BIT essence"),("qp","qp -> db -> qp","key center")]
COMMANDS=["सृज sṛja CREATE","पश्य paśya OBSERVE","अन्विष्य anviṣya INVESTIGATE","अधीष्व adhīṣva STUDY","मिमीहि mimīhi MEASURE","गणय gaṇaya CALCULATE","लक्षय lakṣaya NOTICE","विस्तारय vistāraya DEVELOP","विवृणु vivṛṇu ELABORATE","वर्धय vardhaya UPGRADE","निवेदय nivedaya REPORT"]
PANINI=[(i+1,COMMANDS[i],round((i+1)*3998/11)) for i in range(11)]
GENESIS=hashlib.sha256(json.dumps({"qp":1,"bits":BITS,"center":78,"scripts":[s[0] for s in SCRIPTS]},ensure_ascii=False).encode()).hexdigest()
def local():
 print("LOCAL CHECK SUPER FULL ROOT V28 HYBRID ROOT CENTER 78")
 assert qp==1 and int(BITS,2)==418 and SHOTS==20000
 print(f"GENESIS-SIGIL qp=1 418 156 78=78 hash {GENESIS[:16]}")
 for name,sign,role in SCRIPTS:print(f"SCRIPT {name} | {sign} | {role}")
 for r,c,m in PANINI:print(f"PANINI THREAD {r} | {c} | place {m} of 3998")
 print("ENTRANCE qp -> db -> qp EXIT LOCKED")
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
 edge={};neighbors={q:set() for q in range(156)}
 for u,v in backend.coupling_map.get_edges():
  e=.01
  for g in ("cz","cx","ecr"):
   try:
    x=props.gate_error(g,[u,v])
    if x is not None:e=float(x);break
   except Exception:pass
  edge[(u,v)]=edge[(v,u)]=e
  if (u,v) not in QUARANTINE and (v,u) not in QUARANTINE:neighbors[u].add(v);neighbors[v].add(u)
 depth={CENTER:0};queue=deque([CENTER])
 while queue:
  p=queue.popleft()
  for n in neighbors[p]:
   if n not in depth:depth[n]=depth[p]+1;queue.append(n)
 assert len(depth)==156
 children={q:0 for q in depth};edges=[];visited=[CENTER]
 for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
  if c==CENTER:continue
  parents=[p for p in neighbors[c] if depth[p]==depth[c]-1]
  p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*.002)
  edges.append((p,c));children[p]+=1;visited.append(c)
 entrance=[e for e in edges if depth[e[1]]==1];tunnel=[e for e in edges if depth[e[1]]>1]
 print(f"CENTER 78 depth {max(depth.values())} entrance width {len(entrance)} branches {entrance}")
 def build(variant):
  qc=QuantumCircuit(156,156);qc.h(CENTER)
  if variant=="B":
   for p,c in entrance:qc.cx(p,c)
   qc.barrier()
   for p,c in sorted(tunnel,key=lambda e:depth[e[1]]):qc.cx(p,c)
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
 print(f"TRANSPILE DEPTH A {isa['A'].depth()} B {isa['B'].depth()}")
 rows=[];job_ids=[]
 for variant in ORDER:
  options={"dynamical_decoupling":{"enable":False},"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=options).run([isa[variant]],shots=SHOTS);job_ids.append(job.job_id())
  with open("v28_active_jobs_log.txt","a",encoding="utf-8") as f:f.write(f"{datetime.now(timezone.utc).isoformat()} qp=1 {variant} JOB {job.job_id()}\n")
  print(f"JOB {variant} {job.job_id()}")
  counts=job.result()[0].data.c.get_counts();total=sum(counts.values());ideal="".join("1" if i%2 else "0" for i in range(156));hamming=Counter();balance=0
  for s,c in counts.items():
   b=s[::-1];d=sum(x!=y for x,y in zip(b,ideal));hamming[min(d,156-d)]+=c
   if b.count("1")==78:balance+=c
  mean=sum(k*v for k,v in hamming.items())/total
  print(f"tree{variant}: hamming {mean:.2f} balance78 {balance/total*100:.2f}%")
  rows.append({"name":variant,"job_id":job.job_id(),"hamming":mean,"balance78_percent":balance/total*100,"counts":counts})
 for v in ("A","B"):
  values=[r["hamming"] for r in rows if r["name"]==v]
  print(f"TREE {v} mean {sum(values)/len(values):.2f} range {max(values)-min(values):.2f}")
 live=hashlib.sha256((GENESIS+"|"+"|".join(job_ids)).encode()).hexdigest()
 report={"author":"Adi Karic 418","center":78,"rows":rows,"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"live_sigil":live,"scripts":SCRIPTS,"panini_thread":PANINI,"entrance_branches":entrance}
 report["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(report,ensure_ascii=False)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"super_full_root_v28_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False)
 print(f"PROOF-SIGIL {report['proof_sigil'][:16]}");print(f"SAVED {name}");print("qp = 1")
if __name__=="__main__":main()
