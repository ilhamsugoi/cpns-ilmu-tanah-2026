# Info Formasi CPNS Ilmu Tanah 2026

Portal pencarian cepat formasi CASN 2026 khusus untuk mahasiswa & alumni **S-1 Ilmu Tanah**, **Manajemen / Pengelolaan Sumber Daya Lahan**, rumpun **Pertanian / Ilmu Pertanian**, serta bonus **PPPK S-1 Semua Jurusan**.

🌐 **Website Live:** https://cpns-ilmu-tanah-2026.netlify.app

## Fitur Utama
- **Kategori Status Linieritas:** Memisahkan formasi `S-1 Ilmu Tanah` eksplisit, jurusan terkait (`Sumber Daya Lahan` & `Pertanian / Ilmu Pertanian`), serta bonus `PPPK S-1 Semua Jurusan`.
- **Alamat Kantor & Provinsi:** 100% formasi dilengkapi nama kantor induk, alamat kantor, kota/provinsi, filter provinsi, dan tombol langsung ke Google Maps.
- **Klasifikasi Fungsional / Pelaksana:** Otomatis dari kode jabatan resmi BKN (`JF` = Jabatan Fungsional, `JP` = Jabatan Pelaksana).
- **Analisis Persaingan & Peluang:** Grafik jumlah jurusan pesaing per jabatan, rasio jurusan per kursi, top 10 peluang terbaik khusus S-1 Ilmu Tanah, serta catatan strategis per formasi.
- **Unduh Hasil Filter (.xlsx & .csv):** Ekspor langsung data yang sedang terfilter dari browser ke Excel atau CSV.
- **Simpan & Bandingkan Formasi:** Bookmark formasi incaran di browser (`localStorage`) dan bandingkan berdampingan.

## Cara Update Data Formasi
Jika BKN menambahkan instansi atau pembaruan formasi baru di portal SSCASN:

1. Buka `https://api-rekrutmen.bkn.go.id/portal/api/spf` di browser, tekan **Ctrl + S**, dan simpan sebagai `spf.json` di folder root repo ini *(file `spf.json` di-ignore oleh Git agar repo tetap ringan)*.
2. Jalankan script pembaruan:
   ```powershell
   .\update.ps1
   ```
3. Commit dan push perubahan ke GitHub (`main`):
   ```powershell
   git add web/
   git commit -m "Update data formasi SSCASN"
   git push
   ```
   Jika repo sudah terhubung ke Netlify Git Continuous Deployment, situs akan otomatis ter-deploy ulang dalam hitungan detik.

---
Disusun oleh **ilhamsugoi** • Sumber data: [SSCASN BKN](https://sscasn.bkn.go.id/daftar-formasi)
