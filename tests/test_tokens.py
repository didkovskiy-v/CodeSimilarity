from core.tokens import tokens, ngrams

def texts(src):
    return [t for t, _ in tokens(src)]

def test_comments_and_docstrings_removed():
    t = texts('def f(x):\n    """doc"""\n    return x  # note\n')
    assert not any("doc" in x or "note" in x for x in t)

def test_names_replaced_by_role():
    assert texts("def add(a):\n    b = a\n    return b\n")[:2] == ["def", "F"]
    assert "V" in texts("x = 1")

def test_attribute_after_dot_not_replaced():
    t = texts("count = 1\nxs = []\nxs.count(1)\n")
    assert "count" in t

def test_same_structure_same_tokens_despite_names():
    assert texts("def f(a):\n    return a + 1\n") == texts("def g(zzz):\n    return zzz + 1\n")

def test_docstring_does_not_change_indent_tokens():
    a = texts('def f():\n    """d"""\n    return 1\n')
    b = texts("def f():\n    return 1\n")
    assert a == b

def test_line_numbers_follow_original_file():
    t = tokens("a = 1\n\n\nb = 2\n")
    assert [l for x, l in t if x == "="] == [1, 4]

def test_ngram_count_and_lines():
    src = "a = 1\nb = 2\n"
    toks = tokens(src)
    g = ngrams(src, 3)
    assert len(g) == len(toks) - 2
    assert all(1 <= a <= b <= 2 for _, a, b in g)

def test_short_file_has_no_ngrams():
    assert ngrams("x", 50) == []

def test_syntax_error():
    import pytest
    with pytest.raises(SyntaxError):
        tokens("def (")
