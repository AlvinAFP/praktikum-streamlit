import random
from datetime import date, timedelta
import pandas as pd

# 8 baris pertama persis seperti Tabel 4.3 di modul[cite: 1]
data_awal = [
    ("T001", "2026-01-01", "Buku Pemrograman Python", "Buku", "Surabaya", 4, 120000),
    ("T002", "2026-01-04", "Spidol Papan Tulis", "Alat Tulis", "Makassar", 11, 12000),
    ("T003", "2026-01-04", "Headset", "Elektronik", "Surabaya", 2, 150000),
    ("T004", "2026-01-07", "Buku Pemrograman Python", "Buku", "Jakarta", 4, 120000),
    ("T005", "2026-01-09", "Spidol Papan Tulis", "Alat Tulis", "Bandung", 8, 12000),
    ("T006", "2026-01-09", "Flashdisk 32GB", "Elektronik", "Surabaya", 2, 65000),
    ("T007", "2026-01-12", "Pulpen Gel", "Alat Tulis", "Surabaya", 19, 4000),
    ("T008", "2026-01-16", "Flashdisk 32GB", "Elektronik", "Bandung", 8, 65000),
]

katalog = [
    ("Buku Pemrograman Python", "Buku", 120000),
    ("Buku Statistika Terapan", "Buku", 95000),
    ("Buku Basis Data", "Buku", 110000),
    ("Spidol Papan Tulis", "Alat Tulis", 12000),
    ("Pulpen Gel", "Alat Tulis", 4000),
    ("Binder A5", "Alat Tulis", 25000),
    ("Headset", "Elektronik", 150000),
    ("Flashdisk 32GB", "Elektronik", 65000),
    ("Mouse Wireless", "Elektronik", 120000),
    ("Tas Ransel", "Perlengkapan", 250000),
    ("Botol Minum", "Perlengkapan", 45000),
    ("Payung Lipat", "Perlengkapan", 55000),
]
wilayah_list = ["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]

random.seed(42)
rows = list(data_awal)
start_date = date(2026, 1, 17)

for i in range(9, 181):
    id_tx = f"T{i:03d}"
    tgl = (start_date + timedelta(days=int((i - 9) * 164 / 171))).isoformat()
    prod, kat, harga = random.choice(katalog)
    wil = random.choice(wilayah_list)
    jml = random.randint(1, 5) if harga >= 120000 else random.randint(3, 18)
    rows.append((id_tx, tgl, prod, kat, wil, jml, harga))

df = pd.DataFrame(
    rows,
    columns=["id_transaksi", "tanggal", "produk", "kategori", "wilayah", "jumlah", "harga_satuan"],
)
df.to_csv("data/penjualan.csv", index=False)
df.to_excel("data/penjualan.xlsx", index=False)
print("Sukses! data/penjualan.csv dan data/penjualan.xlsx (180 baris) berhasil dibuat.")