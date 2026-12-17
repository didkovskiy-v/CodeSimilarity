import io, zipfile
from pathlib import Path
import plotly.express as px
import streamlit as st
from core.compare import matrix, pairs
from core.highlight import matches, to_html
from core.metrics import METHODS

st.set_page_config(page_title="Сходство решений", layout="wide")
st.title("Сходство решений на Python")

with st.sidebar:
    uploads = st.file_uploader("Файлы .py или zip", type=["py", "zip"], accept_multiple_files=True)
    folder = st.text_input("Или папка с решениями", "data/task_palindrome")
    method = st.selectbox("Метод", METHODS, index=1)
    if method == "copydetect":
        n = st.slider("k для copydetect (в СИМВОЛАХ очищенного текста)", 4, 40, 25)
    else:
        n = st.slider("Длина n-граммы (в токенах)", 2, 8, 4)
    w = st.slider("Окно winnowing", 2, 10, 4)
    threshold = st.slider("Порог", 0.0, 1.0, 0.6, 0.05)

files = {}
for u in uploads or []:
    if u.name.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(u.getvalue())) as z:
            files.update({i: z.read(i).decode("utf-8", "replace")
                          for i in z.namelist() if i.endswith(".py")})
    else:
        files[u.name] = u.getvalue().decode("utf-8", "replace")
if not uploads and folder and Path(folder).is_dir():
    files = {f.name: f.read_text("utf-8", errors="replace") for f in sorted(Path(folder).glob("*.py"))}

if len(files) < 2:
    st.info("Загрузите хотя бы два файла или укажите папку с решениями.")
    st.stop()

names, M, skipped = matrix(files, method, n, w)
for name, err in skipped:
    st.warning(f"Пропущен {name}: {err}")
st.plotly_chart(px.imshow(M, x=names, y=names, zmin=0, zmax=1, color_continuous_scale="Reds"))

found = pairs(names, M, threshold)
if not found:
    st.info("Пар выше порога нет. Попробуйте снизить порог.")
    st.stop()
st.dataframe([{"Файл A": a, "Файл B": b, "Сходство": round(s, 3)} for a, b, s in found])
a, b, s = st.selectbox("Пара", found, format_func=lambda p: f"{p[0]} ↔ {p[1]} ({p[2]:.2f})")
ra, rb = matches(files[a], files[b], n, w)
for col, name, ranges in zip(st.columns(2), (a, b), (ra, rb)):
    col.subheader(name)
    col.markdown(to_html(files[name], ranges), unsafe_allow_html=True)
