import hashlib,json,sys
from collections import Counter,deque
from datetime import datetime,timezone
# FULL ROOT V38 ALL IN ONE | Adi Karic 418 | qp = 1 | 78 = 78
# A tree | B forest 6 | C base | same X, same shots, one hour
qp=1;SEED=418;BITS="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;CENTER=78;TOTAL=3998;K=6
ORDER=["A","B","C","A","B","C","A","B","C"];QUARANTINE={(71,72)}
COMMANDS=["सृज sṛja CREATE","पश्य paśya OBSERVE","अन्विष्य anviṣya INVESTIGATE","अधीष्व adhīṣva STUDY","मिमीहि mimīhi MEASURE","गणय gaṇaya CALCULATE","लक्षय lakṣaya NOTICE","विस्तारय vistāraya DEVELOP","विवृणु vivṛṇu ELABORATE","वर्धय vardhaya UPGRADE","निवेदय nivedaya REPORT"]
SCRIPTS=[("Sanskrit","rule generation"),("Latin","CREA | command law"),("Hebrew","mirror right to left"),("Aramaic","mirror bridge"),("Greek","ΣΤΒΟΡΙ | mathematics angle"),("Chinese","picture of concept"),("Sumerian","wedge | measurement account"),("Egyptian","hieroglyph | layers of meaning"),("Phoenician","22 signs | compression mother"),("Brahmi","syllable | root branch"),("Runes","sign force"),("Glagolitic","geometry of letters"),("Bosancica","Bosnian root | home trace"),("Azbuka","СТВОРИ | order index"),("Braille","dots | 6 bits qp"),("Morse",".- | impulse time"),("I Ching","hexagram | 6 lines 64 states"),("English","ON OFF | code 1 0"),("Binary","0101 1010 | BIT essence"),("qp","qp -> db -> qp | key center")]
PANINI=[(i+1,COMMANDS[i],round((i+1)*TOTAL/11)) for i in range(11)]
SCRIPT_ROWS=[(i+1,n,r,round((i+1)*TOTAL/20),TOTAL-round((i+1)*TOTAL/20)) for i,(n,r) in enumerate(SCRIPTS)]
GENESIS=hashlib.sha256(b"qp=1|418|110100010|156|78=78|3998|V38").hexdigest()
def local():
 print("LOCAL CHECK FULL ROOT V38 ALL IN ONE CENTER 78")
 assert qp==1 and int(BITS,2)==418 and all(p+m==TOTAL for _,_,_,p,m in SCRIPT_ROWS)
 print(f"GENESIS-SIGIL qp=1 418 156 78=78 3998 hash {GENESIS[:16]}")
 for r,c,m in PANINI:print(f"PANINI THREAD {r} | {c} | place {m} of 3998")
 for i,n,r,p,m in SCRIPT_ROWS:print(f"SCRIPT {i:2d} | {n:<10} | {r:<29} | place {p:4d} of 3998 | mirror {m:4d}")
 print("BALANCE 1999 + 1999 = 3998");print("qp = 1")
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
 def bfs(centers):
  depth={c:0 for c in centers};queue=deque(centers)
  while queue:
   p=queue.popleft()
   for n in neighbors[p]:
    if n not in depth:depth[n]=depth[p]+1;queue.append(n)
  return depth
 depth=bfs([CENTER]);children={q:0 for q in depth};edges_a=[];visited=[CENTER]
 for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
  if c==CENTER:continue
  parents=[p for p in neighbors[c] if depth[p]==depth[c]-1]
  p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*0.002)
  edges_a.append((p,c));children[p]+=1;visited.append(c)
 centers=[]
 for q in sorted(range(156),key=lambda q:readout[q]):
  if all(bfs([c]).get(q,99)>=6 for c in centers):centers.append(q)
  if len(centers)==K:break
 print(f"FOREST CENTERS {centers}")
 fdepth=bfs(centers);edges_b=[]
 for c in sorted(fdepth,key=lambda x:(fdepth[x],readout[x])):
  if c in centers:continue
  parents=[p for p in neighbors[c] if fdepth[p]==fdepth[c]-1]
  p=min(parents,key=lambda p:edge[(p,c)]+readout[c])
  edges_b.append((p,c))
 def build(variant):
  qc=QuantumCircuit(156,156)
  if variant=="A":
   qc.h(CENTER)
   for p,c in sorted(edges_a,key=lambda e:depth[e[1]]):qc.cx(p,c)
  elif variant=="B":
   for c in centers:qc.h(c)
   for p,c in sorted(edges_b,key=lambda e:fdepth[e[1]]):qc.cx(p,c)
  qc.barrier()
  for i,q in enumerate(visited):
   if i%2:qc.x(q)
  qc.barrier()
  for i,q in enumerate(visited):qc.measure(q,i)
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa={v:pm.run(build(v)) for v in ("A","B","C")}
 print(f"TRANSPILE DEPTH A tree {isa['A'].depth()} B forest {isa['B'].depth()} C base {isa['C'].depth()}")
 rows=[];job_ids=[]
 for variant in ORDER:
  options={"dynamical_decoupling":{"enable":False},"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=options).run([isa[variant]],shots=SHOTS);job_ids.append(job.job_id())
  print(f"JOB {variant} {job.job_id()}")
  counts=job.result()[0].data.c.get_counts();total=sum(counts.values());ideal="".join("1" if i%2 else "0" for i in range(156));flip="".join("0" if x=="1" else "1" for x in ideal);ham=Counter();balance=0;err=[0]*156
  for s,c in counts.items():
   b=s[::-1];use=ideal
   if variant!="C":use=flip if sum(x!=y for x,y in zip(b,flip))<sum(x!=y for x,y in zip(b,ideal)) else ideal
   ham[sum(x!=y for x,y in zip(b,use))]+=c
   if b.count("1")==78:balance+=c
   for i in range(156):
    if b[i]!=use[i]:err[i]+=c
  mean=sum(k*v for k,v in ham.items())/total
  print(f"{variant}: hamming {mean:.2f} balance78 {balance/total*100:.2f}%")
  rows.append({"name":variant,"job_id":job.job_id(),"hamming":mean,"balance78_percent":balance/total*100,"counts":counts,"error_per_bit":err,"visited":visited,"centers":centers if variant=="B" else [CENTER]})
 for v in ("A","B","C"):
  values=[r["hamming"] for r in rows if r["name"]==v];print(f"{v} mean {sum(values)/len(values):.2f} range {max(values)-min(values):.2f}")
 live=hashlib.sha256((GENESIS+"|"+"|".join(job_ids)).encode()).hexdigest()
 report={"author":"Adi Karic 418","center":78,"rows":rows,"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"live_sigil":live,"panini_thread":PANINI,"scripts_3998":SCRIPT_ROWS}
 report["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(report,ensure_ascii=False)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"full_root_v38_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False)
 print(f"PROOF-SIGIL {report['proof_sigil'][:16]}");print(f"SAVED {name}");print("qp = 1")
if __name__=="__main__":main()
