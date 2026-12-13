# Review peluang visualisasi Bab II

> **Penerapan 29 November 2026:** paket awal V1, V2, V3, dan V6 telah diterapkan. Tiga diagram baru menjelaskan *chunking* lintas halaman, pencarian hibrida dengan *reranking* opsional, serta pasangan objek penilaian metrik. Tabel teknologi pendukung ditambahkan dan delapan subbagian teknologi dipadatkan menjadi satu subbagian berdasarkan fungsi. Uraian yang mengulang isi visual diringkas; pembahasan keterbatasan metrik dan pemeriksaan sumber asli dipertahankan. Rekomendasi lain di bawah tetap menjadi pilihan pengembangan berikutnya.

| Penerapan | Sumber yang dapat disunting |
| --- | --- |
| V1 - Gambar 2.2, *chunking* dan *overlap* | `Project/figures/chunking-bab2.tex` |
| V2 - Gambar 2.3, pencarian hibrida | `Project/figures/retrieval-bab2.tex` |
| V3 - Gambar 2.4, peta metrik | `Project/figures/metrik-bab2.tex` |
| V6 - Tabel 2.1, fungsi teknologi | `Project/tables/teknologi-bab2.tex` |

Hasil akhir Bab II berjumlah 17 halaman, dari sebelumnya 19 halaman, dengan empat gambar dan tiga tabel. Halaman PDF 22-38 bernomor cetak 8-24. Kompilasi berhasil dengan `ok: true` dan `errors: []`; tidak terdapat diagnostik peringatan atau luapan pada Bab II maupun berkas visual baru. Seluruh halaman Bab II diperiksa pada hasil render, dan 36 kunci sitasi Bab II beserta rujukan berbasis label tidak memiliki target yang hilang. Tabel TypeSafe dijaga tetap utuh pada satu halaman. PDF utama `Project/laporan.pdf` telah diperbarui. Pemeriksaan independen terhadap sumber diagram tidak menemukan masalah substantif pada arah metrik, metadata halaman, atau sifat opsional *reranking*.

Uraian review berikut merekam kondisi sebelum penerapan; nomor baris dan jumlah halamannya bersifat historis.

Tanggal: 29 November 2026. Objek: seluruh `Project/b2-bab2.tex` (223 baris), gambar RAG yang sudah disisipkan, dan hasil kompilasi terbaru. Bab II menempati halaman PDF 22-40, bernomor cetak 8-26: 19 halaman dengan satu diagram dan dua tabel. Kompilasi berhasil; tidak ditemukan diagnostik masalah tata letak pada Bab II. Tata letak diperiksa melalui delapan halaman perwakilan yang memuat pembahasan inti, teknologi, dan penelitian terdahulu. Review ini berfokus pada kesempatan memperjelas konsep serta memadatkan teks.

## Temuan utama

Diagram RAG yang ada sudah memberi gambaran umum proses, tetapi mekanisme di dalam tahap pengolahan, pencarian, dan penilaian masih dijelaskan melalui paragraf. Tiga kesempatan terkuat adalah ilustrasi *chunking*, diagram pencarian hibrida, dan peta perbandingan metrik. Bagian teknologi pendukung juga dapat dipadatkan melalui tabel yang mengelompokkan fungsi setiap alat. Tabel penelitian terdahulu sudah membantu pembandingan, tetapi selnya masih berupa paragraf panjang sehingga tetap menuntut pembacaan secara berurutan.

Visual yang ditambahkan perlu mengambil alih fungsi sebagian uraian. Setelah visual dibuat, pertahankan definisi, alasan, batas penggunaan, dan sitasi dalam teks; padatkan kalimat yang hanya mengulang langkah atau isi gambar. Saran ukuran dan jumlah visual di bawah merupakan usulan editorial yang masih perlu diperiksa pada hasil render.

## Paket awal yang paling disarankan

1. Diagram *chunking* dan *overlap* pada Subbab 2.1.4.
2. Diagram pencarian hibrida dan *reranking* pada Subbab 2.1.5.
3. Peta masukan yang dibandingkan oleh metrik pada Subbab 2.1.8.
4. Tabel ringkas teknologi pendukung untuk Subbab 2.1.10-2.1.17.

Paket ini menyebarkan bantuan visual pada pengolahan dokumen, pencarian, evaluasi, dan teknologi pendukung. Diagram RAG yang ada tetap berfungsi sebagai gambaran umum. Penambahan lain dapat dipilih setelah dampak paket awal terhadap panjang bab terlihat.

## Rekomendasi berdasarkan lokasi

### V1. Ilustrasi *chunking*, *overlap*, dan batas halaman - prioritas tinggi

- **Lokasi:** `Project/b2-bab2.tex:43`, `:45`, dan `:47`; Subbab 2.1.4, terutama halaman cetak 11-12.
- **Dasar:** teks menjelaskan perubahan dokumen menjadi potongan, pengulangan teks pada potongan berdekatan, serta risiko terpisahnya ketentuan dan pengecualian. Hubungan spasial tersebut dapat diperlihatkan langsung.
- **Bentuk:** diagram dua panel. Panel pertama memperlihatkan urutan teks dari dua halaman, dengan penanda persyaratan dan pengecualian. Panel kedua memperlihatkan batas *chunk*, bagian *overlap*, dan metadata halaman pada setiap potongan. Bila ruang terbatas, gunakan satu diagram bertingkat yang menunjukkan sumber di atas dan potongan di bawah.
- **Isi penting:** perbedaan batas halaman dan batas *chunk*; teks yang sama pada dua potongan; hubungan potongan dengan dokumen asal. Gunakan label A, B, dan C atau teks contoh yang dinyatakan sebagai ilustrasi.
- **Teks yang dapat dipadatkan:** uraian mekanisme pembagian dan *overlap* pada baris 45. Pertahankan penjelasan konsekuensi serta batas temuan studi pada baris 47.
- **Perkiraan ruang:** sekitar sepertiga sampai setengah halaman. Ukuran potongan dalam gambar bersifat skematis; angka parameter aktual tetap dijelaskan pada bab rancangan.

### V2. Diagram pencarian hibrida dan *reranking* - prioritas tinggi

- **Lokasi:** `Project/b2-bab2.tex:52`, `:54`, dan `:56`; Subbab 2.1.5, halaman cetak 12-13.
- **Dasar:** empat konsep berdekatan dijelaskan dalam teks: pencocokan istilah, kemiripan semantik, penggabungan peringkat, dan penilaian ulang kandidat. Diagram dapat memperjelas perbedaan fungsi dan urutannya.
- **Bentuk:** pertanyaan bercabang ke pencarian leksikal/BM25 dan pencarian semantik, masing-masing menghasilkan daftar potongan; kedua daftar masuk ke RRF, lalu ke *reranker* dan pemilihan konteks. Letakkan *reranker* sebagai tahap pilihan pada ilustrasi umum.
- **Isi penting:** RRF menggabungkan peringkat, sedangkan *reranker* mengurutkan kembali kandidat yang tersedia. Daftar ilustratif dapat memakai identitas D1-D4 agar perubahan urutan terlihat. Tampilkan label tahap dan panah selain warna.
- **Teks yang dapat dipadatkan:** kalimat urutan proses dan hubungan antarpencari pada baris 56. Pertahankan definisi, alasan pemakaian, rumus RRF, dan penjelasan keterbatasan kandidat.
- **Perkiraan ruang:** setengah halaman. Diagram ini menjelaskan mekanisme umum; pilihan strategi aktif dan komponen khusus PASsistant tetap berada pada Bab IV.

### V3. Peta perbandingan metrik evaluasi - prioritas tinggi

- **Lokasi:** `Project/b2-bab2.tex:75`, `:77`, `:79`, `:81`, dan `:83`; Subbab 2.1.8, halaman cetak 15-17.
- **Dasar:** pembaca harus membandingkan beberapa paragraf untuk mengingat jawaban mana yang menjadi rujukan dan sumber dukungan pada setiap metrik. Ini merupakan hubungan yang cocok ditampilkan melalui diagram.
- **Bentuk:** tiga kotak utama: jawaban rujukan, konteks hasil pencarian, dan jawaban sistem. Hubungkan pasangan yang dibandingkan dengan label *Context Recall*, *Faithfulness*, serta *Factual Correctness*. Pada setiap hubungan, beri keterangan pendek mengenai asal klaim yang dinilai. Tambahkan kotak terpisah untuk *Passage Recall*@$k$ yang membandingkan rentang bukti rujukan dengan potongan hasil pencarian.
- **Isi penting:** *Context Recall* berangkat dari klaim jawaban rujukan; *Faithfulness* berangkat dari klaim jawaban sistem; *Factual Correctness* membandingkan dua jawaban. *Passage Recall*@$k$ memakai rentang bukti, sehingga unitnya perlu dibedakan secara visual dari klaim.
- **Teks yang dapat dipadatkan:** pengulangan tentang pasangan masukan dan perbedaan sumber klaim pada baris 77-81. Pertahankan cara penilaian oleh model, rumus, ketergantungan pada rujukan, dan contoh risiko OCR pada baris 90-92.
- **Perkiraan ruang:** setengah halaman. Tabel empat baris dengan kolom metrik, masukan, dan pertanyaan penilaian dapat digunakan sebagai pilihan yang lebih hemat ruang. Pilih satu bentuk utama.
- **Ketepatan visual:** dukungan klaim dinilai secara semantik; diagram himpunan yang menggambarkannya sebagai kecocokan kata dapat menyesatkan.

### V4. Tabel hubungan klaim dan bukti sitasi - prioritas menengah

- **Lokasi:** `Project/b2-bab2.tex:68`, `:70`, dan `:72`; Subbab 2.1.7, halaman cetak 14-15.
- **Dasar:** uraian sudah membedakan ketepatan nama sumber dari dukungan terhadap setiap klaim. Contoh visual dapat membuat perbedaan tersebut langsung terbaca.
- **Bentuk:** tabel atau dua panel anotasi yang berisi klaim jawaban, petikan pendukung, halaman sumber, dan status dukungan. Tampilkan contoh klaim yang didukung, klaim dengan sitasi yang tidak mendukung, serta informasi yang belum tersedia.
- **Isi penting:** penanda sitasi yang valid tidak otomatis membuktikan isi klaim; dukungan parsial perlu diperlihatkan. Gunakan contoh hipotetis berlabel jelas sehingga tidak dianggap sebagai ketentuan akademik yang sebenarnya.
- **Teks yang dapat dipadatkan:** contoh persyaratan dan jadwal pada baris 70. Pertahankan definisi *citation recall*, *citation precision*, serta alasan pemberian jawaban parsial.
- **Perkiraan ruang:** sepertiga halaman. Visual ini dapat memakai klaim contoh yang sama dengan V3 agar pembaca mengikuti satu contoh secara konsisten.

### V5. Ilustrasi percakapan dan *query rewriting* - prioritas menengah

- **Lokasi:** `Project/b2-bab2.tex:61`, `:63`, dan `:65`; Subbab 2.1.6, halaman cetak 14.
- **Dasar:** contoh percakapan sudah tersedia dalam naskah, sehingga dapat diubah menjadi visual tanpa menambah teori baru.
- **Bentuk:** gelembung percakapan dua giliran, diikuti pasangan kueri sebelum dan sesudah penulisan ulang. Tandai subjek yang dibawa dari riwayat, misalnya “cuti akademik”.
- **Isi penting:** riwayat membantu menafsirkan rujukan; dokumen menjadi bukti jawaban. Cabang kecil dapat menunjukkan perlunya klarifikasi ketika rujukan ambigu.
- **Teks yang dapat dipadatkan:** tuturan contoh pada baris 61-63. Pertahankan definisi tugas dan penjelasan pergantian topik pada baris 65.
- **Perkiraan ruang:** seperempat sampai sepertiga halaman. Ini kandidat tambahan yang ringkas setelah tiga diagram inti selesai.

### V6. Tabel fungsi teknologi pendukung - prioritas tinggi untuk pemadatan teks

- **Lokasi:** `Project/b2-bab2.tex:101` sampai `:185`; Subbab 2.1.10-2.1.17, halaman cetak 18-24.
- **Dasar:** banyak paragraf menjelaskan definisi alat, peran umum, lalu hubungannya dengan sistem. Tabel memungkinkan peran tersebut dibandingkan tanpa membaca seluruh bagian secara berurutan.
- **Bentuk:** tabel dengan kolom kelompok fungsi, teknologi, peran, dan hubungan dengan konsep penelitian. Kelompok yang relevan meliputi lingkungan pengembangan; layanan dan validasi API; orkestrasi; pencarian dan penyimpanan; layanan model; serta pengujian dan evaluasi.
- **Isi penting:** satu atau dua kalimat per sel dan sitasi pada informasi yang diringkas. Bedakan pemeriksaan struktur respons dari dukungan bukti terhadap isi jawaban. Tandai graf sebagai komponen pendukung opsional sesuai rancangan.
- **Teks yang dapat dipadatkan:** definisi berulang dan contoh peran umum alat. Pertahankan paragraf yang menjelaskan keputusan atau batas yang penting. Prinsip graf, pencarian, dan evaluasi tetap mendapat penjelasan konseptual pada bagian terkait.
- **Perkiraan ruang:** satu tabel ringkas yang dapat berlanjut jika diperlukan. Manfaatnya terhadap panjang bab bergantung pada pemadatan uraian yang digantikannya; menambahkan tabel sambil mempertahankan semua uraian akan memperpanjang bab.
- **Penempatan:** sesuaikan pengelompokan dengan format kampus. Bab IV tetap menjelaskan arsitektur dan alur aktual PASsistant, sedangkan Bab V mencatat versi serta konfigurasi pelaksanaan.

### V7. Perbaikan tabel penelitian terdahulu menjadi matriks perbandingan - prioritas menengah

- **Lokasi:** `Project/b2-bab2.tex:193` sampai `:210`, dengan sintesis pada `:215` sampai `:223`; Subbab 2.2, halaman cetak 24-26.
- **Dasar:** tabel saat ini sebagian besar memindahkan paragraf ke dalam sel. Perbedaan antarpenelitian masih harus disimpulkan pembaca dari uraian panjang.
- **Bentuk:** ubah tabel yang ada agar mempunyai dimensi pembanding yang tetap, misalnya konteks layanan, bentuk sumber, pencarian, keterlacakan sitasi, penanganan bukti tidak memadai, dan fokus evaluasi. Pilih beberapa dimensi paling penting agar tabel tetap terbaca. Gunakan frasa pendek pada sel; pindahkan penjelasan hubungan dengan PASsistant ke paragraf sintesis.
- **Isi penting:** setiap keterangan fitur harus dapat dilacak ke sumber. Gunakan keterangan “belum terverifikasi” apabila pemeriksaan sumber belum cukup. Ketidaktersediaan informasi tidak boleh diubah menjadi tanda bahwa fitur tidak ada.
- **Teks yang dapat dipadatkan:** uraian relevansi yang berulang pada baris tabel. Pertahankan sintesis kontribusi dan batas perbandingan hasil pada paragraf sesudahnya.
- **Ketepatan visual:** grafik batang yang membandingkan MRR Marcel, akurasi Yafie, dan keberhasilan penolakan Budiasto tidak sesuai karena metrik dan data ujinya berbeda.

### V8. Contoh graf entitas yang terhubung ke petikan - tambahan opsional

- **Lokasi:** `Project/b2-bab2.tex:58`, `:170`, `:172`, dan `:174`; pembahasan pencarian dengan graf dan Neo4j.
- **Bentuk:** graf kecil berisi layanan akademik, persyaratan, dokumen, dan petikan, dengan label relasi serta penunjuk halaman. Beri contoh atribut pada satu simpul dan satu relasi untuk menjelaskan *property graph*.
- **Manfaat:** memperjelas perbedaan relasi antarkonsep dengan teks yang menjadi bukti. Satu contoh yang dirujuk silang dapat melayani pembahasan pencarian graf dan Neo4j.
- **Batas prioritas:** tambahkan jika perluasan graf menjadi bagian penting pembahasan akhir. Untuk fokus utama pencarian teks, diagram V1-V3 lebih mendesak.

## Bagian yang cukup diringkas atau dipertahankan

- `Project/b2-bab2.tex:14` sampai `:25`: definisi chatbot dan LLM cukup mendapat uraian singkat. Diagram Transformer lengkap akan menuntut penjelasan tambahan yang jauh dari fokus tanya jawab berbasis dokumen.
- `Project/b2-bab2.tex:30` sampai `:35`: diagram RAG yang ada sudah menunjukkan hubungan antartahap. Visual baru sebaiknya menjelaskan mekanisme yang belum terlihat di dalamnya.
- `Project/b2-bab2.tex:95` sampai `:99`: siklus XP merupakan pilihan tambahan berprioritas rendah karena alur pengerjaan pada Bab I sudah memuat aktivitas dan umpan balik pengembangan.
- `Project/b2-bab2.tex:149` sampai `:162`: tabel tipe pertanyaan TypeSafe sudah ringkas dan sesuai untuk perbandingan. Tambahan diagram di bagian ini belum menjadi kebutuhan utama.
- Logo teknologi, tangkapan layar antarmuka pustaka, dan grafik dengan skor ilustratif tidak mengambil alih fungsi penjelasan inti yang diprioritaskan di atas.

## Pedoman saat menerapkan

- Gunakan TikZ untuk diagram alur, skema potongan, dan graf agar teks tetap tajam serta dapat disunting bersama LaTeX.
- Gunakan istilah Indonesia yang wajar dan tulis istilah asing seperti *chunking*, *overlap*, *retrieval*, dan *reranking* dengan huruf miring. Nama produk dan singkatan dipertahankan sesuai penulisannya.
- Caption menyebut konsep yang diperlihatkan, status contoh sebagai ilustrasi bila diperlukan, serta sumber konsep atau atribusi adaptasinya.
- Letakkan visual dekat paragraf yang membahasnya dan gunakan rujukan otomatis. Periksa nomor, ukuran huruf, arah panah, dan pemenggalan halaman setelah kompilasi.
- Pertahankan alasan pemilihan, batas penafsiran, serta sitasi. Target pemadatan dicapai dengan mengurangi pengulangan mekanisme yang sudah terlihat pada visual.

## Batas review

Rekomendasi didasarkan pada sumber Bab II dan tata letak hasil kompilasi terbaru. Perbandingan isi penelitian terdahulu tidak diaudit ulang. Ukuran dan pengurangan teks yang diusulkan belum diukur melalui implementasi. Belum ada visual yang ditambahkan atau naskah yang diubah pada review ini.
