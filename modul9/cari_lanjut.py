import pandas as pd
import streamlit as st

st.set_page_config(page_title="Pencarian Lanjutan", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


df = muat_data()

st.title("Pencarian Multi-Kata Kunci & Filter Harga")

kata_input = st.text_input(
    "Kata kunci (pisahkan dengan koma jika lebih dari satu)",
    placeholder="mis. buku, mouse, headset",
)
pilihan = ["Semua kolom teks", "produk", "kategori", "wilayah"]
kolom = st.selectbox("Cari pada kolom", pilihan)

harga_min = int(df["harga_satuan"].min())
harga_max = int(df["harga_satuan"].max())
rentang_harga = st.slider(
    "Rentang Harga Satuan (Rp)",
    harga_min,
    harga_max,
    (harga_min, harga_max),
    step=5000,
)

# Filter harga terlebih dahulu
hasil = df[df["harga_satuan"].between(rentang_harga[0], rentang_harga[1])]

# Filter multi-kata kunci dipisahkan koma
if kata_input.strip():
    daftar_kata = [
        k.strip().lower() for k in kata_input.split(",") if k.strip()
    ]
    kolom_teks = (
        ["produk", "kategori", "wilayah"]
        if kolom == "Semua kolom teks"
        else [kolom]
    )

    kondisi_kata = pd.Series(False, index=hasil.index)
    for k in daftar_kata:
        cocok_k = hasil[kolom_teks].apply(
            lambda s: s.str.contains(k, case=False, na=False, regex=False)
        )
        kondisi_kata = kondisi_kata | cocok_k.any(axis=1)

    hasil = hasil[kondisi_kata]

st.write(f"Ditemukan **{len(hasil)}** transaksi yang sesuai.")

if hasil.empty:
    st.warning("Tidak ada data yang cocok dengan kriteria pencarian.")
else:
    st.dataframe(hasil, hide_index=True)
    st.download_button(
        "Unduh Hasil Pencarian (CSV)",
        data=hasil.to_csv(index=False).encode("utf-8"),
        file_name="hasil_pencarian_lanjut.csv",
        mime="text/csv",
    )