"""Матрица сходства и список подозрительных пар."""
from collections import Counter
import numpy as np
from .tokens import ngrams
from .metrics import winnow, jaccard, tfidf_matrix, raw_similarity

def prepare(files, n=4, template="", max_share=0.5):
    """Возвращает {имя: n-граммы} без общего кода и список пропущенных файлов."""
    grams, skipped = {}, []
    for name, src in files.items():
        try:
            grams[name] = ngrams(src, n)
        except (SyntaxError, ValueError) as e:
            skipped.append((name, str(e)))
    common = {g for g, _, _ in ngrams(template, n)} if template.strip() else set()
    if max_share < 1 and len(grams) >= 4:
        df = Counter(g for gs in grams.values() for g in {x[0] for x in gs})
        common |= {g for g, c in df.items() if c > max_share * len(grams)}
    return {k: [x for x in v if x[0] not in common] for k, v in grams.items()}, skipped

def matrix(files, method="tfidf", n=4, w=4, template="", max_share=0.5):
    if method == "copydetect":  # готовая библиотека: n в символах, общий код она не вычитает
        from .external import copydetect_matrix
        names, M = copydetect_matrix(files, n, n + w - 1)
        return names, M, []
    grams, skipped = prepare(files, n, template, max_share)
    names = list(grams)
    size = len(names)
    M = np.eye(size)
    if method == "tfidf" and size:
        M = np.array(tfidf_matrix([[g for g, _, _ in grams[k]] for k in names]))
    elif method != "tfidf":
        prints = [winnow(grams[k], w) for k in names] if method == "winnowing" else []
        for i in range(size):
            for j in range(i + 1, size):
                s = (jaccard(prints[i], prints[j]) if method == "winnowing"
                     else raw_similarity(files[names[i]], files[names[j]]))
                M[i, j] = M[j, i] = s
    return names, M, skipped

def pairs(names, M, threshold=0.5):
    found = [(names[i], names[j], float(M[i, j]))
             for i in range(len(names)) for j in range(i + 1, len(names))
             if M[i, j] >= threshold]
    return sorted(found, key=lambda p: -p[2])
