def hitung_gaji(gaji_pokok, tunjangan, potongan):
    return gaji_pokok + tunjangan - potongan


def cetak_laporan_pegawai(nama, jabatan, gaji_pokok, tunjangan, potongan):
    gaji_bersih = hitung_gaji(gaji_pokok, tunjangan, potongan)
    print(f"Nama        : {nama}")
    print(f"Jabatan     : {jabatan}")
    print(f"Gaji Pokok  : Rp {gaji_pokok:,}")
    print(f"Tunjangan   : Rp {tunjangan:,}")
    print(f"Potongan    : Rp {potongan:,}")
    print(f"Gaji Bersih : Rp {gaji_bersih:,}")


# --- Data pegawai ---
pegawai = [
    ("Sari", "Manager", 8000000, 2000000, 500000),
    ("Doni", "Staff", 4000000, 500000, 200000),
    ("Rina", "Supervisor", 6000000, 1000000, 300000),
]

for nama, jabatan, pokok, tunjangan, potongan in pegawai:
    cetak_laporan_pegawai(nama, jabatan, pokok, tunjangan, potongan)
    print()
