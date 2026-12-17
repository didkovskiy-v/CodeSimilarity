"""Метрики: baseline (difflib), TF-IDF + косинус, winnowing + Жаккар."""
import difflib, zlib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

METHODS = ("baseline", "tfidf", "winnowing", "copydetect")

def winnow(grams, w=4):
    """{хэш: [(строка_с, строка_по), ...]}"""
    hashes = [zlib.crc32(g.encode()) for g, _, _ in grams]
    prints = {}
    if not hashes:
        return prints
    last = None
    for start in range(max(1, len(hashes) - w + 1)):
        window = range(start, min(start + w, len(hashes)))
        i = min(window, key=lambda j: (hashes[j], -j))
        if i != last:
            prints.setdefault(hashes[i], []).append(grams[i][1:])
            last = i
    return prints

def jaccard(a, b):
    a, b = set(a), set(b)
    return len(a & b) / len(a | b) if a | b else 0.0

def tfidf_matrix(docs):
    if not any(docs):
        return [[0.0] * len(docs) for _ in docs]
    return cosine_similarity(TfidfVectorizer(analyzer=lambda d: d).fit_transform(docs))

def raw_similarity(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
