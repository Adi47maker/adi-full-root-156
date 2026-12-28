import hashlib,json,sys
from collections import Counter,deque
from datetime import datetime,timezone
# FULL ROOT CLONES V41 | Adi Karic 418 | qp = 1 | 78 = 78
# A 6 clones control | B 9 clones split bad regions | C 12 clones limit test
qp=1;SEED=418;BITS="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;CENTER=78
KS={"A":6,"B":9,"C":12};ORDER=["A","B","C","A","B","C","A","B","C"];QUARANTINE={(71,72)}
GENESIS=hashlib.sha256(b"qp=1|418|110100010|156|78=78|V41CLONES").hexdigest()
def local():
 print("LOCAL CHECK FULL ROOT CLONES V41 A6 B9 C12")
 assert qp==1 and int(BITS,2)==418
 print(f"GENESIS-SIGIL qp=1 418 156 78=78 hash {GENESIS[:16]}")
 print("Each clone: own center, own members, own flip, own hamming")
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
 def bfs(centers):
  depth={c:0 for c in centers};owner={c:i for i,c in enumerate(centers)};queue=deque(centers)
  while queue:
   p=queue.popleft()
   for n in sorted(neighbors[p],key=lambda x:readout[x]):
    if n not in depth:depth[n]=depth[p]+1;owner[n]=owner[p];queue.append(n)
  return depth,owner
 # visited order from tree center 78, fixed for all variants
 tdepth,_=bfs([CENTER]);visited=[CENTER];children={q:0 for q in tdepth}
 for c in sorted(tdepth,key=lambda x:(tdepth[x],readout[x])):
  if c==CENTER:continue
  parents=[p for p in neighbors[c] if tdepth[p]==tdepth[c]-1]
  p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*0.002);children[p]+=1;visited.append(c)
 def make(k):
  mind=6 if k==6 else 4 if k==9 else 3;centers=[]
  for q in sorted(range(156),key=lambda q:readout[q]):
   if all(bfs([c])[0].get(q,99)>=mind for c in centers):centers.append(q)
   if len(centers)==k:break
  depth,owner=bfs(centers);edges=[]
  for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
   if c in centers:continue
   parents=[p for p in neighbors[c] if depth[p]==depth[c]-1]
   p=min(parents,key=lambda p:edge[(p,c)]+readout[c]);edges.append((p,c))
  return centers,depth,owner,edges
 plans={}
 for v,k in KS.items():
  centers,depth,owner,edges=make(k);plans[v]=(centers,depth,owner,edges)
  print(f"{v} K {k} centers {centers}")
  for i,c in enumerate(centers):print(f" {v} CLONE {i+1} center {c} members {sum(1 for q in range(156) if owner[q]==i)}")
 def build(variant):
  centers,depth,owner,edges=plans[variant];qc=QuantumCircuit(156,156)
  for c in centers:qc.h(c)
  for p,c in sorted(edges,key=lambda e:depth[e[1]]):qc.cx(p,c)
  for i,q in enumerate(visited):qc.measure(q,i)
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa={v:pm.run(build(v)) for v in KS}
 for v in KS:print(f"TRANSPILE {v} K {KS[v]} depth {isa[v].depth()}")
 rows=[];job_ids=[]
 for variant in ORDER:
  centers,depth,owner,edges=plans[variant];k=KS[variant]
  options={"dynamical_decoupling":{"enable":False},"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=options).run([isa[variant]],shots=SHOTS);job_ids.append(job.job_id())
  print(f"JOB {variant} K{k} {job.job_id()}")
  counts=job.result()[0].data.c.get_counts();total=sum(counts.values())
  ideal="".join("1" if i%2 else "0" for i in range(156));flip="".join("0" if x=="1" else "1" for x in ideal)
  ham_total=0;balance=0;err=[0]*156;clone_ham=[0]*k;clone_flip=[0]*k
  idx_by_clone=[[i for i,q in enumerate(visited) if owner[q]==kk] for kk in range(k)]
  for s,c in counts.items():
   raw=s[::-1];b="".join(str(int(raw[i])^(i%2)) for i in range(156))
   if b.count("1")==78:balance+=c
   for kk in range(k):
    idx=idx_by_clone[kk];d0=sum(b[i]!=ideal[i] for i in idx);d1=sum(b[i]!=flip[i] for i in idx)
    use=flip if d1<d0 else ideal
    if d1<d0:clone_flip[kk]+=c
    clone_ham[kk]+=c*min(d0,d1);ham_total+=c*min(d0,d1)
    for i in idx:
     if b[i]!=use[i]:err[i]+=c
  mean=ham_total/total
  print(f"{variant} K{k}: hamming {mean:.2f} balance78 {balance/total*100:.2f}%")
  for kk in range(k):
   members=len(idx_by_clone[kk])
   print(f" CLONE {kk+1} center {centers[kk]} members {members} hamming {clone_ham[kk]/total:.2f} perbit {clone_ham[kk]/total/members*100:.2f}% flip {clone_flip[kk]/total*100:.1f}%")
  rows.append({"name":variant,"k":k,"job_id":job.job_id(),"hamming":mean,"balance78_percent":balance/total*100,"counts":counts,"error_per_bit":err,"visited":visited,"centers":centers,"owner":{str(q):owner[q] for q in range(156)},"clone_hamming":[x/total for x in clone_ham]})
 for v in KS:
  values=[r["hamming"] for r in rows if r["name"]==v];print(f"{v} K{KS[v]} mean {sum(values)/len(values):.2f} range {max(values)-min(values):.2f}")
 live=hashlib.sha256((GENESIS+"|"+"|".join(job_ids)).encode()).hexdigest()
 report={"author":"Adi Karic 418","center":78,"rows":rows,"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"live_sigil":live}
 report["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(report,ensure_ascii=False)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"full_root_clones_v41_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False)
 print(f"PROOF-SIGIL {report['proof_sigil'][:16]}");print(f"SAVED {name}");print("qp = 1")
if __name__=="__main__":main()
