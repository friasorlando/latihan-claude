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

def cetak_ringkasan(pegawai):
    total_gaji = 0
    print("=" * 30)
    print("RINGKASAN GAJI SELURUH PEGAWAI")
    print("=" * 30)
    for nama, jabatan, pokok, tunjangan, potongan in pegawai:
        gaji_bersih = hitung_gaji(pokok, tunjangan, potongan)
        total_gaji += gaji_bersih
        print(f"{nama:<12} ({jabatan}) : Rp {gaji_bersih:,}")
    print("-" * 30)
    print(f"Total gaji   : Rp {total_gaji:,}")
    print(f"Rata-rata    : Rp {total_gaji // len(pegawai):,}")


for nama, jabatan, pokok, tunjangan, potongan in pegawai:
    cetak_laporan_pegawai(nama, jabatan, pokok, tunjangan, potongan)
    print()

cetak_ringkasan(pegawai)
