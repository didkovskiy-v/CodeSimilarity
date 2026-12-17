"""Качество методов: P/R/F1, подбор n и порога, проверка на отложенной задаче."""
import sys
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from core.compare import matrix
from core.metrics import METHODS

KINDS = ("rename", "reorder", "loops", "dead", "mixed")
THRESHOLDS = [i / 100 for i in range(5, 100, 5)]

def load_tasks(root="data"):
    return [{f.name: f.read_text("utf-8") for f in sorted(d.glob("*.py"))}
            for d in sorted(Path(root).glob("task_*"))]

def pair_scores(files, method, n):
    """[(сходство, копия ли, вид копии или None)] для всех пар одной задачи."""
    names, M, _ = matrix(files, method, n)
    out = []
    for i, j in combinations(range(len(names)), 2):
        a, b = names[i][:-3].split("__"), names[j][:-3].split("__")
        kinds = a[1:] + b[1:]
        out.append((float(M[i, j]), a[0] == b[0], kinds[0] if len(kinds) == 1 else None))
    return out

def counts(res, t):
    tp = sum(s >= t and y for s, y, _ in res)
    fp = sum(s >= t and not y for s, y, _ in res)
    return tp, fp, sum(y for _, y, _ in res) - tp

def prf(tp, fp, fn):
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    return p, r, 2 * p * r / (p + r) if p + r else 0.0

def best_threshold(res):
    return max(THRESHOLDS, key=lambda t: prf(*counts(res, t))[2])

def grid(method):
    if method == "baseline":
        return [4]
    if method == "copydetect":  # у него k считается в символах очищенного текста, не в токенах
        return [5, 10, 15, 25]
    return [3, 4, 5, 6]

def evaluate(tasks, methods=METHODS):
    """{метод: {n: [результат по каждой задаче]}}"""
    return {m: {n: [pair_scores(t, m, n) for t in tasks] for n in grid(m)} for m in methods}

def best_overall(by_n):
    """(F1, n, порог, все пары) на всех задачах сразу."""
    best = None
    for n, per_task in by_n.items():
        res = [x for r in per_task for x in r]
        t = best_threshold(res)
        f1 = prf(*counts(res, t))[2]
        if best is None or f1 > best[0]:
            best = (f1, n, t, res)
    return best

def held_out(by_n):
    """Параметры подбираются на всех задачах, кроме одной, проверка на ней. Итог суммируется."""
    k_tasks = len(next(iter(by_n.values())))
    total = [0, 0, 0]
    for k in range(k_tasks):
        pick = None
        for n, per_task in by_n.items():
            train = [x for i, r in enumerate(per_task) if i != k for x in r]
            t = best_threshold(train)
            f1 = prf(*counts(train, t))[2]
            if pick is None or f1 > pick[0]:
                pick = (f1, n, t)
        _, n, t = pick
        total = [a + b for a, b in zip(total, counts(by_n[n][k], t))]
    return prf(*total)

def by_kind(res, t):
    out = {}
    for kind in KINDS:
        found = [s >= t for s, y, k in res if y and k == kind]
        if found:
            out[kind] = (sum(found), len(found))
    return out

if __name__ == "__main__":
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    results = evaluate(load_tasks())
    print(f"{'метод':10} {'n':>2} {'порог':>5}  P    R    F1   |  отложенная задача: P    R    F1")
    for m, by_n in results.items():
        f1, n, t, res = best_overall(by_n)
        p, r, _ = prf(*counts(res, t))
        hp, hr, hf = held_out(by_n)
        print(f"{m:10} {n:>2} {t:5.2f}  {p:.2f} {r:.2f} {f1:.2f}  |  {hp:.2f} {hr:.2f} {hf:.2f}")
        print("    " + ", ".join(f"{k} {a}/{b}" for k, (a, b) in by_kind(res, t).items()))
        plt.plot(THRESHOLDS, [prf(*counts(res, x))[2] for x in THRESHOLDS], label=f"{m} (n={n})")
    plt.xlabel("порог"); plt.ylabel("F1"); plt.legend()
    plt.savefig("eval/f1.png", dpi=150)
