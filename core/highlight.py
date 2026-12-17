"""Совпавшие отпечатки -> диапазоны строк -> HTML."""
import html
from .tokens import ngrams
from .metrics import winnow

def merge(ranges):
    out = []
    for a, b in sorted(ranges):
        if out and a <= out[-1][1] + 1:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [tuple(r) for r in out]

def matches(a, b, n=4, w=4):
    pa, pb = winnow(ngrams(a, n), w), winnow(ngrams(b, n), w)
    common = pa.keys() & pb.keys()
    return tuple(merge([r for h in common for r in p[h]]) for p in (pa, pb))

def to_html(source, ranges):
    marked = {i for a, b in ranges for i in range(a, b + 1)}
    rows = [f'<div style="background:{"#ffd96655" if i in marked else "transparent"}">'
            f'<span style="opacity:.5">{i:3} </span>{html.escape(line)}&nbsp;</div>'
            for i, line in enumerate(source.splitlines(), 1)]
    return ('<div style="font-family:monospace;white-space:pre;overflow:auto">'
            + "".join(rows) + "</div>")
