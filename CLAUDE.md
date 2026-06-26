# Latihan Claude Code

Project ini adalah sandbox untuk belajar dan bereksperimen dengan fitur-fitur Claude Code.

## Tujuan Project
- Menguasai fitur-fitur Claude Code satu per satu
- Mencoba berbagai workflow yang didukung Claude
- Membangun intuisi kapan dan bagaimana menggunakan tiap fitur

---

## Roadmap Belajar

### Level 1 — Dasar (Mulai di sini)
- [x] **Edit file** — minta Claude mengubah kode yang sudah ada
- [x] **Buat file baru** — minta Claude membuat file dari scratch
- [x] **Baca dan jelaskan kode** — paste kode, minta Claude menjelaskannya
- [x] **Debug** — tempel error message, minta Claude mencari penyebabnya

### Level 2 — Navigasi Codebase
- [x] **Grep & Glob** — minta Claude mencari simbol atau pola di seluruh project
- [x] **"Di mana X didefinisikan?"** — latih Claude menelusuri kode
- [x] **Refactor** — ubah nama fungsi/variabel di banyak file sekaligus

### Level 3 — Workflow Git
- [ ] **`git status` + diff** — minta Claude merangkum perubahan
- [ ] **Commit message** — minta Claude menulis pesan commit yang bagus
- [ ] **Pull Request** — minta Claude membuat PR lewat `gh`

### Level 4 — Fitur Lanjutan
- [ ] **Tasks** — biarkan Claude memecah tugas besar menjadi langkah-langkah
- [ ] **Multi-file edit** — ubah beberapa file dalam satu instruksi
- [ ] **`/code-review`** — minta Claude mereview diff sebelum commit
- [ ] **/simplify** — minta Claude menyederhanakan kode yang sudah ada
- [ ] **Memory** — ajarkan Claude sesuatu, lihat apakah ia ingat di sesi berikutnya

### Level 5 — Otomasi
- [ ] **Hooks** — konfigurasi perintah yang berjalan otomatis sebelum/sesudah aksi
- [ ] **Scheduled tasks** — jalankan Claude secara terjadwal
- [ ] **`/loop`** — jalankan perintah berulang dengan interval

---

## Catatan Penting

- **Tanya "kenapa", bukan hanya "apa"** — kalau Claude melakukan sesuatu yang menarik, tanya kenapa ia memilih pendekatan itu.
- **Coba tolak dulu** — kalau Claude menyarankan sesuatu, coba tolak dan lihat bagaimana ia merespons.
- **Eksperimen bebas** — project ini tidak ada konsekuensinya, jadi bebas bereksperimen.

---

## Eksperimen yang Sudah Dicoba

Catat di sini setiap eksperimen supaya progress bisa dilacak:

| Tanggal | Fitur | Catatan |
|---------|-------|---------|
| 2026-06-26 | Install Python | Berhasil install Python dari nol |
| 2026-06-26 | Buat file baru | Claude membuat `latihan_01.py` dari scratch |
| 2026-06-26 | Debug | Menemukan & memperbaiki `ZeroDivisionError` di `latihan_01.py` |
| 2026-06-26 | Edit file | Claude mengedit fungsi `tampilkan_laporan` untuk handle nilai kosong |
| 2026-06-26 | Grep | Mencari semua fungsi mengandung kata 'laporan' di seluruh file Python |
| 2026-06-26 | Glob | Menampilkan semua file .py di folder Latihan |
| 2026-06-26 | Refactor | Mengganti nama fungsi `tampilkan_laporan` → `cetak_laporan` di 4 file sekaligus |
| 2026-06-26 | Di mana X didefinisikan? | Menemukan fungsi `hitung_gaji` ada di `pegawai.py` baris 1 |

---

## Tips dari Claude

1. **Instruksi spesifik = hasil lebih baik.** "Tambahkan validasi email di fungsi `registerUser` di `auth.py`" jauh lebih baik dari "tambahkan validasi".
2. **Konteks membantu.** Sebutkan bahasa, framework, atau batasan yang relevan.
3. **Iterasi cepat.** Kalau hasil pertama belum tepat, langsung koreksi — jangan mulai dari awal.
4. **Biarkan Claude membaca kode sendiri.** Tidak perlu paste seluruh file; Claude bisa membaca file langsung lewat path.
