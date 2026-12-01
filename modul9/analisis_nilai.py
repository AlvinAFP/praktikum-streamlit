import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Analisis Nilai Mahasiswa", layout="wide")


@st.cache_data
def muat_nilai(path):
    df = pd.read_csv(path)
    df["nilai_akhir"] = 0.4 * df["nilai_uts"] + 0.6 * df["nilai_uas"]
    return df


df = muat_nilai("data/nilai.csv")

st.sidebar.header("Filter Data")
semua_prodi = sorted(df["prodi"].unique())
prodi_pilih = st.sidebar.multiselect(
    "Program Studi", semua_prodi, default=semua_prodi
)

hasil = df[df["prodi"].isin(prodi_pilih)]

st.title("Dasbor Analisis Nilai Mahasiswa")
if hasil.empty:
    st.warning("Pilih minimal satu program studi pada sidebar.")
    st.stop()

# KPI
rata_akhir = hasil["nilai_akhir"].mean()
maks_akhir = hasil["nilai_akhir"].max()
persen_lulus = (hasil["nilai_akhir"] >= 60).mean() * 100

k1, k2, k3 = st.columns(3)
k1.metric("Rata-rata Nilai Akhir", f"{rata_akhir:.2f}")
k2.metric("Nilai Tertinggi", f"{maks_akhir:.2f}")
k3.metric("Persentase Lulus (>= 60)", f"{persen_lulus:.1f}%")

# Grafik
kol_kiri, kol_kanan = st.columns(2)

with kol_kiri:
    st.subheader("Rata-rata Nilai Akhir per Prodi")
    rata_prodi = hasil.groupby("prodi", as_index=False)["nilai_akhir"].mean()
    st.bar_chart(rata_prodi, x="prodi", y="nilai_akhir")

with kol_kanan:
    st.subheader("Distribusi Nilai Akhir")
    cacah, tepi = np.histogram(hasil["nilai_akhir"], bins=5)
    label = [
        f"{i + 1:02d}: {tepi[i]:.1f}-{tepi[i + 1]:.1f}"
        for i in range(len(cacah))
    ]
    hist_df = pd.DataFrame({"rentang": label, "mahasiswa": cacah})
    st.bar_chart(hist_df, x="rentang", y="mahasiswa")

st.subheader("Data Nilai Mahasiswa")
st.dataframe(hasil, hide_index=True)