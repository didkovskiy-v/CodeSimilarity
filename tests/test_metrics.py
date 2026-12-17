import random
import numpy as np
from core.metrics import winnow, jaccard, tfidf_matrix, raw_similarity

def grams(seq):
    return [(x, i, i) for i, x in enumerate(seq)]

def test_jaccard_basic():
    assert jaccard([1, 2], [1, 2]) == 1
    assert jaccard([1], [2]) == 0
    assert jaccard([], []) == 0
    assert jaccard([1, 2, 3], [2, 3, 4]) == 0.5

def test_winnow_empty_and_deterministic():
    assert winnow([], 4) == {}
    g = grams("abcdefgh")
    assert winnow(g, 3) == winnow(g, 3)

def test_winnow_identical_sequences():
    g = grams([f"g{i}" for i in range(30)])
    assert jaccard(winnow(g), winnow(g)) == 1

def test_winnow_guarantee_shared_block_found():
    """Общий блок длиннее w получает хотя бы один общий отпечаток (свойство winnowing)."""
    rnd = random.Random(1)
    w = 4
    for _ in range(30):
        block = [f"b{rnd.randrange(10**6)}" for _ in range(w)]
        a = [f"a{rnd.randrange(10**6)}" for _ in range(20)] + block + [f"a{i}" for i in range(20)]
        b = [f"z{rnd.randrange(10**6)}" for _ in range(15)] + block + [f"y{i}" for i in range(25)]
        assert set(winnow(grams(a), w)) & set(winnow(grams(b), w))

def test_winnow_disjoint_sequences():
    a = grams([f"a{i}" for i in range(40)])
    b = grams([f"b{i}" for i in range(40)])
    assert jaccard(winnow(a), winnow(b)) == 0

def test_winnow_fewer_fingerprints_than_grams():
    g = grams([f"x{i}" for i in range(200)])
    assert 0 < len(winnow(g, 8)) < 200

def test_winnow_keeps_line_ranges():
    p = winnow([("a", 1, 2), ("b", 2, 3), ("c", 3, 4)], 2)
    assert all(isinstance(r, tuple) and len(r) == 2 for rs in p.values() for r in rs)

def test_tfidf_identical_and_disjoint():
    M = np.array(tfidf_matrix([["a", "b"], ["a", "b"], ["c", "d"]]))
    assert M[0, 1] > 0.999 and M[0, 2] == 0 and np.allclose(M, M.T)

def test_tfidf_all_empty():
    assert tfidf_matrix([[], []]) == [[0.0, 0.0], [0.0, 0.0]]

def test_raw_similarity_range():
    assert raw_similarity("abc", "abc") == 1
    assert 0 <= raw_similarity("abc", "xyz") < 0.2
