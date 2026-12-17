"""Токены исходного файла с номерами строк и n-граммы."""
import ast, io, tokenize
from .normalize import rename_map, docstrings

SKIP = {tokenize.COMMENT, tokenize.NL, tokenize.ENDMARKER, tokenize.ENCODING}

def tokens(source):
    tree = ast.parse(source)  # SyntaxError обрабатывается выше
    names = rename_map(tree)
    doc_lines = {i for _, d in docstrings(tree) for i in range(d.lineno, d.end_lineno + 1)}
    out, prev = [], ""
    for t in tokenize.generate_tokens(io.StringIO(source).readline):
        line = t.start[0]
        if t.type in SKIP or (line in doc_lines and t.type not in (tokenize.INDENT, tokenize.DEDENT)):
            continue
        text = t.string
        if t.type == tokenize.NAME and prev != "." and text in names:
            text = names[text][0].upper()  # V или F: порядок объявления не важен
        elif t.type in (tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT):
            text = tokenize.tok_name[t.type]
        out.append((text, line))
        prev = t.string
    return out

def ngrams(source, n=4):
    t = tokens(source)
    return [(" ".join(x for x, _ in t[i:i+n]), t[i][1], t[i+n-1][1])
            for i in range(len(t) - n + 1)]
