def cek_stok(stok, minimum):
    if stok <= minimum:
        return "HABIS - perlu restock!"
    return "AMAN"


def cetak_laporan_barang(nama_barang, stok, minimum, harga):
    status = cek_stok(stok, minimum)
    total_nilai = stok * harga
    print(f"Barang      : {nama_barang}")
    print(f"Stok        : {stok} pcs")
    print(f"Harga       : Rp {harga:,}")
    print(f"Total Nilai : Rp {total_nilai:,}")
    print(f"Status      : {status}")


# --- Data inventory toko ---
barang = [
    ("Beras 5kg", 10, 5, 65000),
    ("Minyak Goreng", 3, 5, 20000),
    ("Gula Pasir", 20, 5, 15000),
    ("Tepung Terigu", 0, 5, 12000),
]

for nama, stok, minimum, harga in barang:
    cetak_laporan_barang(nama, stok, minimum, harga)
    print()
