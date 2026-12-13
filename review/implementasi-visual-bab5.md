# Implementasi visual Bab V

Tanggal: 29 November 2026. Enam visual ditambahkan pada `Project/b5-bab5.tex` berdasarkan review `review/rekomendasi-visual-bab5.md`.

## Gambar dan sumbernya

| Nomor | Visual | Sumber TikZ | Dasar isi |
| --- | --- | --- | --- |
| 5.1 | Chunk dan halaman sumber | `Project/figures/chunk-halaman-bab5.tex` | Rentang karakter dan pemetaan halaman pada pengindeksan; ilustrasi skematis, tanpa data OCR baru. |
| 5.2 | Graf percakapan | `Project/figures/graf-percakapan-bab5.tex` | Simpul, kondisi, dan edge pada `src/graphs/workflow.py`, termasuk fallback ke pembentukan respons dan penanganan kesalahan ke END. |
| 5.3 | Strategi retrieval | `Project/figures/strategi-retrieval-bab5.tex` | Tiga alternatif strategi pada implementasi, pemilihan potongan utama, serta tetangga pada jalur reranker. |
| 5.4 | Jawaban dan sitasi | `Project/figures/sitasi-bab5.tex` | `test_unit_response_generation_with_llm_returns_numeric_citations` pada `tests/unit/services/test_citations.py`. Angka 148 SKS, petikan, dan jawaban merupakan fixture LLM pengganti. Halaman serta identitas chunk tidak diisi pada fixture ini. |
| 5.5 | Streaming dan titik waktu | `Project/figures/streaming-bab5.tex` | Satu status akhir proses dan definisi titik ukur internal pada uraian implementasi. Posisi waktu bersifat skematis, tanpa hasil pengukuran baru. |
| 5.6 | Batas pengujian API | `Project/figures/batas-uji-bab5.tex` | `test_api_01_chat_returns_structured_response`, fixture `chat_backend` pada `tests/conftest.py`, dan `ChatBackend`/`RecordingChatAgent` pada `tests/doubles.py`. Pengelola sesi menggunakan kelas aplikasi dengan factory agen pengganti. |

Kode aplikasi acuan berada di repositori lokal `C:\Users\kusum\Downloads\ZED\ThesisProject\Passistant_EXP110126`. Kode aplikasi dan rekaman pengujiannya tidak diubah.

## Penyajian dan narasi

- Gaya diagram dipusatkan di `Project/figures/bab5-styles.tex`, dengan teks 9–10 pt, isi kotak netral, serta label/arsiran/garis putus untuk perbedaan yang tetap terbaca tanpa warna.
- Seluruh gambar menggunakan sumber TikZ yang dapat diedit dan dirender sebagai elemen vektor pada PDF naskah.
- Setiap gambar mempunyai caption, label unik, dan rujukan dalam paragraf yang membahasnya.
- Dua petikan kode mengenai payload dan routing digantikan oleh visual beserta penjelasan yang diselaraskan. Petikan kontrak masukan percakapan dipertahankan.
- Uraian strategi pencarian, sitasi, dan streaming dipadatkan serta dihubungkan ke gambar. Batas cache, penyimpanan sesi, editor opsional, pembatalan kooperatif, dan pengukuran klien tetap dijelaskan.
- Temuan ketidaksesuaian halaman pada N-01b tetap terbuka. Gambar pemetaan halaman hanya menggambarkan jalur pengindeksan.
- Lampiran A, rekap 282 kasus, serta kerangka Subbab 5.9 dan 5.10 yang sudah ada dipertahankan. Tidak ada hasil evaluasi RAG baru yang ditambahkan.

## Verifikasi

Kompilasi dilakukan dengan `oleafly-cli.exe build -o Project/laporan.pdf --json`. Build berhasil dengan `ok: true` dan `errors: []`. Enam gambar tampil sebagai Gambar 5.1–5.6 pada halaman PDF 73, 75, 77, 79, 81, dan 83, bernomor cetak 60, 62, 64, 66, 68, dan 70. PDF berjumlah 102 halaman.

Seluruh halaman gambar dirender dan diperiksa. Label yang semula rapat pada graf dan garis waktu telah dirapikan. Tidak ada overfull box baru pada Bab V atau sumber gambar; dua overfull box yang tersisa berasal dari Bab III sebagaimana sebelum pekerjaan ini. Tidak ditemukan penanda rujukan `??` pada teks PDF yang diperiksa.

Review independen atas sumber enam visual, gaya, dan integrasinya tidak menemukan masalah isi yang berarti. Pemeriksaan juga membandingkan graf, contoh sitasi, dan batas pengujian dengan kode serta fixture acuan. Perbaikan sesudah review tersebut terbatas pada tata letak dan tipografi diagram.

`review/pratinjau-visual-bab5.png` menyajikan ringkasan enam gambar yang dirender dari PDF. Pratinjau raster ini tidak dipakai sebagai sumber gambar pada naskah.
