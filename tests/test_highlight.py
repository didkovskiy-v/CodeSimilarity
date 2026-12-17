from core.highlight import merge, matches, to_html

def test_merge_adjacent_and_overlapping():
    assert merge([(5, 6), (1, 2), (3, 3), (2, 4)]) == [(1, 6)]
    assert merge([(1, 1), (5, 6)]) == [(1, 1), (5, 6)]
    assert merge([]) == []

def test_html_escapes_and_marks():
    out = to_html("a < b\nc\n", [(1, 1)])
    assert "&lt;" in out and out.count("ffd966") == 1

def test_matches_find_same_lines_in_renamed_copy():
    a = "def f(x):\n    y = x + 1\n    return y\n"
    b = "# hi\ndef g(q):\n    z = q + 1\n    return z\n"
    la, lb = matches(a, b, 3, 3)
    assert la and lb
    assert max(r[1] for r in lb) <= 4

def test_no_matches_for_different_code():
    la, lb = matches("print(1)\n", "for i in range(3):\n    while i:\n        i -= 1\n", 4, 3)
    assert la == [] and lb == []
