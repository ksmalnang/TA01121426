# Tindak Lanjut Catatan Mayor Bab IV

> Catatan cakupan terbaru: fitur lampiran percakapan dan rekam sintetis telah dihapus. Penyesuaian naskah dan penomoran terbaru dicatat pada [penyesuaian cakupan Bab IV](penyesuaian-cakupan-bab4.md). Uraian di bawah dipertahankan sebagai riwayat revisi sebelumnya.

Revisi ini menindaklanjuti catatan berkeparahan *major* pada `review/report-bab4.md`. Laporan review awal dipertahankan sebagai catatan kondisi naskah sebelum revisi.

## Perubahan

| Catatan | Perbaikan dalam naskah | Lokasi |
| --- | --- | --- |
| M1: rancangan inti dan bagian rujukan belum tersedia | Menambahkan arsitektur, kontrak kanal, model data, pengolahan dokumen, konteks percakapan, pencarian bukti, pembentukan jawaban, dan rancangan evaluasi. Rujukan Bab II/IV dihubungkan dengan label bagian yang tersedia. | `Project/b4-rancangan.tex`; rujukan pada `Project/b2-bab2.tex` dan akhir `Project/b4-bab4.tex`. |
| M2: cakupan kebutuhan belum lengkap | Menambahkan UC-04 untuk lampiran, UC-05 untuk rekam sintetis, dan UC-06 untuk pengelolaan sumber. KF-08 dipindahkan dari pemetaan unggah ke pengelolaan sumber. KF-07 dijelaskan melalui subalur keluaran bertahap dan pembatalan. Diagram *use case* mencakup enam fungsi. | `Project/b4-bab4.tex`; `Project/b4-skenario-tambahan.tex`; `Project/figures/use-case-bab4.tex`. |
| M3: kriteria penerimaan belum operasional | Menambahkan U-01 sampai U-08 dan N-01 sampai N-06, kondisi awal, masukan, serta pemeriksaan untuk keputusan lulus. Batas format, ukuran, pesan, dan kuota dirujukkan ke kode. Pengukuran waktu ditetapkan sebagai profil deskriptif. | Subbab kontrak kanal dan rancangan pengujian pada `Project/b4-rancangan.tex`. |

Catatan baris mayor tentang KF-04, KF-05, KF-07, KF-08, batas masukan, kriteria penerimaan, waktu respons, dan rujukan Subbab 4.8/4.10 telah ditangani melalui perubahan tersebut. Istilah asing dalam tambahan naskah menggunakan `\emph{...}`; nama produk, singkatan, dan pengenal kode tetap mengikuti bentuknya.

## Dasar Pencocokan dengan Implementasi

Kode dibaca dari `C:\Users\kusum\Downloads\ZED\ThesisProject\Passistant_EXP110126`, sesuai lokasi yang diberikan pengguna. Berkas konfigurasi rahasia tidak dibaca dan kode aplikasi tidak diubah.

- `src/config/settings.py` dan `src/utils/tools/ocr.py`: nilai bawaan pemotongan, strategi pencarian, batas berkas, kuota, serta konfigurasi fitur opsional.
- `src/api/routes/`, `src/telegram_bot/`, dan `docs/api.md`: kemampuan kanal, lampiran untuk satu giliran, pembatalan, serta kontrol administrasi yang tersedia.
- `src/services/indexing.py`, `document_processing.py`, `document_deletion.py`, dan `reindex.py`: metadata potongan, status OCR, pengindeksan ulang, penghapusan, serta invalidasi *cache* pencarian.
- `src/graph/expand.py` dan `store.py`: perluasan menggunakan salinan teks di Neo4j; naskah tidak mengklaim pengambilan ulang setiap potongan dari Qdrant.
- `src/services/response_generation.py`: dukungan jawaban parsial merupakan instruksi generator, dengan *grounding editor* opsional; keberhasilannya tetap perlu diuji.
- `src/eval/retrieval_recall.py`: aturan cakupan seluruh rentang bukti, penggabungan potongan, alternatif kemunculan, dan kasus yang tidak dapat dinilai.

Nilai bawaan dibedakan dari konfigurasi aktif suatu eksperimen. Tidak ada hasil, jumlah sampel, atau skor evaluasi yang ditambahkan sebagai hasil pengukuran.

## Verifikasi

- `oleafly build -o Project/laporan.pdf --json`: berhasil, `build.ok: true`, `errors: []`; PDF telah diperbarui.
- Teks Bab IV pada halaman PDF 44-66 telah diperiksa; tidak ditemukan penanda rujukan `??`.
- Tata letak rentang Bab IV diperiksa melalui hasil render. Diagram *use case*, arsitektur, serta tabel penerimaan diperiksa kembali pada ukuran halaman penuh setelah revisi akhir.
- Dua peringatan *overfull hbox* yang sudah ada pada Bab III tidak termasuk perubahan ini. Peringatan paket template juga masih ada; tidak ditemukan kesalahan kompilasi Bab IV.

Pengujian aplikasi dan evaluasi model tidak dijalankan pada tugas penyuntingan ini. Tabel penerimaan merupakan rancangan pelaksanaan, sehingga kasus lulus/gagal dan hasil empiris tetap diisi berdasarkan pengujian yang sebenarnya.
