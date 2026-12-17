"""Делает «списанные» копии: data/task_X/name.py -> name__вид.py"""
import ast, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from core.normalize import Renamer, rename_map

def rename(src):
    t = ast.parse(src)
    return ast.unparse(Renamer(rename_map(t, "item", "helper")).visit(t))

def reorder(src):
    t = ast.parse(src)
    slots = [i for i, x in enumerate(t.body) if isinstance(x, ast.FunctionDef)]
    for i, node in zip(slots, [t.body[i] for i in reversed(slots)]):
        t.body[i] = node
    return ast.unparse(t)

class ForToWhile(ast.NodeTransformer):
    def visit_For(self, node):
        self.generic_visit(node)
        it = node.iter
        if not (isinstance(it, ast.Call) and getattr(it.func, "id", "") == "range"
                and len(it.args) in (1, 2) and not node.orelse
                and not any(isinstance(x, ast.Continue) for x in ast.walk(node))):
            return node
        i = node.target.id
        start = ast.unparse(it.args[0]) if len(it.args) == 2 else "0"
        new = ast.parse(f"{i} = {start}\nwhile {i} < {ast.unparse(it.args[-1])}:\n    pass").body
        new[1].body = node.body + ast.parse(f"{i} += 1").body
        return new

def loops(src):
    return ast.unparse(ForToWhile().visit(ast.parse(src)))

def dead(src):
    lines = ast.unparse(ast.parse(src)).splitlines()
    return "# моё решение\nunused_flag = False\n" + "\n".join(lines) + \
           "\n\ndef extra_check():\n    total = 0\n    return total\n"

KINDS = {"rename": rename, "reorder": reorder, "loops": loops, "dead": dead,
         "mixed": lambda s: dead(loops(rename(s)))}

if __name__ == "__main__":
    for f in sorted(Path("data").glob("task_*/*.py")):
        if "__" in f.stem:
            continue
        src = f.read_text("utf-8")
        for kind, fn in KINDS.items():
            copy = fn(src)
            if copy.strip() != ast.unparse(ast.parse(src)).strip():  # преобразование что-то изменило
                f.with_name(f"{f.stem}__{kind}.py").write_text(copy + "\n", "utf-8")
