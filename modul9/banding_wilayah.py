import pandas as pd
import streamlit as st

st.set_page_config(page_title="Perbandingan Wilayah", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


def rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")


df = muat_data()
daftar_wilayah = sorted(df["wilayah"].unique())

st.title("Perbandingan Omzet Antar Wilayah")

col_sel1, col_sel2 = st.columns(2)
wilayah_1 = col_sel1.selectbox("Pilih Wilayah 1", daftar_wilayah, index=0)
wilayah_2 = col_sel2.selectbox("Pilih Wilayah 2", daftar_wilayah, index=1)

omzet_1 = df[df["wilayah"] == wilayah_1]["total"].sum()
omzet_2 = df[df["wilayah"] == wilayah_2]["total"].sum()
selisih = omzet_1 - omzet_2

# KPI Omzet & Selisih
k1, k2, k3 = st.columns(3)
k1.metric(f"Omzet {wilayah_1}", rupiah(omzet_1))
k2.metric(f"Omzet {wilayah_2}", rupiah(omzet_2))
k3.metric(
    f"Selisih ({wilayah_1} - {wilayah_2})",
    rupiah(abs(selisih)),
    delta=f"{selisih:+,.0f}".replace(",", "."),
)

# Grafik Garis Dua Wilayah
st.subheader("Tren Omzet Bulanan")
df_dua = df[df["wilayah"].isin([wilayah_1, wilayah_2])].set_index("tanggal")
tren = (
    df_dua.groupby("wilayah")["total"]
    .resample("MS")
    .sum()
    .unstack(0)
    .fillna(0)
)
st.line_chart(tren)