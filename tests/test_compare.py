import numpy as np
import pytest
from core.compare import matrix, pairs, prepare
from core.metrics import METHODS

A = 'def add(a, b):\n    total = a + b\n    return total\n\nprint(add(1, 2))\n'
B = 'def plus(x, y):\n    res = x + y\n    return res\n\nprint(plus(1, 2))\n'
C = 'for i in range(10):\n    if i % 3 == 0:\n        print("fizz", i)\n'

@pytest.mark.parametrize("method", ["baseline", "tfidf", "winnowing"])
def test_matrix_shape_symmetry_diagonal(method):
    names, M, _ = matrix({"a": A, "b": B, "c": C}, method)
    assert M.shape == (3, 3) and np.allclose(M, M.T) and np.allclose(np.diag(M), 1)

@pytest.mark.parametrize("method", ["tfidf", "winnowing"])
def test_copy_scores_above_unrelated(method):
    names, M, _ = matrix({"a": A, "b": B, "c": C}, method, n=3)
    assert M[0, 1] > 0.99 > M[0, 2]

def test_copydetect_branch_runs_and_finds_copy():
    names, M, _ = matrix({"a": A, "b": B, "c": C}, "copydetect", n=3)
    assert names == ["a", "b", "c"] and M[0, 1] > M[0, 2]

def test_all_methods_listed():
    assert set(METHODS) == {"baseline", "tfidf", "winnowing", "copydetect"}

def test_broken_and_empty_files_do_not_crash():
    names, M, skipped = matrix({"empty": "", "bad": "def (", "a": A})
    assert names == ["empty", "a"] and skipped[0][0] == "bad" and M[0, 1] == 0

def test_single_and_no_files():
    assert matrix({"a": A})[1].shape == (1, 1)
    assert matrix({})[0] == []

def test_pairs_threshold_and_order():
    names = ["a", "b", "c"]
    M = np.array([[1, .9, .2], [.9, 1, .5], [.2, .5, 1]])
    assert pairs(names, M, 0.4) == [("a", "b", 0.9), ("b", "c", 0.5)]
    assert pairs(names, M, 0.95) == []

def test_common_code_removed_when_in_most_files():
    shared = "import sys\nn = int(input())\n"
    files = {f"s{i}": shared + f"print(n * {i})\n" for i in range(5)}
    grams, _ = prepare(files, 3, max_share=0.5)
    assert all(len(g) == 0 or all("input" not in x for x, _, _ in g) for g in grams.values())

def test_common_code_filter_off_for_few_files():
    grams, _ = prepare({"a": A, "b": B}, 3, max_share=0.5)
    assert all(grams.values())

def test_template_removed():
    grams, _ = prepare({"a": A}, 3, template=A)
    assert grams["a"] == []

def test_template_lowers_similarity():
    base = matrix({"a": A, "b": B}, "winnowing", n=3)[1][0, 1]
    tmpl = matrix({"a": A + "x = 5\n", "b": B + "y = 7\n"}, "winnowing", n=3, template=A)[1][0, 1]
    assert base == 1 and tmpl < 1

def test_copydetect_result_does_not_depend_on_file_order():
    files = {"a": A, "b": B, "c": C, "d": A + "x = 1\n"}
    names, M, _ = matrix(files, "copydetect", n=5)
    rev = dict(reversed(list(files.items())))
    names2, M2, _ = matrix(rev, "copydetect", n=5)
    for i, x in enumerate(names):
        for j, y in enumerate(names):
            assert abs(M[i, j] - M2[names2.index(x), names2.index(y)]) < 1e-9

def test_copydetect_n_is_characters_so_small_k_inflates_similarity():
    """k=4 символа: почти любые два куска кода «похожи», k=25 уже нет."""
    other = "for i in range(9):\n    print(i * i)\n"
    small = matrix({"a": A, "o": other}, "copydetect", n=4)[1][0, 1]
    large = matrix({"a": A, "o": other}, "copydetect", n=25)[1][0, 1]
    assert small > large

def test_copydetect_is_reproducible_across_python_hash_seeds(tmp_path):
    """Сам copydetect использует hash(), случайный между запусками; обёртка закрепляет хэш."""
    import os, subprocess, sys
    from pathlib import Path
    script = tmp_path / "run.py"
    script.write_text(
        "import sys\n"
        "sys.path.insert(0, sys.argv[1])\n"
        "from core.compare import matrix\n"
        "A = 'def f(a):\\n    return a + 1\\nprint(f(2))\\nfor i in range(9):\\n    print(i * i)\\n'\n"
        "B = 'def g(z):\\n    return z + 1\\nprint(g(2))\\nwhile True:\\n    break\\n'\n"
        "print(round(float(matrix({'a': A, 'b': B}, 'copydetect', 4)[1][0, 1]), 6))\n")
    root = str(Path(__file__).parents[1])
    outs = []
    for seed in ("1", "2", "3"):
        r = subprocess.run([sys.executable, str(script), root], capture_output=True, text=True,
                           env={**os.environ, "PYTHONHASHSEED": seed})
        assert r.returncode == 0, r.stderr
        outs.append(r.stdout.strip())
    assert len(set(outs)) == 1 and outs[0]
