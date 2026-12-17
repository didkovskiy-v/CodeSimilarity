import csv, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).parents[1]

def cli(*args):
    return subprocess.run([sys.executable, "cli.py", *args], cwd=ROOT, capture_output=True, text=True, timeout=120)

def make(tmp_path):
    (tmp_path / "a.py").write_text("def f(a):\n    return a + 1\nprint(f(2))\n")
    (tmp_path / "b.py").write_text("def g(zz):\n    return zz + 1\nprint(g(2))\n")
    (tmp_path / "c.py").write_text("for i in range(9):\n    print(i * i)\n")
    return tmp_path

def test_cli_finds_pair_and_writes_csv(tmp_path):
    d = make(tmp_path)
    r = cli(str(d), "--method", "winnowing", "-n", "3", "--threshold", "0.8", "--csv", str(tmp_path / "r.csv"))
    assert r.returncode == 0 and "a.py" in r.stdout and "b.py" in r.stdout and "c.py" not in r.stdout.split("Файлов")[0]
    rows = list(csv.reader(open(tmp_path / "r.csv", encoding="utf-8")))
    assert rows[0] == ["file_a", "file_b", "similarity"] and len(rows) == 2

def test_cli_reports_broken_file(tmp_path):
    d = make(tmp_path)
    (d / "bad.py").write_text("def (")
    r = cli(str(d))
    assert r.returncode == 0 and "Пропущен bad.py" in r.stdout

def test_cli_template_and_all_methods(tmp_path):
    d = make(tmp_path)
    (tmp_path / "t.txt").write_text("print(1)\n")
    for m in ("baseline", "tfidf", "winnowing", "copydetect"):
        assert cli(str(d), "--method", m, "-n", "3", "--template", str(tmp_path / "t.txt")).returncode == 0

def test_cli_rejects_unknown_method(tmp_path):
    assert cli(str(make(tmp_path)), "--method", "magic").returncode != 0

def test_cli_copydetect_default_n_is_in_characters(tmp_path):
    d = make(tmp_path)
    r = cli(str(d), "--method", "copydetect", "--threshold", "0.0")
    assert r.returncode == 0 and "Файлов: 3" in r.stdout
