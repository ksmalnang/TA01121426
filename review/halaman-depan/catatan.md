# Halaman awal laporan: susunan, perataan, dan daftar pendukung

Pekerjaan mengikuti gambar pedoman serta koreksi pengguna pada 29 November 2026. PDF utama: `Project/laporan.pdf`.

## Urutan yang diterapkan

1. Sampul depan, satu halaman.
2. Lembar pengesahan.
3. Abstrak.
4. Abstract.
5. Kata pengantar.
6. Daftar isi.
7. Daftar istilah.
8. Daftar tabel.
9. Daftar gambar.
10. Daftar lampiran.
11. Daftar simbol.

Surat pernyataan dan sampul dalam yang identik tidak disertakan dalam dokumen hasil kompilasi. Sumber surat pernyataan lama tetap tersedia sebagai berkas template yang tidak dipanggil.

## Lembar pengesahan dan sampul

- Kalimat pengesahan, nama/NRP, Dengan judul, dan seluruh baris judul rata tengah. Perintah perataan berada di dalam minipage agar berlaku pada teksnya.
- Dua kolom tanda tangan memakai nama Wanda Gusdya Purnama, ST., MT., serta Moch. Ilham Anugrah, ST., M.Sc.Eng.
- Tanggal pengesahan tetap berupa ruang isian sesuai jawaban pengguna.
- Sampul memakai Times New Roman asli 15/13/12 pt, spasi tunggal, logo setelah nama/NRP, dan margin kiri 3,5 cm, kanan 2 cm, atas/bawah 3 cm. Font disertakan dalam `Project/fonts/`.
- Judul daftar isi dan daftar lampiran diratakan ke tengah seperti judul daftar lainnya.

## Isi daftar baru

- `Project/a6-daftaristilah.tex` menggantikan daftar singkatan lama dan memuat 46 istilah dalam urutan abjad, termasuk singkatan yang dipakai dalam penelitian. Definisi diringkas dari pembahasan Bab II, rancangan Bab IV, dan implementasi Bab V.
- Definisi metrik membedakan kecukupan konteks, dukungan klaim, dan kesesuaian dengan jawaban rujukan. Passage Recall mengikuti definisi khusus penelitian ini, bukan menggantinya dengan ukuran hit-at-k.
- `Project/a9-daftarsimbol.tex` memuat 18 notasi yang telah dipakai pada rumus RRF, Passage Recall, serta rentang karakter potongan. Notasi, parameter, dan hasil penelitian tidak diubah.
- Daftar lampiran dihasilkan melalui berkas bantu `.loa`; entri Lampiran A mencantumkan judul dan halaman A-1 yang mengikuti hasil kompilasi.
- Daftar istilah dan daftar simbol tidak diberi caption tabel sehingga tidak menambah entri pada daftar tabel.

## Verifikasi

- `build.json` menyimpan status kompilasi; `validasi.json` menyimpan urutan halaman PDF, pemeriksaan sampul tunggal, perataan pengesahan, dan jumlah entri.
- Koordinat baris pengesahan diperiksa terhadap pusat area teks. Sampul dan semua halaman daftar dirender serta diperiksa secara visual.
- `pratinjau.png` menampilkan sampul dan pengesahan; `urutan-halaman.png` menampilkan susunan halaman awal.
- Pustaka tetap memuat 36 entri yang disitasi dan halaman lampiran tetap A-1 sampai A-13. Isi bab dipertahankan.
- Dua peringatan kotak terlalu lebar di Bab III serta peringatan paket bawaan telah ada sebelum pekerjaan ini.
