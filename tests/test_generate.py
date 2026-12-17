import ast, io, contextlib
from pathlib import Path
import pytest
from eval.generate import KINDS, ForToWhile, loops, reorder
from core.normalize import normalize

ROOT = Path(__file__).parents[1]
ORIGINALS = sorted(p for p in (ROOT / "data").glob("task_*/*.py") if "__" not in p.stem)
INPUTS = ["A man a plan", "3 1 2", "10", "3,1,2"]

def run(src, text):
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            exec(compile(src, "<t>", "exec"), {"input": lambda *_: text, "__name__": "__main__"})
        return out.getvalue(), None
    except Exception as e:
        return out.getvalue(), type(e).__name__

def test_data_exists():
    assert len(ORIGINALS) >= 12

@pytest.mark.parametrize("kind", KINDS)
@pytest.mark.parametrize("path", ORIGINALS, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_copy_parses_and_behaves_like_original(path, kind):
    src = path.read_text()
    copy = KINDS[kind](src)
    ast.parse(copy)
    for text in INPUTS:
        assert run(copy, text) == run(src, text)

@pytest.mark.parametrize("path", ORIGINALS, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_rename_is_invisible_after_normalization(path):
    src = path.read_text()
    assert normalize(KINDS["rename"](src)) == normalize(src)

def test_loops_replaces_range_for():
    out = loops("for i in range(3):\n    print(i)\n")
    assert "for" not in out and "while" in out

def test_loops_skips_continue_and_non_range():
    src = "for i in range(3):\n    if i:\n        continue\n    print(i)\n"
    assert "for" in loops(src)
    assert "for" in loops("for x in [1, 2]:\n    print(x)\n")

def test_loops_with_start_argument():
    out = loops("for i in range(2, 5):\n    print(i)\n")
    assert run(out, "")[0] == "2\n3\n4\n"

def test_reorder_reverses_functions_only():
    out = reorder("def a():\n    return 1\n\nx = 5\n\ndef b():\n    return 2\n")
    names = [n.name for n in ast.parse(out).body if isinstance(n, ast.FunctionDef)]
    assert names == ["b", "a"]
