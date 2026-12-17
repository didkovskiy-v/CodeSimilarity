from pathlib import Path
import pytest
from eval.evaluate import (THRESHOLDS, best_overall, best_threshold, counts, evaluate, held_out,
                           load_tasks, pair_scores, prf)

ROOT = Path(__file__).parents[1]

def test_prf_formulas():
    assert prf(8, 2, 4) == pytest.approx((0.8, 8 / 12, 2 * 0.8 * (8 / 12) / (0.8 + 8 / 12)))
    assert prf(0, 0, 0) == (0, 0, 0)

def test_counts_and_threshold():
    res = [(0.9, True, "rename"), (0.8, True, "dead"), (0.3, False, None), (0.6, False, None)]
    assert counts(res, 0.7) == (2, 0, 0)
    assert 0.65 <= best_threshold(res) <= 0.8

def test_pair_labels():
    files = {"s1.py": "x = 1\n", "s1__rename.py": "y = 1\n", "s2.py": "z = 2\n"}
    res = pair_scores(files, "winnowing", 3)
    assert sorted(y for _, y, _ in res) == [False, False, True]
    assert [k for _, y, k in res if y] == ["rename"]

@pytest.fixture(scope="module")
def results():
    tasks = load_tasks(ROOT / "data")
    return evaluate(tasks, ("baseline", "tfidf", "winnowing"))

def test_three_tasks_loaded():
    assert len(load_tasks(ROOT / "data")) == 3

def test_quality_regression(results):
    f1 = {m: best_overall(v)[0] for m, v in results.items()}
    assert f1["winnowing"] > 0.9 and f1["tfidf"] > 0.9
    assert f1["winnowing"] > f1["baseline"] and f1["tfidf"] > f1["baseline"]

def test_held_out_task_still_good(results):
    assert held_out(results["winnowing"])[2] > 0.85
    assert held_out(results["tfidf"])[2] > 0.85

def test_thresholds_grid():
    assert THRESHOLDS[0] == 0.05 and THRESHOLDS[-1] == 0.95
