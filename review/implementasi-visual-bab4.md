# Implementasi visualisasi Bab IV

Tanggal: 29 November 2026. Perubahan menerapkan rekomendasi pada `review/rekomendasi-visual-bab4.md` ke naskah Bab IV.

## Gambar yang ditambahkan dan diperbarui

| Gambar | Isi | Sumber TikZ | Halaman PDF / cetak |
| --- | --- | --- | --- |
| 4.2 | Interaksi pertanyaan akademik dan pertanyaan lanjutan; menggantikan PNG lama | `Project/figures/sequence-percakapan-bab4.tex` | 56 / 42 |
| 4.3 | Interaksi pengindeksan berkas valid, termasuk perulangan per berkas; menggantikan PNG lama | `Project/figures/sequence-pengindeksan-bab4.tex` | 57 / 43 |
| 4.5 | Hubungan dokumen, OCR, chunk, konteks, jawaban, dan sitasi | `Project/figures/data-sumber-bab4.tex` | 60 / 46 |
| 4.6 | Pengindeksan awal dan kegagalan per berkas; pengindeksan ulang serta penghapusan | `Project/figures/pengolahan-dokumen-bab4.tex` | 62 / 48 |
| 4.7 | Rancangan alur tanya jawab dan aturan keluaran menurut ketersediaan bukti | `Project/figures/alur-tanya-jawab-bab4.tex` | 64 / 50 |
| 4.8 | Pasangan objek untuk metrik konteks, jawaban, dan pemeriksaan sitasi | `Project/figures/peta-evaluasi-bab4.tex` | 70 / 56 |

Gaya bersama berada pada `Project/figures/bab4-styles.tex`. Huruf kotak berukuran 10 pt dan label 9 pt, dengan garis serta label yang tetap dapat dibedakan tanpa warna. Diagram berada dalam PDF sebagai elemen vektor; PNG lama tidak lagi dipakai oleh dua sequence diagram. Gambar use case dan arsitektur yang sudah ada dipertahankan.

## Matriks dan penyelarasan narasi

- Tabel 4.9 diubah menjadi matriks kemampuan kanal teks, keluaran bertahap, dan pembatalan. Pembatalan HTTP terpisah serta batas kemampuan Telegram tetap dijelaskan.
- Batas karakter, ukuran berkas, dan pembatasan permintaan dipisahkan ke Tabel 4.10 agar cakupan setiap batas dapat dibandingkan.
- Tabel 4.12 memperlihatkan bukti lengkap, dua kemungkinan bukti parsial, dan bukti kosong untuk pertanyaan durasi serta biaya cuti. Isinya menyatakan perilaku yang diharapkan dan tidak menambahkan ketentuan akademik atau hasil uji baru.
- Uraian pengolahan dokumen, penggunaan konteks, hubungan data, dan pasangan objek evaluasi dipadatkan serta dihubungkan dengan gambar. Aturan rentang sumber, parameter chunking, makna k, graf opsional, kegagalan sinkronisasi, pemeriksaan klaim, dan batas penafsiran hasil tetap dijelaskan.
- Diagram tanya jawab menjelaskan rancangan perilaku layanan. Kecukupan bukti per aspek tetap diperiksa melalui pengujian; diagram tidak menyatakan adanya jaminan pemeriksa semantik otomatis.
- Label dan rujukan gambar lama dipertahankan. Gambar baru mempunyai label unik dan rujukan dari paragraf pembahasannya. Penempatan gambar diperiksa dan diperbaiki agar tidak melintasi pembahasan yang berbeda atau menyela paragraf pendamping.

## Pemeriksaan

Kompilasi terakhir dengan Oleafly CLI berhasil: `ok: true`, `errors: []`. Identitas keluaran: `pdf-sha256:440228:889f3bebb9a0847f6ca436c16761e4e624ae61d142fd2d6339e726572cf20031`.

PDF akhir berjumlah 106 halaman. Bab IV menempati halaman PDF 48–72 dengan nomor cetak 34–58. Seluruh gambar baru dan gambar interaksi diperiksa melalui render halaman, diikuti pemeriksaan gambar pada ukuran lebih besar. Peta evaluasi dirender kembali setelah jarak antarbaris dipadatkan. Tidak ditemukan penanda rujukan `??` pada teks PDF. Tidak terdapat overfull box baru pada Bab IV; dua overfull box dari Bab III pada baris 168 dan 270 tetap merupakan kondisi sebelum perubahan.

Review independen baca-saja atas sumber diagram dan integrasinya tidak menemukan temuan isi yang memerlukan perbaikan. Penyesuaian setelah review berfokus pada penempatan, label unggah, pemisahan jalur panah, dan jarak baris pada peta evaluasi. Tidak ada perubahan pada kode aplikasi, hasil pengujian, Bab V, atau Lampiran A.

Pratinjau empat diagram utama berada pada `review/pratinjau-visual-bab4.png`. Gambar ini dibuat dari render PDF untuk membantu peninjauan; sumber naskah tetap menggunakan TikZ.
