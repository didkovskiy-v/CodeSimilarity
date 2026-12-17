import pytest
from core.normalize import normalize

A = 'def add(a, b):\n    """doc"""\n    total = a + b  # sum\n    return total\n'
B = 'def plus(x, y):\n    res = x + y\n    return res\n'

def test_renamed_are_identical():
    assert normalize(A) == normalize(B)

def test_different_logic_differs():
    assert normalize(A) != normalize(B.replace("+", "-"))

def test_builtins_imports_attributes_kept():
    out = normalize("import os\nxs = []\nxs.append(len(os.sep))\nprint(xs)")
    assert all(s in out for s in ("append", "len", "os.sep", "print"))

def test_import_alias_kept():
    assert "np.zeros" in normalize("import numpy as np\nz = np.zeros(3)")

def test_class_and_methods_kept():
    out = normalize("class Box:\n    def put(self, item):\n        self.item = item\nb = Box()\nb.put(1)")
    assert "Box" in out and "put" in out and "self.item" in out

def test_keyword_argument_of_local_function_renamed_consistently():
    a = normalize("def f(size):\n    return size\nprint(f(size=3))")
    b = normalize("def g(n):\n    return n\nprint(g(n=3))")
    assert a == b

def test_docstring_only_function_gets_pass():
    assert "pass" in normalize('def f():\n    """только документация"""')

def test_except_handler_and_global_renamed():
    a = normalize("x = 0\ndef f():\n    global x\n    try:\n        x = 1\n    except Exception as err:\n        print(err)")
    b = normalize("y = 0\ndef g():\n    global y\n    try:\n        y = 1\n    except Exception as e:\n        print(e)")
    assert a == b

def test_syntax_error_raises():
    with pytest.raises(SyntaxError):
        normalize("def (")

def test_normalize_is_idempotent():
    once = normalize(A)
    assert normalize(once) == once
