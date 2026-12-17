"""Обёртка над готовой библиотекой copydetect (для сравнения с нашими методами)."""
import tempfile
import zlib
from pathlib import Path
import numpy as np

def _stable_hash(text):
    return zlib.crc32(text.encode("utf-8"))

def _pin_hash():
    """copydetect считает хэши k-грамм встроенной hash(), а она для строк случайна при каждом запуске
    Python (PYTHONHASHSEED). Из-за этого его сходство менялось от запуска к запуску.
    Подменяем hash в модуле библиотеки на crc32: результаты воспроизводимы."""
    import copydetect.utils as cu
    cu.hash = _stable_hash

def copydetect_matrix(files, noise=4, guarantee=7):
    """Симметричная матрица. noise = длина k-граммы в СИМВОЛАХ очищенного текста (не в токенах),
    guarantee = noise + размер окна - 1."""
    from copydetect import CopyDetector
    _pin_hash()
    names = list(files)
    M = np.eye(len(names))
    if len(names) < 2:
        return names, M
    with tempfile.TemporaryDirectory() as tmp:
        for i, name in enumerate(names):  # имена заменяем номерами: так нет проблем с путями
            Path(tmp, f"{i}.py").write_text(files[name], encoding="utf-8")
        det = CopyDetector(test_dirs=[tmp], extensions=["py"], noise_t=noise,
                           guarantee_t=max(guarantee, noise), autoopen=False, silent=True)
        det.run()
        order = [int(Path(f).stem) for f in det.test_files]
        S = det.similarity_matrix[:, :, 0]
        for a, ia in enumerate(order):
            for b, ib in enumerate(order):
                if ia != ib:
                    M[ia, ib] = max(S[a, b], S[b, a])
    return names, M
