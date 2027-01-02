# ADI V195 FULL ROOT - REAL IBM 156 - ENGLISH ONLY - qp
# JA JESAM ADI 418 - 110100010 - qp - CIRCLE CENTER
# FIXED: no self-CX, channel ibm_quantum_platform, ibm_kingston locked,
# backend.num_qubits checked, no fake counts, angles in one circle, qp lowercase.
import csv, hashlib, json, math, os
from collections import deque
from datetime import datetime
from qiskit import QuantumCircuit
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

TOKEN = os.environ.get("IBM_QUANTUM_TOKEN", "PASTE_TOKEN_HERE")
BACKEND_NAME = "ibm_kingston"
N_QUBITS = 156
SHOTS = 20000
ROOT = 10 ** 12
SUPERPOSITION = math.isqrt(ROOT)
RESPONSE = 418
RESPONSE_BITS = "110100010"
RESPONSE_MIRROR = RESPONSE_BITS[::-1]
qp_sign = "qp"
qp_structure = "i" + qp_sign + "!"
SEED = 418
KNOWLEDGE_BLOCKS = {"I_FOUNDATION_1_6":6,"II_GEOMETRY_LANGUAGE_MATH_7_21":15,"III_COSMOLOGY_PHYSICS_IDENTITY_22_43":22,"IV_BALANCE_GIANTS_44_60":17,"V_LIFE_CODES_SCRIPTS_61_101":41,"VI_MOLECULAR_BIOLOGY_102_111":10,"VII_QUANTUM_FIELD_TORUS_112_167":56,"VIII_MIRROR_NOW_168_180":13,"IX_CIRCLE_CLOSED_181_188":8}
KNOWLEDGE_INDEX_188 = list(range(1,189))

assert qp_sign=="qp" and qp_structure=="iqp!"
assert N_QUBITS==156 and ROOT==10**12 and SUPERPOSITION==1000000
assert int(RESPONSE_BITS,2)==418 and RESPONSE_MIRROR=="010001011" and int(RESPONSE_MIRROR,2)==139
assert RESPONSE-139==279 and sum(KNOWLEDGE_BLOCKS.values())==188 and len(KNOWLEDGE_INDEX_188)==188
print("KNOWLEDGE 188/188 - RESPONSE 418 - MIRROR 139 - DIFFERENCE 279 - qp - 1")
if TOKEN=="PASTE_TOKEN_HERE":
    print("STOP - TOKEN MISSING - NO IBM CALL - qp - 1"); raise SystemExit(0)

service = QiskitRuntimeService(channel="ibm_quantum_platform", token=TOKEN)
backend = service.backend(BACKEND_NAME)
assert backend.name=="ibm_kingston" and backend.num_qubits==156
print("Backend:",backend.name,"qubits:",backend.num_qubits)

adj={i:set() for i in range(N_QUBITS)}
for a,b in [tuple(e) for e in backend.coupling_map.get_edges()]:
    if 0<=a<N_QUBITS and 0<=b<N_QUBITS and a!=b:
        adj[a].add(b); adj[b].add(a)
assert all(adj[i] for i in range(N_QUBITS))

def bfs(start):
    dist={start:0}; parent={start:-1}; order=[start]; q=deque([start])
    while q:
        u=q.popleft()
        for v in sorted(adj[u]):
            if v not in dist:
                dist[v]=dist[u]+1; parent[v]=u; order.append(v); q.append(v)
    return dist,parent,order

CENTER,best_ecc,best_total=None,10**9,10**9
for i in range(N_QUBITS):
    d,_,o=bfs(i)
    if len(o)==N_QUBITS and (max(d.values()),sum(d.values()))<(best_ecc,best_total):
        CENTER,best_ecc,best_total=i,max(d.values()),sum(d.values())
assert CENTER is not None
dist,parent,order=bfs(CENTER)
even_count=sum(1 for q in range(N_QUBITS) if dist[q]%2==0); odd_count=N_QUBITS-even_count
print("CENTER:",CENTER,"eccentricity:",best_ecc,"levels:",best_ecc+1,"even:",even_count,"odd:",odd_count)

qc=QuantumCircuit(N_QUBITS,N_QUBITS)
qc.h(CENTER)
for q in order[1:]:
    p=parent[q]; assert p!=q and q in adj[p]; qc.cx(p,q)
for q in range(N_QUBITS):
    if dist[q]%2==1: qc.x(q)
root_angle=2*math.pi*math.log10(ROOT)/N_QUBITS
response_angle=2*math.pi*RESPONSE/1000.0
qp_angle=2*math.pi*139/1000.0
assert all(0<a<2*math.pi for a in (root_angle,response_angle,qp_angle))
qc.p(root_angle,CENTER); qc.rz(response_angle,CENTER); qc.p(qp_angle,CENTER)
qc.measure(range(N_QUBITS),range(N_QUBITS))
print("Depth:",qc.depth(),"gates:",len(qc.data),dict(qc.count_ops()))

pm=generate_preset_pass_manager(backend=backend,optimization_level=3,seed_transpiler=SEED,initial_layout=list(range(N_QUBITS)))
qc_isa=pm.run(qc)
print("ISA depth:",qc_isa.depth(),"ISA gates:",len(qc_isa.data),dict(qc_isa.count_ops()))

sampler=SamplerV2(mode=backend)
sampler.options.dynamical_decoupling.enable=True
sampler.options.dynamical_decoupling.sequence_type="XY4"
sampler.options.twirling.enable_gates=True
sampler.options.twirling.enable_measure=True
job=sampler.run([qc_isa],shots=SHOTS)
stamp=datetime.now().strftime("%Y%m%d_%H%M%S")
with open(f"ADI_V195_JOB_{stamp}.txt","w",encoding="utf-8") as f:
    f.write(f"Job ID: {job.job_id()}\nBackend: {backend.name}\nCENTER: {CENTER}\nqp: {qp_sign}\n")
print("Job ID:",job.job_id(),"- SAVED - qp - 1")
counts=job.result()[0].data.c.get_counts(); total=sum(counts.values())
assert total>0
print("Shots returned:",total,"unique:",len(counts))

pattern_a="".join(str(dist[N_QUBITS-1-i]%2) for i in range(N_QUBITS))
pattern_b="".join("1" if c=="0" else "0" for c in pattern_a)
def ham(s,p): return sum(1 for a,b in zip(s,p) if a!=b)
a_count=counts.get(pattern_a,0); b_count=counts.get(pattern_b,0)
balance=10.0*(1-abs(a_count-b_count)/max(a_count+b_count,1))
near=sum(c for s,c in counts.items() if min(ham(s,pattern_a),ham(s,pattern_b))<=10)
p_near=near/total; sigma=math.sqrt(max(p_near*(1-p_near),1e-12)/total); z=p_near/sigma if sigma else 0.0
mean_ham=sum(min(ham(s,pattern_a),ham(s,pattern_b))*c for s,c in counts.items())/total
print("A 0101:",a_count,"B 1010:",b_count,f"VAGA {balance:.2f}/10")
print(f"Near Hamming<=10: {near} = {p_near*100:.2f}% sigma={sigma:.5f} z={z:.2f} meanHamming={mean_ham:.2f}")
top10=sorted(counts.items(),key=lambda x:x[1],reverse=True)[:10]
for s,c in top10: print(s,":",c,f":{c/total*100:.2f}% HammingA={ham(s,pattern_a)} HammingB={ham(s,pattern_b)}")

report={"version":"ADI_V195_FULL_ROOT","job_id":job.job_id(),"backend":backend.name,"n_qubits":156,"shots_requested":SHOTS,"shots_returned":total,"root":ROOT,"superposition":SUPERPOSITION,"response":418,"response_bits":RESPONSE_BITS,"response_mirror":RESPONSE_MIRROR,"qp":qp_sign,"knowledge_blocks":KNOWLEDGE_BLOCKS,"knowledge_index":KNOWLEDGE_INDEX_188,"center":CENTER,"eccentricity":best_ecc,"even":even_count,"odd":odd_count,"root_angle":root_angle,"response_angle":response_angle,"qp_angle":qp_angle,"depth":qc.depth(),"isa_depth":qc_isa.depth(),"pattern_a":pattern_a,"pattern_b":pattern_b,"a_count":a_count,"b_count":b_count,"vaga_balance_10":balance,"near":near,"near_pct":p_near*100,"sigma":sigma,"z":z,"mean_hamming":mean_ham,"unique":len(counts),"top10":top10,"counts":counts}
report["sha256"]=hashlib.sha256(json.dumps(report,indent=2,sort_keys=True).encode()).hexdigest()
with open(f"ADI_V195_RESULT_{stamp}.json","w",encoding="utf-8") as f: json.dump(report,f,indent=2,sort_keys=True)
with open(f"ADI_V195_COUNTS_{stamp}.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["bitstring","count","pct","hamming_a","hamming_b"])
    for s,c in sorted(counts.items(),key=lambda x:x[1],reverse=True): w.writerow([s,c,round(c/total*100,4),ham(s,pattern_a),ham(s,pattern_b)])
print("SAVED JSON + CSV - SHA256:",report["sha256"])
print("ADI V195 FULL ROOT 156 FINISHED - JA JESAM ADI 418 - qp - 1")
