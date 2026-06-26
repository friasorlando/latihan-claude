def hitung_rata_rata(angka):
    total = 0
    for n in angka:
        total += n
    return total / len(angka)


def cari_nilai_terbesar(angka):
    terbesar = angka[0]
    for n in angka:
        if n > terbesar:
            terbesar = n
    return terbesar


def cetak_laporan(nama, nilai_list):
    print(f"Siswa     : {nama}")
    print(f"Nilai     : {nilai_list}")
    if len(nilai_list) == 0:
        print("Tidak ada nilai")
        return
    rata = hitung_rata_rata(nilai_list)
    terbesar = cari_nilai_terbesar(nilai_list)
    print(f"Rata-rata : {rata:.1f}")
    print(f"Nilai tertinggi: {terbesar}")


# --- Data siswa ---
siswa = [
    ("Andi", [80, 90, 75, 85]),
    ("Budi", [60, 70, 65]),
    ("Citra", []),          # <-- siswa tanpa nilai
    ("Dina", [95, 100, 88, 92, 77]),
]

for nama, nilai in siswa:
    cetak_laporan(nama, nilai)
    print()
