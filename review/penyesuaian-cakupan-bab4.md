# Penyesuaian Cakupan PASsistant

Tanggal: 29 November 2026.

Naskah diselaraskan dengan penghapusan fitur lampiran percakapan dan pemeriksaan rekam mahasiswa sintetis pada kode sumber PASsistant. Percakapan kini menggunakan masukan teks pada seluruh kanal. Unggah dokumen untuk basis pengetahuan tetap menjadi fungsi pengelola melalui layanan terpisah.

## Penyesuaian Naskah

- Lingkup Bab I tidak lagi mencantumkan kedua fitur yang dihapus.
- Bab IV memuat empat *use case*: pertanyaan akademik, pertanyaan lanjutan, unggah dokumen publik, dan pengelolaan sumber.
- Kebutuhan fungsional serta kasus penerimaan disusun ulang menjadi KF-01 sampai KF-06 dan U-01 sampai U-06. KF-04 menangani keterbatasan bukti, KF-05 penyajian kanal/pembatalan, dan KF-06 pengelolaan sumber.
- Diagram *use case*, skenario pengelolaan sumber, model data, dan uraian pemilihan jalur diperbarui. Diagram arsitektur memisahkan pengolahan OCR/pengindeksan dari alur percakapan LangGraph.
- Kontrak HTTP dan Telegram diperbarui menjadi percakapan teks. Batas unduh berkas Telegram serta kasus penerimaan fitur yang telah dihapus dikeluarkan dari naskah.
- Pengujian masukan di luar kontrak tetap mencakup penolakan berkas/kolom tambahan pada percakapan HTTP dan respons keterbatasan untuk permintaan rekam pribadi. Pengujian tersebut memeriksa batas layanan, bukan menyediakan kembali fitur yang dihapus.

Catatan `review/report-bab4.md` dan `review/revisi-bab4.md` merekam keadaan sebelum perubahan cakupan ini. Rekomendasi atau pemetaan lama terkait lampiran percakapan dan rekam sintetis tidak digunakan sebagai kebutuhan aktif.

## Dasar Pemeriksaan

Kode dibaca dari `C:\Users\kusum\Downloads\ZED\ThesisProject\Passistant_EXP110126`, terutama `src/api/models.py`, `src/api/routes/chat.py`, `src/telegram_bot/adapter.py`, `src/graphs/workflow.py`, `docs/api.md`, serta pengujian penolakan berkas pada `tests/api/chat/test_chat_api.py`. Kode aplikasi dan konfigurasi rahasia tidak diubah atau dijalankan.

## Verifikasi

- Kompilasi `oleafly build -o Project/laporan.pdf --json` berhasil dengan `errors: []`; PDF telah diperbarui.
- Pemeriksaan sumber memastikan enam KF, empat *use case*, dan enam kasus penerimaan dengan nomor yang konsisten.
- Teks Bab IV pada halaman PDF 44-65 tidak memuat klaim kedua fitur yang dihapus ataupun penanda rujukan `??`.
- Tampilan diagram, kontrak kanal, dan tabel penerimaan diperiksa dari hasil render PDF.
- Pengujian aplikasi tidak dijalankan; pemeriksaan ini menyelaraskan uraian naskah dengan kode yang tersedia.
