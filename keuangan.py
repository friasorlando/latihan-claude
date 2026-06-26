def hitung_saldo(pemasukan, pengeluaran):
    return pemasukan - pengeluaran


def cetak_laporan_keuangan(nama, pemasukan, pengeluaran):
    saldo = hitung_saldo(pemasukan, pengeluaran)
    print(f"Nama        : {nama}")
    print(f"Pemasukan   : Rp {pemasukan:,}")
    print(f"Pengeluaran : Rp {pengeluaran:,}")
    print(f"Saldo       : Rp {saldo:,}")
    if saldo < 0:
        print("Status: DEFISIT - pengeluaran melebihi pemasukan!")
    else:
        print("Status: AMAN")


# --- Data keuangan ---
data = [
    ("Frias", 5000000, 3200000),
    ("Andi", 4000000, 4500000),
    ("Budi", 6000000, 2000000),
]

for nama, masuk, keluar in data:
    cetak_laporan_keuangan(nama, masuk, keluar)
    print()
