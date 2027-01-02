import glob
import json
import os
from collections import Counter

# LOCAL ANALYSIS - FULL ROOT 0101/1010 - bez IBM kvote, samo snimljeni JSON
qp = 1


def analyze(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    nodes = data.get("nodes", [])
    n = len(nodes)
    if n == 0:
        return None
    print("=" * 60)
    print(os.path.basename(path))
    print(f"backend: {data.get('backend')} | job: {data.get('job_id')} | qubits: {n}")
    for row in data.get("rows", []):
        counts = row.get("counts", {})
        if not counts:
            continue
        total = sum(counts.values())
        a = "".join("1" if i % 2 == 1 else "0" for i in range(n))[::-1]
        b = "".join("0" if c == "1" else "1" for c in a)
        pop = 100.0 * (counts.get(a, 0) + counts.get(b, 0)) / total
        qubit_err = [0] * n
        hamming = Counter()
        for state, count in counts.items():
            da = sum(1 for x, y in zip(state, a) if x != y)
            target = a if da <= n - da else b
            hamming[min(da, n - da)] += count
            for i in range(n):
                if state[n - 1 - i] != target[n - 1 - i]:
                    qubit_err[i] += count
        mean_h = sum(d * c for d, c in hamming.items()) / total
        worst = sorted(
            [(nodes[i], round(100.0 * qubit_err[i] / total, 2)) for i in range(n)],
            key=lambda x: -x[1],
        )[:10]
        best = sorted(
            [(nodes[i], round(100.0 * qubit_err[i] / total, 2)) for i in range(n)],
            key=lambda x: x[1],
        )[:5]
        print(f"pen{row.get('pen')} r{row.get('rep')}: pop {pop:.4f}% | "
              f"mean Hamming {mean_h:.2f} | shots {total}")
        print(f"  najgori kubiti: {worst}")
        print(f"  najbolji kubiti: {best}")
    return n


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
    print("Lokalna analiza gotova. Kvota potrosena: 0")
    print("qp = 1")


if __name__ == "__main__":
    main()
