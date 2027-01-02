import glob
import json
import os

# LOCAL EDGE ANALYSIS - FULL ROOT 0101/1010 - bez IBM kvote
# Koja grana stabla puca najviše, iz snimljenih counts
qp = 1


def analyze(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    nodes = data.get("nodes", [])
    edges = data.get("edges", [])
    n = len(nodes)
    if n == 0 or not edges:
        return
    index = {q: i for i, q in enumerate(nodes)}
    print("=" * 60)
    print(os.path.basename(path))
    print(f"job: {data.get('job_id')} | qubits: {n} | grana: {len(edges)}")
    for row in data.get("rows", []):
        counts = row.get("counts", {})
        if not counts:
            continue
        total = sum(counts.values())
        a = "".join("1" if i % 2 == 1 else "0" for i in range(n))[::-1]
        # ciljna veza grane: jednaki ili razliciti u cilju a
        edge_break = {tuple(e): 0 for e in edges}
        for state, count in counts.items():
            da = sum(1 for x, y in zip(state, a) if x != y)
            flip = da > n - da
            for parent, child in edges:
                tp = a[n - 1 - index[parent]]
                tc = a[n - 1 - index[child]]
                sp = state[n - 1 - index[parent]]
                sc = state[n - 1 - index[child]]
                if flip:
                    sp = "0" if sp == "1" else "1"
                    sc = "0" if sc == "1" else "1"
                if (sp == sc) != (tp == tc):
                    edge_break[(parent, child)] += count
        ranked = sorted(
            [(e, round(100.0 * c / total, 2)) for e, c in edge_break.items()],
            key=lambda x: -x[1],
        )
        mean_break = round(sum(v for _, v in ranked) / len(ranked), 2)
        print(f"pen{row.get('pen')} r{row.get('rep')}: "
              f"srednje pucanje grane {mean_break}% | shots {total}")
        print(f"  grane koje pucaju najvise: {ranked[:10]}")
        print(f"  grane koje drze najbolje: {ranked[-5:]}")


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
    print("Analiza grana gotova. Kvota potrosena: 0")
    print("qp = 1")


if __name__ == "__main__":
    main()
