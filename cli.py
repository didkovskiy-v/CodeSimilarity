import argparse, csv
from pathlib import Path
from core.compare import matrix, pairs
from core.metrics import METHODS

p = argparse.ArgumentParser(description="Поиск похожих решений на Python")
p.add_argument("folder")
p.add_argument("--method", choices=METHODS, default="tfidf")
p.add_argument("-n", type=int, default=None,
               help="длина n-граммы в токенах (по умолчанию 4); для copydetect в символах (по умолчанию 25)")
p.add_argument("-w", type=int, default=4)
p.add_argument("--threshold", type=float, default=0.6)
p.add_argument("--template", help="файл с общим кодом из условия")
p.add_argument("--csv", help="куда сохранить отчёт")
a = p.parse_args()

root = Path(a.folder)
files = {str(f.relative_to(root)): f.read_text("utf-8", errors="replace")
         for f in sorted(root.rglob("*.py"))}
template = Path(a.template).read_text("utf-8") if a.template else ""
n = a.n or (25 if a.method == "copydetect" else 4)
names, M, skipped = matrix(files, a.method, n, a.w, template)
for name, err in skipped:
    print(f"Пропущен {name}: {err}")
found = pairs(names, M, a.threshold)
for x, y, s in found:
    print(f"{s:.2f}  {x}  <->  {y}")
print(f"Файлов: {len(names)}, подозрительных пар: {len(found)}")
if a.csv:
    with open(a.csv, "w", newline="", encoding="utf-8") as out:
        csv.writer(out).writerows([("file_a", "file_b", "similarity"), *found])
