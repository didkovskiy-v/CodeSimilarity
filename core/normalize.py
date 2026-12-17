"""AST-нормализация: имена -> v1/f1, без docstring и комментариев."""
import ast, builtins

DEFS = (ast.FunctionDef, ast.AsyncFunctionDef)

def _keep(tree):
    keep = set(dir(builtins)) | {"self", "cls"}
    for n in ast.walk(tree):
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            keep |= {(a.asname or a.name).split(".")[0] for a in n.names}
        if isinstance(n, ast.ClassDef):  # классы и методы доступны через атрибуты
            keep.add(n.name)
            keep |= {m.name for m in n.body if isinstance(m, DEFS)}
    return keep

def rename_map(tree, var="v", func="f"):
    keep, mapping, count = _keep(tree), {}, {var: 0, func: 0}
    def add(name, prefix):
        if name and name not in keep and name not in mapping:
            count[prefix] += 1
            mapping[name] = f"{prefix}{count[prefix]}"
    nodes = list(ast.walk(tree))
    for n in nodes:
        if isinstance(n, DEFS):
            add(n.name, func)
    for n in nodes:
        if isinstance(n, ast.arg):
            add(n.arg, var)
        elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
            add(n.id, var)
        elif isinstance(n, ast.ExceptHandler):
            add(n.name, var)
    return mapping

class Renamer(ast.NodeTransformer):
    def __init__(self, mapping):
        self.m = mapping
    def _apply(self, node, field):
        old = getattr(node, field)
        setattr(node, field, self.m.get(old, old))
        self.generic_visit(node)
        return node
    def visit_Name(self, n): return self._apply(n, "id")
    def visit_arg(self, n): return self._apply(n, "arg")
    def visit_FunctionDef(self, n): return self._apply(n, "name")
    def visit_AsyncFunctionDef(self, n): return self._apply(n, "name")
    def visit_ExceptHandler(self, n): return self._apply(n, "name")
    def visit_Global(self, n):
        n.names = [self.m.get(x, x) for x in n.names]
        return n
    visit_Nonlocal = visit_Global
    def visit_Call(self, n):
        if isinstance(n.func, ast.Name) and n.func.id in self.m:
            for k in n.keywords:
                k.arg = self.m.get(k.arg, k.arg)
        self.generic_visit(n)
        return n

def docstrings(tree):
    for n in ast.walk(tree):
        if isinstance(n, (ast.Module, ast.ClassDef) + DEFS) and n.body:
            first = n.body[0]
            if (isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant)
                    and isinstance(first.value.value, str)):
                yield n, first

def normalize(source):
    tree = ast.parse(source)
    for node, doc in list(docstrings(tree)):
        node.body.remove(doc)
        if not node.body and not isinstance(node, ast.Module):
            node.body.append(ast.Pass())
    return ast.unparse(Renamer(rename_map(tree)).visit(tree))
