# Bukti Penulisan Bab V, Subbab 5.1–5.8

Tanggal verifikasi: 29 November 2026. Kode sumber yang digunakan: `C:\Users\kusum\Downloads\ZED\ThesisProject\Passistant_EXP110126`. Penulisan mengikuti cakupan percakapan teks dan pengelolaan dokumen publik setelah fitur lampiran percakapan serta rekam sintetis dihapus.

## Pelaksanaan Pengujian

Interpreter yang digunakan adalah `.venv\Scripts\python.exe` milik repositori PASsistant. Rangkaian dijalankan dari akar repositori tersebut dengan argumen berikut:

```text
-m pytest tests/unit tests/api --ignore=tests/unit/eval -q -p no:cacheprovider --junitxml=C:\Users\kusum\.oleafly\projects\tidy-azure-heron\research\testing\bab5-unit-api.xml
```

Keluaran konsol disimpan pada `bab5-unit-api.log`. Hasilnya adalah 282 lulus: 200 unit dan 82 API, tersebar pada 35 berkas unit dan 12 berkas API. Tidak ada kasus gagal, kesalahan pengujian, atau kasus dilewati. Log mencatat durasi 35,58 detik, tiga peringatan terkait inisialisasi klien Qdrant, dan kode keluar nol.

Laporan ini tidak mencakup `tests/unit/eval`, integrasi infrastruktur, smoke, system, regression, ataupun evaluasi RAGAS dengan model nyata. Durasi pytest tidak digunakan sebagai tolok waktu respons aplikasi.

## Berkas Bukti

| Berkas | Asal dan kegunaan |
| --- | --- |
| `bab5-unit-api.xml` | Keluaran JUnit asli dari pytest; identitas dan keputusan 282 pelaksanaan kasus. |
| `bab5-unit-api.log` | Keluaran konsol asli, termasuk durasi dan peringatan. |
| `bab5-environment.json` | Python, versi paket terpasang, perangkat verifikasi, nilai bawaan sumber, dan hash pohon `src` serta `tests`. Nilai konfigurasi aktif dari berkas rahasia tidak disalin. |
| `bab5-test-summary.json` | Ringkasan kelompok dan per berkas yang diturunkan dari XML. |
| `bab5-test-cases.csv` | Identitas modul, kasus berparameter, dan status yang diturunkan dari XML. |

Hash sumber dan pengujian diperiksa kembali setelah penulisan dan tetap cocok dengan catatan lingkungan. Kode aplikasi tidak diubah pada tugas penulisan ini.

## Pemetaan ke Naskah

- `Project/b5-bab5.tex` memuat tepat delapan subbab utama, lingkungan terverifikasi, uraian implementasi, tiga petikan kode, serta ringkasan hasil pengujian.
- `Project/a8-lampiran.tex` memuat Lampiran A: prosedur, cakupan kebutuhan fungsional/nonfungsional, hasil per berkas, dan batas pelaksanaan. Materi contoh template yang tidak berkaitan dengan PASsistant digantikan oleh rincian pengujian.
- `Project/tables/bab5-hasil-uji-modul.tex` memuat rekap 47 berkas yang diturunkan dari XML; jumlahnya diperiksa kembali terhadap 282 kasus.
- Judul Bab V dan sistematika pada Bab I diselaraskan menjadi “Implementasi dan Pengujian”. Penulisan berhenti pada Subbab 5.8 sesuai permintaan.

## Batas yang Ditemukan pada Implementasi

Pemeriksaan kode memperlihatkan perbedaan konvensi halaman: `src/services/indexing.py` menyimpan nomor berbasis satu, sedangkan `CitationBuilder._display_page` pada `src/services/response_generation.py` menambahkan satu lagi. Kedua pengujian komponen memakai konvensi berbeda. Temuan dicatat pada Subbab 5.8 dan Lampiran A; kelulusan unit tidak diklaim membuktikan kebenaran halaman pada jalur gabungan.

Uraian sesi membedakan pengeluaran objek agen dari registri dan penyimpanan checkpoint graf bersama. Uraian sitasi juga membedakan petikan lama untuk konsistensi dan petikan yang dipasang kembali sebagai bukti pertanyaan lanjutan. Tidak ada klaim keberhasilan evaluasi kualitas jawaban atau layanan nyata yang ditambahkan.

## Pemeriksaan Dokumen

Kompilasi `oleafly build -o Project/laporan.pdf --json` berhasil dengan `errors: []`. Teks Bab V pada halaman PDF 69–82 dan Lampiran A pada halaman PDF 90–95 diperiksa; tidak ditemukan penanda rujukan `??`. Seluruh rentang dirender dan ditinjau melalui lembar kontak, dengan pemeriksaan ukuran penuh pada halaman judul, kode, ringkasan pengujian, prosedur Lampiran, dan tabel hasil. Dua peringatan overfull pada Bab III sudah ada sebelum perubahan dan tidak termasuk penulisan ini.
