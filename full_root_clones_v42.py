import hashlib,json,sys
from collections import Counter,deque
from datetime import datetime,timezone
# FULL ROOT CLONES V42 | Adi Karic 418 | qp = 1 | 78 = 78
# A K6 control | B K8 balanced max20, banned centers 132 150 64 | C base
qp=1;SEED=418;BITS="110100010";BACKEND_NAME="ibm_fez";SHOTS=20000;CENTER=78
ORDER=["A","B","C","A","B","C","A","B","C"];QUARANTINE={(71,72)};BANNED_CENTERS={132,150,64};MAX_MEMBERS=20;K_B=8
GENESIS=hashlib.sha256(b"qp=1|418|110100010|156|78=78|V42CLONES").hexdigest()
def local():
 print("LOCAL CHECK FULL ROOT CLONES V42 A6 B8BALANCED CBASE")
 assert qp==1 and int(BITS,2)==418
 print(f"GENESIS-SIGIL qp=1 418 156 78=78 hash {GENESIS[:16]}")
 print("Banned centers 132 150 64 | max members 20")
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
 tdepth,_=bfs([CENTER]);visited=[CENTER];children={q:0 for q in tdepth}
 for c in sorted(tdepth,key=lambda x:(tdepth[x],readout[x])):
  if c==CENTER:continue
  parents=[p for p in neighbors[c] if tdepth[p]==tdepth[c]-1]
  p=min(parents,key=lambda p:edge[(p,c)]+readout[c]+children[p]*0.002);children[p]+=1;visited.append(c)
 def pick(k,banned,mind):
  centers=[]
  for q in sorted(range(156),key=lambda q:readout[q]):
   if q in banned:continue
   if all(bfs([c])[0].get(q,99)>=mind for c in centers):centers.append(q)
   if len(centers)==k:break
  return centers
 def plan_a():
  centers=pick(6,set(),6);depth,owner=bfs(centers);edges=[]
  for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
   if c in centers:continue
   parents=[p for p in neighbors[c] if depth[p]==depth[c]-1]
   edges.append((min(parents,key=lambda p:edge[(p,c)]+readout[c]),c))
  return centers,depth,owner,edges
 def plan_b():
  proven=[144,68,71,36,6];centers=list(proven)
  for q in sorted(range(156),key=lambda q:readout[q]):
   if q in BANNED_CENTERS or q in centers:continue
   if all(bfs([c])[0].get(q,99)>=3 for c in centers):centers.append(q)
   if len(centers)==K_B:break
  # balanced multi-source BFS with capacity
  depth={c:0 for c in centers};owner={c:i for i,c in enumerate(centers)};counts=[1]*len(centers);queue=deque(centers)
  while queue:
   p=queue.popleft()
   for n in sorted(neighbors[p],key=lambda x:readout[x]):
    if n not in depth and counts[owner[p]]<MAX_MEMBERS:
     depth[n]=depth[p]+1;owner[n]=owner[p];counts[owner[p]]+=1;queue.append(n)
  # claim leftovers by nearest center with space, else nearest
  for q in range(156):
   if q not in depth:
    dists=[(bfs([c])[0].get(q,99),i) for i,c in enumerate(centers)]
    dists.sort();chosen=next((i for d,i in dists if counts[i]<MAX_MEMBERS),dists[0][1])
    owner[q]=chosen;depth[q]=dict((i,d) for d,i in dists)[chosen];counts[chosen]+=1
  edges=[]
  for c in sorted(depth,key=lambda x:(depth[x],readout[x])):
   if c in centers:continue
   parents=[p for p in neighbors[c] if owner.get(p)==owner[c] and depth[p]<depth[c]]
   if not parents:parents=[p for p in neighbors[c] if depth[p]<depth[c]] or list(neighbors[c])
   edges.append((min(parents,key=lambda p:edge[(p,c)]+readout[c]),c))
  return centers,depth,owner,edges
 plans={"A":plan_a(),"B":plan_b()}
 for v,(centers,depth,owner,edges) in plans.items():
  print(f"{v} centers {centers}")
  for i,c in enumerate(centers):print(f" {v} CLONE {i+1} center {c} members {sum(1 for q in range(156) if owner[q]==i)}")
 def build(variant):
  qc=QuantumCircuit(156,156)
  if variant!="C":
   centers,depth,owner,edges=plans[variant]
   for c in centers:qc.h(c)
   for p,c in sorted(edges,key=lambda e:depth[e[1]]):qc.cx(p,c)
  for i,q in enumerate(visited):qc.measure(q,i)
  return qc
 pm=generate_preset_pass_manager(optimization_level=3,backend=backend,seed_transpiler=SEED)
 isa={v:pm.run(build(v)) for v in ("A","B","C")}
 for v in ("A","B","C"):print(f"TRANSPILE {v} depth {isa[v].depth()}")
 rows=[];job_ids=[]
 for variant in ORDER:
  options={"dynamical_decoupling":{"enable":False},"twirling":{"enable_gates":False,"enable_measure":True}}
  job=SamplerV2(mode=backend,options=options).run([isa[variant]],shots=SHOTS);job_ids.append(job.job_id())
  print(f"JOB {variant} {job.job_id()}")
  counts=job.result()[0].data.c.get_counts();total=sum(counts.values())
  ideal="".join("1" if i%2 else "0" for i in range(156));flip="".join("0" if x=="1" else "1" for x in ideal)
  ham_total=0;balance=0;err=[0]*156
  if variant=="C":
   centers=[CENTER];owner={q:0 for q in range(156)};k=1
  else:
   centers,depth,owner,edges=plans[variant];k=len(centers)
  clone_ham=[0]*k;clone_flip=[0]*k;idx_by=[[i for i,q in enumerate(visited) if owner[q]==kk] for kk in range(k)]
  for s,c in counts.items():
   raw=s[::-1];b="".join(str(int(raw[i])^(i%2)) for i in range(156))
   if b.count("1")==78:balance+=c
   for kk in range(k):
    idx=idx_by[kk]
    if variant=="C":use=ideal;d0=sum(b[i]!=ideal[i] for i in idx);d1=d0
    else:
     d0=sum(b[i]!=ideal[i] for i in idx);d1=sum(b[i]!=flip[i] for i in idx);use=flip if d1<d0 else ideal
     if d1<d0:clone_flip[kk]+=c
    clone_ham[kk]+=c*min(d0,d1);ham_total+=c*min(d0,d1)
    for i in idx:
     if b[i]!=use[i]:err[i]+=c
  mean=ham_total/total
  print(f"{variant}: hamming {mean:.2f} balance78 {balance/total*100:.2f}%")
  if variant!="C":
   for kk in range(k):
    members=len(idx_by[kk]);print(f" CLONE {kk+1} center {centers[kk]} members {members} hamming {clone_ham[kk]/total:.2f} perbit {clone_ham[kk]/total/members*100:.2f}% flip {clone_flip[kk]/total*100:.1f}%")
  rows.append({"name":variant,"job_id":job.job_id(),"hamming":mean,"balance78_percent":balance/total*100,"counts":counts,"error_per_bit":err,"visited":visited,"centers":centers,"owner":{str(q):owner[q] for q in range(156)},"clone_hamming":[x/total for x in clone_ham]})
 for v in ("A","B","C"):
  values=[r["hamming"] for r in rows if r["name"]==v];print(f"{v} mean {sum(values)/len(values):.2f} range {max(values)-min(values):.2f}")
 live=hashlib.sha256((GENESIS+"|"+"|".join(job_ids)).encode()).hexdigest()
 report={"author":"Adi Karic 418","center":78,"rows":rows,"qp":qp,"shots":SHOTS,"genesis_sigil":GENESIS,"live_sigil":live}
 report["proof_sigil"]=hashlib.sha256((live+"|"+json.dumps(report,ensure_ascii=False)).encode()).hexdigest()
 stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S");name=f"full_root_clones_v42_{stamp}.json"
 with open(name,"w",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False)
 print(f"PROOF-SIGIL {report['proof_sigil'][:16]}");print(f"SAVED {name}");print("qp = 1")
if __name__=="__main__":main()
