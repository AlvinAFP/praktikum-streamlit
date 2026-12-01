import platform
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Dasbor Penjualan (Deploy)", layout="wide")
VERSI = "1.1"
KOLOM_WAJIB = {"id_transaksi","tanggal","produk","kategori","wilayah","jumlah","harga_satuan"}
BERKAS_BAWAAN = Path(__file__).resolve().parent.parent / "data" / "penjualan.csv"

def rahasia(nama, bawaan=None):
    try: return st.secrets[nama]
    except Exception: return bawaan

def rupiah(angka): return "Rp " + f"{angka:,.0f}".replace(",", ".")

def siapkan(df):
    df["tanggal"] = pd.to_datetime(df["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df

@st.cache_data
def muat_bawaan(path): return siapkan(pd.read_csv(path))

if rahasia("LINGKUNGAN") == "server": st.info("MODE SERVER")
else: st.warning("MODE LOKAL")

peran = "admin"
try:
    akses = st.secrets["kode_akses"]
    kode = st.sidebar.text_input("Kode akses", type="password")
    if kode == akses["admin"]: peran = "admin"
    elif kode == akses["tamu"]: peran = "tamu"
    else:
        st.title("Dasbor Penjualan")
        st.info("Masukkan kode akses admin atau tamu pada sidebar.")
        st.stop()
except Exception: peran = "admin"

st.sidebar.header("Pengaturan")
unggahan = st.sidebar.file_uploader("Unggah CSV/Excel (opsional)", type=["csv", "xlsx"])
if unggahan is None: df = muat_bawaan(str(BERKAS_BAWAAN))
else:
    mentah = pd.read_excel(unggahan) if unggahan.name.lower().endswith(".xlsx") else pd.read_csv(unggahan)
    kurang = KOLOM_WAJIB - set(mentah.columns)
    if kurang:
        st.error("Kolom wajib kurang: " + ", ".join(sorted(kurang)))
        st.stop()
    df = siapkan(mentah)

kategori = st.sidebar.multiselect("Kategori", sorted(df["kategori"].unique()), default=sorted(df["kategori"].unique()))
wilayah = st.sidebar.multiselect("Wilayah", sorted(df["wilayah"].unique()), default=sorted(df["wilayah"].unique()))
kata = st.sidebar.text_input("Cari produk", placeholder="mis. buku")

with st.sidebar.expander("Info lingkungan"):
    st.write(f"OS: {platform.system()} - Python: {platform.python_version()} - Streamlit: {st.__version__}")

hasil = df[df["kategori"].isin(kategori) & df["wilayah"].isin(wilayah)]
if kata: hasil = hasil[hasil["produk"].str.contains(kata, case=False, na=False, regex=False)]

st.title("Dasbor Penjualan")
st.caption(f"Praktikum 10 - versi aplikasi {VERSI} - Peran: {peran.upper()}")

if hasil.empty:
    st.warning("Tidak ada data cocok.")
    st.stop()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Omzet", rupiah(hasil["total"].sum()))
k2.metric("Transaksi", len(hasil))
k3.metric("Unit Terjual", int(hasil["jumlah"].sum()))
k4.metric("Rata-rata/Transaksi", rupiah(hasil["total"].mean()))

kiri, kanan = st.columns(2)
with kiri:
    st.subheader("Omzet per Kategori")
    st.bar_chart(hasil.groupby("kategori", as_index=False)["total"].sum(), x="kategori", y="total")
with kanan:
    st.subheader("Tren Omzet Bulanan")
    st.line_chart(hasil.set_index("tanggal")["total"].resample("MS").sum().rename("omzet"))

st.subheader("Data Terfilter")
st.dataframe(hasil, hide_index=True)

if peran == "admin":
    st.download_button("Unduh data terfilter (CSV)", data=hasil.to_csv(index=False).encode("utf-8"), file_name="penjualan_terfilter.csv", mime="text/csv")
else:
    st.caption("Mode Tamu: Fitur unduh data dinonaktifkan.")