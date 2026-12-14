# app.py
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model_tpt_kmeans.joblib"
DATA_PATH = BASE_DIR / "hasil_clustering_tpt_2024_2025.csv"

st.set_page_config(
    page_title="Clustering TPT 2024-2025",
    page_icon="📊",
    layout="wide",
)

st.title("Pengelompokan TPT Provinsi Indonesia Tahun 2024-2025")
st.write(
    "Aplikasi pengelompokan provinsi menggunakan algoritma K-Means "
    "berdasarkan TPT Februari dan Agustus (data gabungan 2024 dan 2025)."
)

# Pastikan file hasil training sudah tersedia.
if not MODEL_PATH.exists() or not DATA_PATH.exists():
    st.error(
        "File model atau hasil clustering belum tersedia. "
        "Jalankan train_model.py terlebih dahulu untuk membuat "
        "model_tpt_kmeans.joblib dan hasil_clustering_tpt_2024_2025.csv, "
        "kemudian unggah kedua file tersebut ke repository GitHub."
    )
    st.stop()

@st.cache_resource
def load_model(path):
    return joblib.load(path)

@st.cache_data
def load_results(path):
    return pd.read_csv(path)

paket = load_model(str(MODEL_PATH))
hasil = load_results(str(DATA_PATH))

required_columns = {
    "Tahun", "Provinsi", "TPT_Februari", "TPT_Agustus", "Cluster", "Kategori"
}
if not required_columns.issubset(hasil.columns):
    st.error("Kolom pada hasil_clustering_tpt_2024_2025.csv tidak sesuai.")
    st.stop()

kategori_tersedia = ["Rendah", "Sedang", "Tinggi"]
tahun_tersedia = sorted(hasil["Tahun"].unique().tolist())

# Filter di sidebar
st.sidebar.header("Filter")
tahun_pilihan = st.sidebar.multiselect(
    "Tahun", options=tahun_tersedia, default=tahun_tersedia
)
pilihan = st.sidebar.multiselect(
    "Kategori", options=kategori_tersedia, default=kategori_tersedia
)
tampil = hasil[
    hasil["Kategori"].isin(pilihan) & hasil["Tahun"].isin(tahun_pilihan)
].copy()

# Ringkasan
c1, c2, c3, c4 = st.columns(4)
c1.metric("Jumlah provinsi", hasil["Provinsi"].nunique())
c2.metric("Tahun data", ", ".join(str(t) for t in tahun_tersedia))
c3.metric("Jumlah kategori", hasil["Kategori"].nunique())
c4.metric("Variabel TPT", "Februari & Agustus")

st.divider()
st.subheader("Hasil pengelompokan provinsi")
st.dataframe(tampil, use_container_width=True, hide_index=True)

st.subheader("Jumlah provinsi pada setiap kategori per tahun")
jumlah = (
    pd.crosstab(tampil["Kategori"], tampil["Tahun"])
    .reindex(kategori_tersedia, fill_value=0)
)
st.bar_chart(jumlah)

st.subheader("Visualisasi hasil clustering")
st.scatter_chart(
    tampil,
    x="TPT_Februari",
    y="TPT_Agustus",
    color="Kategori",
    size=80,
)

st.subheader("Rata-rata TPT setiap kategori")
profil = (
    tampil.groupby("Kategori")[["TPT_Februari", "TPT_Agustus"]]
    .mean()
    .reindex(kategori_tersedia)
    .dropna(how="all")
)
st.dataframe(profil.round(2), use_container_width=True)

if len(tahun_tersedia) > 1:
    st.subheader("Perubahan kategori provinsi antar tahun")
    pivot = hasil.pivot(index="Provinsi", columns="Tahun", values="Kategori")
    awal, akhir = tahun_tersedia[0], tahun_tersedia[-1]
    hanya_berubah = st.checkbox(
        f"Tampilkan hanya provinsi yang berpindah kategori ({awal} → {akhir})",
        value=True,
    )
    if hanya_berubah:
        pivot = pivot[pivot[awal] != pivot[akhir]]
    st.dataframe(pivot, use_container_width=True)

st.divider()
st.subheader("Prediksi kategori data TPT baru")
col1, col2 = st.columns(2)
with col1:
    feb = st.number_input(
        "TPT Februari (%)", min_value=0.0, max_value=100.0, value=4.0, step=0.1
    )
with col2:
    ags = st.number_input(
        "TPT Agustus (%)", min_value=0.0, max_value=100.0, value=4.0, step=0.1
    )

if st.button("Prediksi kategori", type="primary"):
    X_baru = pd.DataFrame([[feb, ags]], columns=paket["features"])
    X_baru_scaled = paket["scaler"].transform(X_baru)
    cluster = int(paket["model"].predict(X_baru_scaled)[0])
    kategori = paket["cluster_names"][cluster]
    st.success(f"Kategori TPT yang diprediksi: **{kategori}**")
    st.caption(
        "Hasil prediksi berdasarkan model K-Means yang telah dilatih "
        "menggunakan data TPT provinsi gabungan tahun 2024 dan 2025."
    )
