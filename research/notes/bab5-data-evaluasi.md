# Data pelengkap Subbab 5.9 dan 5.10

Tanggal penyusunan: 29 November 2026.

Keputusan pengguna: seluruh hasil RAG menggunakan placeholder terlebih dahulu. Laporan eksperimen historis yang ditemukan di repositori aplikasi tidak dimasukkan sebagai hasil pada naskah. Tidak ada evaluasi model, pemanggilan penyedia, atau pengujian ulang aplikasi yang dijalankan pada pekerjaan penulisan ini.

## Letak draf

- Project/b5-evaluasi.tex: Subbab 5.9 beserta enam subbab turunannya.
- Project/b5-pembahasan.tex: Subbab 5.10 beserta lima subbab turunannya.
- Project/b5-bab5.tex: memuat kedua berkas tersebut setelah Subbab 5.8.

Penanda **[ISI]** dalam tabel dan **[ISI: ...]** dalam narasi merupakan data yang belum diisi. Angka nol tidak dipakai sebagai pengganti nilai yang belum tersedia. Kalimat metode merupakan acuan pelaporan yang harus dicocokkan dengan pelaksanaan sebenarnya.

## Data yang diperlukan

| Bagian | Data yang perlu dilengkapi |
| --- | --- |
| 5.9.1 Korpus dan data | Inventaris dokumen publik, edisi, halaman, hash, koleksi dan jumlah potongan, status verifikasi OCR; versi serta jumlah data pengembangan dan evaluasi akhir; kategori pertanyaan; jawaban rujukan dan rentang sumber yang terverifikasi. |
| 5.9.2 Pelaksanaan | ID dan waktu pelaksanaan, revisi kode, model/penyedia, parameter pemotongan dan pencarian, instruksi, graf dan editor opsional, cache, RAGAS dan model penilai, kondisi perangkat, sesi, beban, pengulangan, aturan agregasi per pertanyaan, serta rekaman per pertanyaan dan percobaan. |
| 5.9.3 Pencarian | Skor Passage Recall pada k aktif, cakupan konteks akhir dan Context Recall; sebaran; jumlah pertanyaan layak, berhasil dinilai, gagal dinilai, serta tidak memenuhi syarat beserta alasannya; contoh bukti yang ditemukan dan terlewat. |
| 5.9.4 Jawaban | Faithfulness dan Factual Correctness beserta mode aktif, sebaran, hasil per pertanyaan, jumlah kasus yang dapat dinilai, kegagalan penilai, serta contoh yang diperiksa terhadap sumber asli. |
| 5.9.5 Sitasi | Aturan pemisahan klaim, jumlah klaim yang memerlukan bukti, pasangan klaim-sitasi, kecocokan metadata dan halaman, keputusan dukungan, penilai, serta alasan unit yang tidak dapat diperiksa. |
| 5.9.6 Skenario khusus | Percakapan dan urutan giliran, bukti kosong/parsial, ambiguitas, kehilangan riwayat, pergantian topik; jumlah lulus/diperiksa, gangguan layanan, dan contoh respons aktual. |
| 5.10.1–5.10.3 Pembahasan | Ketercapaian sasaran berdasarkan hasil yang telah diisi; konfigurasi acuan dan pembanding pada pertanyaan berpasangan; perubahan konteks; analisis kesalahan dengan ID kasus dan bukti; status koreksi N-01b serta pengujian ulang. |
| 5.10.4 Waktu respons | Catatan total dan keluaran teks pertama per kanal, titik ukur internal atau perangkat pengguna, satuan waktu, kondisi cache/beban, jumlah pengamatan dan pengulangan; status berhasil, gagal, dan dibatalkan; median dan persentil jika layak. |
| 5.10.5 Generalisasi | Korpus, kelompok pertanyaan, konfigurasi, serta kondisi layanan yang benar-benar telah memperoleh bukti; batas penggunaan data pengembangan kembali pada evaluasi. |

## Dasar yang sudah tersedia

- research/testing/bab5-unit-api.xml dan bab5-test-summary.json: 282 kasus lulus, terdiri atas 200 unit dan 82 API. Ini bukan jumlah pertanyaan atau skor RAG.
- research/testing/README.md: mencatat cakupan dan durasi rangkaian pytest, termasuk batas penggunaan dependensi pengganti. Durasi 35,58 detik tidak digunakan sebagai waktu respons aplikasi.
- Project/b5-bab5.tex bagian 5.8 dan Project/a8-lampiran.tex: pemetaan pemeriksaan fungsional/nonfungsional, status T/B/P, serta temuan N-01b yang belum terpenuhi.
- Bab I: sasaran dan batas penelitian; Bab II: definisi metrik; Bab IV: aturan penerimaan dan rancangan evaluasi.

Temuan N-01b berasal dari bukti yang telah dicatat dalam naskah. Draf ini tidak menyatakan bahwa kode sudah diperbaiki atau pengujian gabungan telah lulus. Bukti perbaikan dan pelaksanaannya masih harus dilengkapi.

## Pemeriksaan isi

Review independen menemukan kebutuhan untuk memperjelas sebaran skor pencarian, agregasi pengulangan per pertanyaan, serta pemiringan istilah asing di dalam placeholder. Ketiganya sudah diterapkan. Seluruh nilai empiris RAG, hasil skenario khusus, perbandingan konfigurasi, dan profil waktu layanan tetap belum diisi.

Kompilasi akhir berhasil dengan ok: true dan errors: []. Tidak terdapat overfull box pada diagnostik kompilasi. PDF berjumlah 103 halaman; Subbab 5.9–5.10 berada pada halaman PDF 81–90, dengan penomoran cetak 5-13 sampai 5-22. Seluruh rentang tersebut dirender dan diperiksa, termasuk pemeriksaan lebih besar pada halaman konfigurasi, hasil retrieval, serta profil waktu respons. Tidak ditemukan penanda rujukan ?? pada teks PDF. Identitas keluaran: pdf-sha256:8218393:94a5e38620b9de6dfc256533c46f1622fe000c62b84bf529ca0fa840c43af153.
