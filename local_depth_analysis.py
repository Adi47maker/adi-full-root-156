import glob
import json
import os
from collections import defaultdict

# LOCAL DEPTH ANALYSIS - FULL ROOT 0101/1010 - bez IBM kvote
# Koliko greska raste s udaljenoscu od centra stabla
qp = 1


def analyze(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    nodes = data.get("nodes", [])
    edges = data.get("edges", [])
    center = data.get("center")
    n = len(nodes)
    if n == 0 or not edges or center is None:
        return
    # dubina svakog kubita od centra, po granama stabla
    depth = {center: 0}
    changed = True
    while changed:
        changed = False
        for parent, child in edges:
            if parent in depth and child not in depth:
                depth[child] = depth[parent] + 1
                changed = True
            if child in depth and parent not in depth:
                depth[parent] = depth[child] + 1
                changed = True
    index = {q: i for i, q in enumerate(nodes)}
    print("=" * 60)
    print(os.path.basename(path))
    print(f"job: {data.get('job_id')} | qubits: {n} | centar: {center} | "
          f"max dubina: {max(depth.values())}")
    for row in data.get("rows", []):
        counts = row.get("counts", {})
        if not counts:
            continue
        total = sum(counts.values())
        a = "".join("1" if i % 2 == 1 else "0" for i in range(n))[::-1]
        qubit_err = [0] * n
        for state, count in counts.items():
            da = sum(1 for x, y in zip(state, a) if x != y)
            target = a if da <= n - da else "".join(
                "0" if c == "1" else "1" for c in a)
            for i in range(n):
                if state[n - 1 - i] != target[n - 1 - i]:
                    qubit_err[i] += count
        by_depth = defaultdict(list)
        for q in nodes:
            if q in depth:
                by_depth[depth[q]].append(100.0 * qubit_err[index[q]] / total)
        print(f"pen{row.get('pen')} r{row.get('rep')}: greska po dubini od centra")
        for d in sorted(by_depth):
            vals = by_depth[d]
            print(f"  dubina {d:2d}: kubita {len(vals):3d} | "
                  f"srednja greska {sum(vals)/len(vals):.2f}% | "
                  f"najgora {max(vals):.2f}%")


def main():
    files = sorted(glob.glob("full_root_*_fez_bfs_*.json") +
                   glob.glob("super_full_root_*_fez_bfs*.json"))
    files = [f for f in files if "_backup" not in f]
    if not files:
        print("Nema JSON fajlova u ovom folderu.")
        print("Pokreni me u folderu 110100010 gdje su rezultati.")
        return
    print(f"Pronadjeno JSON dokaza: {len(files)}")
    for path in files:
        try:
            analyze(path)
        except Exception as exc:
            print(f"{path}: preskacem, {exc}")
    print("=" * 60)
    print("Analiza dubine gotova. Kvota potrosena: 0")
    print("qp = 1")


if __name__ == "__main__":
    main()
