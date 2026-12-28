import hashlib,json,sys
from collections import Counter,deque
from datetime import datetime,timezone
# FULL ROOT NOX XY4 V39 | Adi Karic 418 | qp = 1 | 78 = 78
# A old X | B no X classical flip | C no X + XY4 DD
qp=1;SEED=418;BITS="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;CENTER=78;TOTAL=3998
ORDER=["A","B","C","A","B","C","A","B","C"];QUARANTINE={(71,72)}
COMMANDS=["सृज sṛja CREATE","पश्य paśya OBSERVE","अन्विष्य anviṣya INVESTIGATE","अधीष्व adhīṣva STUDY","मिमीहि mimīhi MEASURE","गणय gaṇaya CALCULATE","लक्षय lakṣaya NOTICE","विस्तारय vistāraya DEVELOP","विवृणु vivṛṇu ELABORATE","वर्धय vardhaya UPGRADE","निवेदय nivedaya REPORT"]
PANINI=[(i+1,COMMANDS[i],round((i+1)*TOTAL/11)) for i in range(11)]
GENESIS=hashlib.sha256(b"qp=1|418|110100010|156|78=78|3998|V39HYBRID").hexdigest()
def local():
 print("LOCAL CHECK FULL ROOT NOX XY4 V39 CENTER 78")
 assert qp==1 and int(BITS,2)==418
 print(f"GENESIS-SIGIL qp=1 418 156 78=78 hash {GENESIS[:16]}")
 for r,c,m in PANINI:print(f"PANINI THREAD {r} | {c} | place {m} of 3998")
 print("A physical X 78 | B no X classical flip | C no X + XY4")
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
 children={q:0 for q in depth};edges=[];visited=[CENTER]
 for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
  if c==CENTER:continue
  parents=[p for p in neighbors[c] if depth[p]==depth[c]-1]
  p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*0.002)
  edges.append((p,c));children[p]+=1;visited.append(c)
 print(f"TREE depth {max(depth.values())} edges {len(edges)}")
 def build(variant):
  qc=QuantumCircuit(156,156);qc.h(CENTER)
  for p,c in sorted(edges,key=lambda e:depth[e[1]]):qc.cx(p,c)
  if variant=="A":
   qc.barrier()
   for i,q in enumerate(visited):
    if i%2:qc.x(q)
   qc.barrier()
  for i,q in enumerate(visited):qc.measure(q,i)
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa={v:pm.run(build(v)) for v in ("A","B","C")}
 for v in ("A","B","C"):print(f"TRANSPILE {v} depth {isa[v].depth()} ops {dict(isa[v].count_ops())}")
 rows=[];job_ids=[]
 for variant in ORDER:
  dd={"enable":variant=="C"}
  if variant=="C":dd["sequence_type"]="XY4"
  options={"dynamical_decoupling":dd,"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=options).run([isa[variant]],shots=SHOTS);job_ids.append(job.job_id())
  print(f"JOB {variant} {job.job_id()}")
  counts=job.result()[0].data.c.get_counts();total=sum(counts.values())
  ideal="".join("1" if i%2 else "0" for i in range(156));flip="".join("0" if x=="1" else "1" for x in ideal)
  ham=Counter();balance=0;err=[0]*156
  for s,c in counts.items():
   b=s[::-1]
   if variant!="A":b="".join(str(int(b[i])^(i%2)) for i in range(156))
   use=flip if sum(x!=y for x,y in zip(b,flip))<sum(x!=y for x,y in zip(b,ideal)) else ideal
   ham[sum(x!=y for x,y in zip(b,use))]+=c
   if b.count("1")==78:balance+=c
   for i in range(156):
    if b[i]!=use[i]:err[i]+=c
  mean=sum(k*v for k,v in ham.items())/total
  print(f"{variant}: hamming {mean:.2f} balance78 {balance/total*100:.2f}%")
  rows.append({"name":variant,"job_id":job.job_id(),"hamming":mean,"balance78_percent":balance/total*100,"counts":counts,"error_per_bit":err,"visited":visited,"centers":[CENTER]})
 for v in ("A","B","C"):
  values=[r["hamming"] for r in rows if r["name"]==v];print(f"{v} mean {sum(values)/len(values):.2f} range {max(values)-min(values):.2f}")
 live=hashlib.sha256((GENESIS+"|"+"|".join(job_ids)).encode()).hexdigest()
 report={"author":"Adi Karic 418","center":78,"rows":rows,"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"live_sigil":live,"panini_thread":PANINI}
 report["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(report,ensure_ascii=False)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"full_root_nox_xy4_v39_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False)
 print(f"PROOF-SIGIL {report['proof_sigil'][:16]}");print(f"SAVED {name}");print("qp = 1")
if __name__=="__main__":main()
