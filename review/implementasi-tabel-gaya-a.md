# Implementasi tabel gaya A

Pilihan pengguna: A, formal dengan garis horizontal tanpa garis vertikal.

## Cakupan

- 25 tabel: Bab 2 (3), Bab 4 (14), Bab 5 (4), dan Lampiran A (4).
- Isi 212 baris data, sitasi, label, serta susunan kolom dipertahankan.
- Berkas Bab 3 tidak diubah; hash sumber diverifikasi terhadap sebelum implementasi.

## Perubahan

- Gaya bersama di `Project/tables/formal-styles.tex`, dimuat oleh `Project/laporan.tex`.
- Huruf tabel 11,5 pt dengan jarak baris 14,5 pt dan ruang tambahan di sekitar garis horizontal.
- Proporsi lebar kolom disesuaikan dengan isi; uraian rata kiri dan angka rata kanan.
- Garis antarbaris tipis berwarna abu-abu; garis atas, kepala, dan penutup berwarna hitam.
- Kode aktor, kebutuhan, dan kasus uji dijaga agar tidak terpotong di tengah kode.
- Judul kolom dan keterangan lanjutan diulang pada tabel panjang.
- Tabel deskripsi use case, batas layanan, dan rekaman bukti dipertahankan utuh pada satu halaman.
- Tabel deskripsi use case dimulai pada halaman baru setelah diagram agar tidak melewati batas bawah halaman.

## Verifikasi

- `oleafly --json build`: berhasil, tanpa error dan tanpa referensi/sitasi tidak terdefinisi.
- Semua 25 tabel tetap tercantum dalam daftar tabel.
- Perbandingan isi baris dengan sebelum implementasi: 212 baris identik setelah mengabaikan pembungkus format.
- Semua halaman awal tabel dirender untuk pemeriksaan; tabel lima kolom dan contoh tabel lanjutan diperiksa pada ukuran baca.
- Tidak ada peringatan kotak melampaui batas pada bagian yang diubah.
- Dua peringatan kotak melebar pada diagram Bab 3 tetap ada; bagian tersebut berada di luar cakupan perubahan.
- PDF akhir: 112 halaman, dibandingkan 104 halaman sebelum penataan tabel.

Hasil terstruktur terdapat di `review/opsi-tabel/validasi-implementasi.json`, `review/opsi-tabel/hasil-build.json`, dan `review/opsi-tabel/ringkasan-verifikasi.json`.
