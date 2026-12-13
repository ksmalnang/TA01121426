# Review Bab II - Landasan Teori

> **Tindak lanjut 29 November 2026:** seluruh catatan per baris berkeparahan *major* telah diperbaiki. Pengantar bab, pengantar Teori yang Digunakan, dan pengantar Penelitian Terdahulu juga telah direvisi dengan bahasa Indonesia serta pemiringan istilah asing. Laporan di bawah merekam keadaan sebelum revisi; nomor baris dan penilaiannya bersifat historis.

| Kelompok catatan | Perbaikan | Lokasi setelah revisi |
| --- | --- | --- |
| M1; baris lama 205 dan 207 | Sintesis pembanding diperjelas, pertanyaan teknis tentang *chunking* dan *retrieval* dirumuskan, serta kontribusi penerapan dihubungkan dengan pemeriksaan bukti dan jawaban | `Project/b2-bab2.tex:217`, `:219`, `:221`, `:223` |
| M2; baris lama 76, 78, dan 80 | Varian metrik berbasis LLM, peran model penilai, rumus *Passage Recall*@$k$, ketergantungan pada rujukan, serta pemeriksaan dokumen asli dijelaskan | `Project/b2-bab2.tex:74` sampai `:92`; ringkasan RAGAS pada `:183` diselaraskan |
| M3; baris lama 30 dan 34 | Diagram dua alur RAG ditambahkan, atribusi dan rujukan gambar diperbarui, serta penempatan gambar diperiksa | `Project/b2-bab2.tex:30` dan `:34`; `Project/figures/rag-bab2.tex` |
| Pengantar; baris lama 8 dan 11 | Kalimat umum diganti dengan penjelasan hubungan konsep, tujuan evaluasi, dan konteks penerapan; pengantar penelitian terdahulu diperjelas | `Project/b2-bab2.tex:8`, `:11`, dan `:188` |

Kompilasi ulang melalui Oleafly berhasil dengan `ok: true` dan `errors: []`. Tidak ada diagnostik peringatan atau luapan teks yang menunjuk Bab II maupun gambar RAG baru. PDF utama `Project/laporan.pdf` telah diperbarui dan identik dengan keluaran build. Pemeriksaan sitasi Bab II tidak menemukan kunci yang hilang. Diagram, rumus, paragraf revisi, dan kedua tabel telah diperiksa pada PDF; istilah asing ditulis miring. Tidak ditambahkan hasil eksperimen atau klaim kebaruan algoritma.

Tanggal: 29 November 2026. Objek utama: seluruh `Project/b2-bab2.tex` (207 baris), bibliografi `Project/a7-pustaka.bib`, dan halaman PDF 20-36 (halaman cetak 8-24). Pemeriksaan silang menggunakan Bab I, struktur Bab III, rancangan dan evaluasi pada `Project/b4-rancangan.tex`, serta keadaan Bab V. Review diasumsikan sebagai umpan balik untuk draf tugas akhir milik pengguna. Nomor baris mengacu pada keadaan sumber saat review; naskah dan bibliografi tidak disunting.

**Status kompilasi dan tampilan:** kompilasi baru melalui compiler desktop berhasil dengan pesan bahwa sumber saat ini berhasil dikompilasi. PDF yang tersedia diperiksa melalui ekstraksi teks seluruh Bab II dan render 17 halamannya. Kedua tabel terbaca dan tidak tampak terpotong. Gambar 2.1 hanya menampilkan keterangan gambar. Pemeriksaan sumber menemukan 36 kunci sitasi berbeda pada Bab II, seluruhnya tersedia di bibliografi; seluruh rujukan berbasis label pada bab ini juga memiliki target. Rujukan bernomor yang ditulis langsung tetap memiliki masalah sebagaimana komentar m1.

## Ringkasan

Bab II memberikan dasar bagi PASsistant melalui konsep chatbot akademik, LLM, RAG, pengolahan dokumen, pencarian, konteks percakapan, sitasi, dan evaluasi. Uraian sudah bergerak melampaui definisi dengan memberikan contoh kegagalan pada syarat, pengecualian, dan bukti lintas halaman. Pemisahan antara konteks, jawaban, dan dukungan sitasi merupakan kekuatan utama. Sintesis penelitian terdahulu sudah membahas perbedaan satuan ukur, tetapi belum cukup memperlihatkan pertanyaan teknis yang masih perlu dijawab oleh penerapan ini dibanding studi terdekat. Prioritas perbaikan adalah memperjelas dasar kontribusi tersebut, melengkapi batas penafsiran metrik otomatis, dan menghadirkan diagram RAG yang dirujuk pembaca.

## Kekuatan

- **Batas layanan sesuai dengan tujuan penelitian.** `Project/b2-bab2.tex:16` membedakan informasi ketentuan umum dari status transaksi mahasiswa. Ini selaras dengan batas produk sebagai sarana informasi pada `Project/b1-bab1.tex:53` dan evaluasi teknis pada `:55`.
- **Contoh menjelaskan sumber kesalahan.** `Project/b2-bab2.tex:39`, `:44`, dan `:46` menghubungkan pemotongan, ekstraksi, dan kelengkapan bukti. Pembaca memperoleh alasan mengapa mutu jawaban tidak hanya bergantung pada LLM.
- **Riwayat percakapan tidak diperlakukan sebagai bukti akademik.** `Project/b2-bab2.tex:62` membedakan penafsiran rujukan pengguna dari pembuktian isi jawaban. Pembedaan ini diteruskan pada rancangan alur di `Project/b4-rancangan.tex:96`.
- **Definisi evaluasi cukup terarah.** `Project/b2-bab2.tex:76` dan `:78` menjelaskan mengapa jawaban parsial dapat tetap faithful. `:80` juga membedakan ukuran cakupan rentang bukti milik penelitian ini dari keberhasilan menemukan setidaknya satu jawaban pada DPR. Definisi pokok tiga metrik Ragas yang diperiksa sesuai dokumentasinya; persoalannya adalah kelengkapan penjelasan penilaian dan keterbatasannya, bukan pertukaran definisi.
- **Perbandingan skor tidak dipaksakan.** `Project/b2-bab2.tex:205` sudah menyatakan bahwa perbedaan metrik dan data uji membatasi perbandingan antarstudi. Ringkasan Budiasto pada `:198` membatasi keberhasilan penolakan pada kasus yang diuji. Sikap ini layak dipertahankan.

## Komentar mayor

### M1. Posisi penerapan sudah disebut, tetapi celah kajian terhadap pembanding terdekat belum cukup diperlihatkan

- **Lokasi:** `Project/b2-bab2.tex:176`, `:197`, `:198`, `:205`, dan `:207` - Penelitian Terdahulu.
- **Pengamatan:** paragraf akhir menyatakan posisi penelitian pada “penerapan RAG di Program Studi Teknik Informatika Universitas Pasundan” dan penelusuran hubungan sumber, bukti, serta klaim. Namun, tabel sendiri sudah menunjukkan bahwa Yafie menggunakan rujukan halaman dan evaluasi pencarian/jawaban, sedangkan Budiasto menguji penolakan ketika bukti tidak cukup. Belum ditunjukkan aspek mana dari hubungan sumber-bukti-klaim yang secara khusus akan diperiksa lebih jauh dalam tugas akhir ini.
- **Mengapa penting:** lokasi penerapan menjelaskan konteks, tetapi belum menjelaskan apa yang dapat dipelajari dari evaluasinya. Pembaca masih harus menyimpulkan sendiri hubungan antara keterbatasan kajian sebelumnya dan pilihan eksperimen pemotongan/pencarian. Ini tidak berarti tugas akhir harus menawarkan algoritma baru; kontribusi penerapan dan evaluasi teknis tetap dapat dipertanggungjawabkan apabila batas pertanyaannya jelas.
- **Tindakan:** perluas sintesis pembanding terdekat dengan dimensi yang relevan, misalnya pelacakan potongan ke halaman hasil OCR, bukti yang tersebar, pertanyaan lanjutan, bukti parsial, dan evaluasi per komponen. Untuk setiap dimensi, nyatakan apa yang benar-benar dilaporkan sumber, keterbatasannya, dan pemeriksaan yang direncanakan pada PASsistant. Gunakan “belum dapat ditentukan dari sumber yang diperiksa” bila informasinya belum ditemukan; jangan mengubah ketidaktersediaan informasi menjadi klaim bahwa penelitian lain tidak melakukannya. Tutup dengan satu pernyataan kontribusi yang terhubung ke sasaran Bab I dan protokol Bab IV. Tidak perlu menambah jumlah referensi semata-mata untuk memperpanjang tabel.
- **Dasar pemeriksaan:** abstrak [Yafie dkk. pada laman penerbit](https://www.jurnal.polgan.ac.id/index.php/sinkron/article/view/16088) memang memuat rujukan halaman dan evaluasi retrieval/generasi; abstrak [Budiasto dkk. pada laman penerbit](https://jurnal.iaii.or.id/index.php/RESTI/article/view/8018) memuat pengujian penolakan pada benchmark terbatas. Keduanya mendukung perlunya menjelaskan perbedaan tujuan pengujian secara lebih spesifik, tetapi tidak cukup untuk menyimpulkan semua fitur yang tidak mereka bahas.

### M2. Landasan evaluasi belum menjelaskan siapa yang menilai klaim dan batas kesimpulan dari skornya

- **Lokasi:** `Project/b2-bab2.tex:76`, `:78`, `:80`, dan `:171` - Evaluasi RAG serta pytest dan RAGAS.
- **Pengamatan:** Context Recall, Faithfulness, dan Factual Correctness dijelaskan sebagai proporsi dukungan atau kesesuaian klaim. Belum dinyatakan bahwa varian yang dimaksud menggunakan model penilai untuk menguraikan klaim dan/atau memutuskan dukungan. Kalimat bahwa penilaian otomatis “dapat dilengkapi” pemeriksaan manual belum menjelaskan batas epistemiknya.
- **Mengapa penting:** skor dukungan merupakan hasil penilaian terhadap konteks atau rujukan yang diberikan. Konteks yang salah akibat OCR dapat tetap mendukung jawaban secara konsisten; rujukan yang keliru atau tidak lengkap juga membatasi makna Factual Correctness. Pembaca perlu memahami mengapa skor otomatis tidak dengan sendirinya memastikan bahwa ketentuan sesuai halaman asli dan edisi yang berlaku. Bab IV sudah mewajibkan pemeriksaan dokumen asal dan pencatatan model penilai pada `Project/b4-rancangan.tex:126` dan `:194`; Bab II perlu memberi alasan konseptual untuk langkah tersebut.
- **Tindakan:** tambahkan satu paragraf yang menyebut varian Context Recall berbasis LLM, fungsi model penilai, ketergantungan pada mutu rujukan, dan perlunya memeriksa kesalahan ekstraksi serta dukungan sitasi terhadap sumber asal. Tabel ringkas berisi metrik, masukan, satuan klaim, dan keterbatasan akan membantu. Rumus sederhana dapat ditambahkan untuk memperjelas pembilang dan penyebut, terutama Passage Recall@k yang didefinisikan untuk penelitian ini; rincian pencocokan rentang tetap berada pada Bab IV. Pertahankan pencatatan versi, model, instruksi, dan mode yang sudah direncanakan, serta catat pengaturan penguraian klaim bila tersedia pada versi yang digunakan.
- **Dasar pemeriksaan:** dokumentasi resmi membedakan [Context Recall berbasis LLM, non-LLM, dan ID](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_recall/). [Faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/) menilai dukungan konteks terhadap klaim respons. [Factual Correctness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/factual_correctness/) menggunakan penguraian klaim dan inferensi bahasa alami, dengan mode serta pengaturan granularitas klaim. Saran tentang konsekuensi kesalahan OCR merupakan penalaran dari definisi metrik tersebut dan alur pengolahan dokumen dalam naskah.

### M3. Diagram inti RAG belum tampil

- **Lokasi:** `Project/b2-bab2.tex:30` dan `:32` sampai `:36` - Retrieval-Augmented Generation; PDF halaman 22, halaman cetak 10.
- **Pengamatan:** teks menyatakan “Gambar 2.1 memperlihatkan hubungan kedua alur tersebut”, tetapi perintah penyisipan gambar pada baris 34 dikomentari. Hasil render hanya memuat caption dan sitasinya.
- **Mengapa penting:** hubungan alur penyiapan dokumen dengan alur pertanyaan merupakan penghubung utama konsep pada bab ini. Pembaca diarahkan ke penjelasan visual yang belum tersedia, walaupun kompilasi berhasil.
- **Tindakan:** isi gambar dengan dua alur: dokumen -> ekstraksi/OCR -> pemotongan dan metadata -> indeks; serta pertanyaan -> pencarian -> konteks -> generasi -> jawaban dan sumber. Bedakan alur konseptual umum dari komponen opsional atau detail implementasi PASsistant. Pastikan atribusi Lewis sesuai bagian yang diadaptasi. Gunakan label dan rujukan otomatis agar nomor tidak ditulis langsung. Jika gambar belum akan digunakan, hapus sementara caption dan kalimat yang menunjuknya.

## Komentar minor

### m1. Dua rujukan subbab belum memiliki tujuan yang sesuai dalam naskah saat ini

- **Lokasi:** `Project/b2-bab2.tex:87` dan `:96`; pemeriksaan silang `Project/b3-bab3.tex:8`, `:94`, dan `Project/b5-bab5.tex:6`.
- **Pengamatan:** penerapan XP dirujuk ke “Subbab 3.1.1”, sedangkan Bab III berisi bagian 3.1 tanpa subbagian 3.1.1, lalu langsung beralih ke 3.2. Penetapan lingkungan dirujuk ke “Subbab 5.1”, sementara Bab V saat ini hanya berisi judul bab. Karena ditulis sebagai teks biasa, kedua masalah ini tidak muncul sebagai unresolved reference saat kompilasi.
- **Tindakan:** arahkan pembaca ke bagian yang benar-benar tersedia. Jika isinya masih akan ditulis, nyatakan sebagai rencana dan hindari nomor yang belum tetap. Setelah bagian tersedia, gunakan label dan `\ref`. Rujukan Bab II ke label rancangan Bab IV telah ditemukan pada `Project/b4-rancangan.tex`; jangan menghapusnya berdasarkan laporan review lama.

### m2. Konsep pemotongan yang digunakan pada rancangan belum dijelaskan cukup spesifik

- **Lokasi:** `Project/b2-bab2.tex:44` dan `:46`; pemeriksaan silang `Project/b4-rancangan.tex:82` dan `:106`.
- **Pengamatan:** Bab II membedakan pemotongan karakter dan token, tetapi Bab IV memilih recursive token chunking serta penambahan potongan tetangga pada strategi reranker. Pembaca belum memperoleh penjelasan ringkas tentang perbedaan batas token, pemisah struktur secara rekursif, overlap, dan perluasan konteks setelah pencarian.
- **Tindakan:** tambahkan penjelasan singkat bahwa batas panjang dan pemilihan pemisah merupakan keputusan yang berbeda. Bedakan teks yang diulang ketika indeks dibentuk dari potongan tetangga yang ditambahkan sesudah pencarian. Hubungkan keduanya dengan risiko kehilangan syarat/pengecualian dan bertambahnya konteks. Angka parameter dan pilihan aktif tetap dijelaskan pada bab rancangan/implementasi. Tidak diperlukan survei panjang semua strategi chunking.

### m3. Nama baseline Marcel perlu dituliskan secara tegas

- **Lokasi:** `Project/b2-bab2.tex:196` - baris Trienes pada Tabel 2.2.
- **Pengamatan:** frasa “0,40 pada baseline BM25 dan dense retrieval” dapat dibaca sebagai dua baseline yang masing-masing memperoleh 0,40. Tabel 2 artikel Marcel melaporkan 0,40 untuk gabungan BM25 + Dense (MARCO), sedangkan BM25 sendiri memperoleh 0,26. Angka 0,70 berada pada konfigurasi dengan tambahan FAQ (MiniLM).
- **Tindakan:** tulis eksplisit “baseline hibrida BM25 + Dense (MARCO)” dan jelaskan konfigurasi FAQ sesuai nama pada tabel sumber. Pertahankan batas bahwa ini merupakan hasil pada data uji penulis, bukan ukuran peningkatan yang otomatis berlaku bagi PASsistant. Rujuk Tabel 2, hlm. 185, pada [artikel Marcel](https://aclanthology.org/2025.emnlp-demos.13/). Isi tabel diperiksa langsung pada salinan PDF lokal `research/sources/ref-3.pdf`.

### m4. Rujukan dokumentasi metrik belum mempunyai penanda versi atau tanggal akses

- **Lokasi:** `Project/a7-pustaka.bib:175`, `:182`, dan `:189`, yang dipakai pada `Project/b2-bab2.tex:76` dan `:78`.
- **Pengamatan:** tiga entri dokumentasi Ragas hanya menyebut judul dan URL kanal `stable`. Tidak ada tanggal akses atau versi. Sebagian besar entri dokumentasi teknologi lain sudah mempunyai tanggal akses.
- **Tindakan:** tambahkan tanggal akses yang sebenarnya dan, bila tersedia, URL dokumentasi versi yang sesuai pelaksanaan. Catat versi pustaka aktual pada laporan pengujian sebagaimana rencana Bab IV. Tanggal akses review ini tidak membuktikan versi yang digunakan pada eksperimen yang belum dilaporkan.

### m5. Pengantar masih umum dan susunan teori-teknologi dapat dibuat lebih mudah dipindai

- **Lokasi:** `Project/b2-bab2.tex:8`, `:11`, `:89`, `:98`, `:107`, `:116`, `:125`, `:128`, `:157`, dan `:166`.
- **Pengamatan:** pembuka menyatakan bahwa bab menjelaskan teori dan konsep, lalu mengulang bahwa subbab berisi teori relevan. Bagian 2.1 selanjutnya menempatkan 17 subbagian pada tingkat yang sama, dari landasan RAG hingga alat pengelolaan paket dan pengujian.
- **Tindakan:** ganti dua kalimat pengantar dengan peta argumen yang menyebut dokumen, pencarian, jawaban, dan evaluasi. Pengelompokan konsep inti dan teknologi pendukung dapat dipertimbangkan bila format kampus mengizinkan. Ini saran keterbacaan; tidak ada dasar dari pemeriksaan ini untuk menyatakan bahwa teknologi pendukung dilarang pada Bab II. Pertahankan uraian alat yang membantu menjelaskan keputusan rancangan dan ringkas definisi yang tidak menambah alasan pemilihannya.

## Catatan per baris

Tabel diurutkan berdasarkan berkas lalu nomor baris. `major` menandai prioritas substansi/paparan inti; `minor` menandai ketepatan atau keterbacaan; `note` menandai pengembangan opsional.

| Berkas | Baris | Petikan | Masalah atau catatan | Saran | Keparahan |
| --- | --- | --- | --- | --- | --- |
| Project/a7-pustaka.bib | 175 | `Context Recall` | Dokumentasi stable tanpa tanggal akses/versi | Tambahkan penanda akses dan selaraskan versi eksperimen | minor |
| Project/a7-pustaka.bib | 182 | `Faithfulness` | Dokumentasi stable tanpa tanggal akses/versi | Lengkapi secara konsisten | minor |
| Project/a7-pustaka.bib | 189 | `Factual Correctness` | Dokumentasi stable tanpa tanggal akses/versi | Lengkapi secara konsisten | minor |
| Project/b2-bab2.tex | 8 | “Bab ini menjelaskan kerangka pikir” | Pengantar masih umum | Tunjukkan hubungan konsep dengan persoalan penelitian | minor |
| Project/b2-bab2.tex | 11 | “Subbab ini berisi sejumlah teori” | Mengulang fungsi judul | Ringkas menjadi pengantar substantif | minor |
| Project/b2-bab2.tex | 30 | “Gambar 2.1 memperlihatkan” | Mengarahkan pembaca ke diagram yang belum tampil | Isi diagram dan gunakan rujukan otomatis | major |
| Project/b2-bab2.tex | 34 | `% \includegraphics` | Satu-satunya isi gambar dikomentari | Sisipkan diagram konseptual yang sesuai | major |
| Project/b2-bab2.tex | 44 | “token-based chunking” | Belum membedakan batas token dari pemilihan pemisah rekursif | Tambahkan penjelasan sesuai strategi rancangan | minor |
| Project/b2-bab2.tex | 46 | “overlap menambah biaya” | Batas konteks studi sudah disebut; hubungan dengan perluasan tetangga belum dijelaskan | Bedakan overlap indeks dari perluasan hasil pencarian | minor |
| Project/b2-bab2.tex | 76 | “Context Recall mengukur proporsi klaim” | Varian berbasis LLM dan model penilai belum dinyatakan | Sebut varian serta masukan dan batasnya | major |
| Project/b2-bab2.tex | 78 | “membandingkan klaim” | Proses penilaian dan ketergantungan pada rujukan belum dijelaskan | Terangkan penguraian klaim, model penilai, dan keterbatasan | major |
| Project/b2-bab2.tex | 80 | “dapat dilengkapi dengan pemeriksaan manual” | Belum memberi alasan mengapa verifikasi sumber asli diperlukan | Hubungkan risiko OCR/rujukan dengan makna skor otomatis | major |
| Project/b2-bab2.tex | 87 | “Subbab 3.1.1” | Bagian yang dituju belum ada | Sesuaikan tujuan dan gunakan label | minor |
| Project/b2-bab2.tex | 89 | “Python dan uv” | Awal deretan teknologi pada tingkat yang sama dengan konsep inti | Pertimbangkan pengelompokan untuk keterbacaan | note |
| Project/b2-bab2.tex | 96 | “Subbab 5.1” | Bab V belum memiliki bagian 5.1 | Nyatakan sebagai rencana atau arahkan setelah isinya tersedia | minor |
| Project/b2-bab2.tex | 149 | “Skor dan informasi penilaian” | Ringkasan keluaran Score lebih umum daripada Choice | Opsional: seragamkan tingkat rincian menurut dokumentasi resmi | note |
| Project/b2-bab2.tex | 176 | “Studi dipilih karena” | Relevansi sudah ada; batas pemilihan belum dirinci | Opsional: nyatakan kajian terarah dan waktu cakupannya | note |
| Project/b2-bab2.tex | 184 | “Penelitian” | Kolom peneliti tidak memuat tahun | Opsional: sertakan tahun agar perkembangan kajian mudah dipindai | note |
| Project/b2-bab2.tex | 196 | “baseline BM25 dan dense retrieval” | Gabungan dan baseline tunggal berpotensi tertukar | Tulis BM25 + Dense (MARCO) secara eksplisit | minor |
| Project/b2-bab2.tex | 205 | “memberi pembanding yang dekat” | Kedekatan dijelaskan tanpa cukup membatasi pertanyaan teknis yang tersisa | Tambahkan sintesis pembanding berdasarkan bukti yang tersedia | major |
| Project/b2-bab2.tex | 207 | “Posisi penelitian ini terletak” | Konteks penerapan lebih tegas daripada celah evaluasi | Nyatakan aspek yang diuji dan alasan pengujiannya | major |

Untuk catatan opsional tentang Score, [dokumentasi resmi TypeSafe](https://docs.typesafe.ai/primitives/score) menjelaskan keluaran skor, probabilitas per tingkat, dan confidence. Tabel naskah tidak menyatakan hal yang bertentangan; pelengkapan hanya untuk konsistensi rincian antartipe.

## Penilaian perkembangan bab

Skala 1-5 digunakan sebagai ringkasan kualitatif untuk bukti dan paparan dalam Bab II. Skor bukan nilai akademik, ukuran penulis, atau keputusan kelulusan. Dua dimensi empiris ditandai tidak dapat dinilai karena review berfokus pada landasan teori dan hasil pengujian belum tersedia.

| Dimensi | Skor | Dasar |
| --- | --- | --- |
| Pertanyaan dan cakupan | 4/5 | Batas layanan dan unit evaluasi jelas pada `Project/b2-bab2.tex:16` dan `:80`, sejalan dengan tujuan Bab I |
| Landasan literatur dan kontribusi | 3/5 | Pembanding relevan dan batas skor dibahas pada `:205`; celah evaluasi terhadap pembanding belum tegas pada `:207` |
| Kesesuaian metode dan desain empiris | Tidak dapat dinilai dari Bab II | Teori selaras dengan rancangan, tetapi bukti pelaksanaan dan hasil belum tersedia pada `Project/b5-bab5.tex:6` |
| Analisis empiris, klaim hasil, dan ketidakpastian | Tidak dapat dinilai dari Bab II | Bab ini berisi teori dan rancangan ukuran, bukan hasil; landasan penafsiran ukuran masih perlu dilengkapi pada `Project/b2-bab2.tex:76` dan `:78` |
| Transparansi dan keterlacakan paparan | 3/5 | Kunci sitasi dan label tersedia; rujukan langsung pada `:87` dan `:96` serta dokumentasi metrik belum lengkap |

Tidak dihitung skor total karena dua dimensi tidak dapat dinilai. Pola penilaian menunjukkan cakupan yang cukup terarah dengan pekerjaan utama pada sintesis kontribusi dan keterlacakan argumen.

## Pedoman pelaporan

Bab II merupakan kajian naratif pendukung pengembangan sistem dan evaluasi teknis RAG. CONSORT, STROBE, PRISMA, serta ARRIVE tidak diterapkan karena cakupan yang diperiksa bukan uji klinis, epidemiologi observasional, tinjauan sistematis, atau eksperimen hewan. Menyebut pemilihan sumber sebagai kajian terarah sudah memadai; tidak diperlukan klaim tinjauan sistematis.

## Verifikasi sumber terarah

Pemeriksaan berikut tidak merupakan audit penuh seluruh daftar pustaka. Akses web dilakukan pada 29 November 2026; yang dikirim ke layanan pencarian adalah pengenal publik atau istilah dokumentasi.

| Rujukan | Sumber yang diperiksa | Hasil dan batas |
| --- | --- | --- |
| ref-3, Marcel | PDF lokal penuh pada bagian metode/evaluasi, terutama hlm. 183-185; [rekaman ACL](https://aclanthology.org/2025.emnlp-demos.13/) | Set evaluasi berisi 95 pertanyaan; angka 0,70 dan 0,40 ditemukan. Nama konfigurasi perlu diperjelas sebagaimana m3 |
| ref-13, GLM-OCR | [Rekaman dan abstrak laporan](https://arxiv.org/abs/2603.10910) | Identitas laporan dan pembahasan alur tata letak/pengenalan wilayah ditemukan; kemampuan pada korpus PASsistant belum diuji oleh review ini |
| ref-14, chunking | [Rekaman dan abstrak preprint](https://arxiv.org/abs/2601.14123) | Natural Questions serta temuan overlap sesuai ringkasan naskah; batas bahwa hasil berasal dari konfigurasi tertentu sudah tepat |
| ref-21, Budiasto | [Abstrak penerbit](https://jurnal.iaii.or.id/index.php/RESTI/article/view/8018) | Angka 12 dokumen, 160 pertanyaan, dan 16 kasus penolakan sesuai ringkasan. Tidak digunakan untuk memastikan fitur yang tidak dijelaskan abstrak |
| ref-44, Yafie | [Abstrak penerbit](https://www.jurnal.polgan.ac.id/index.php/sinkron/article/view/16088) | Angka 100 pertanyaan, akurasi 84%, dan 30 partisipan sesuai ringkasan. Tidak dilakukan penilaian ulang hasil eksperimen |
| ref-22, ref-23, ref-24 | Dokumentasi resmi Context Recall, Faithfulness, dan Factual Correctness yang ditautkan pada M2 | Definisi pokok sesuai; diperlukan penjelasan varian, model penilai, serta batas skor |
| ref-40 dan rincian tipe Score | [Noul](https://docs.typesafe.ai/primitives/noul), [Score](https://docs.typesafe.ai/primitives/score) | Noul berupa probabilitas ya dan tidak memiliki field confidence terpisah; ringkasan naskah tidak bertentangan. Rincian Score dapat diperjelas secara opsional |

## Batas review

- Seluruh sumber Bab II dan bibliografi dibaca; bab lain digunakan untuk pemeriksaan silang, bukan direview menyeluruh. Pemeriksaan tampilan terbatas pada Bab II.
- Isi lengkap semua 36 rujukan Bab II tidak diaudit. Temuan yang memerlukan perbandingan mendalam dengan Yafie/Budiasto masih perlu pemeriksaan teks lengkap sebelum menyimpulkan keterbatasan mereka.
- Tidak dijalankan eksperimen PASsistant, penilaian ulang RAGAS, pemeriksaan korpus, atau pengukuran kualitas OCR. Tidak dinyatakan bahwa hasil sistem telah direproduksi.
- Bab V belum memuat hasil. Karena itu, pernyataan hubungan teori dengan pelaksanaan belum dapat dikonfirmasi sebagai capaian aktual.
- Pedoman format tugas akhir kampus yang rinci tidak tersedia dalam pemeriksaan ini. Saran pengelompokan subbab dan penambahan tahun pada tabel bersifat opsional.
- `project_map` tidak tersedia dan perintah `oleafly` tidak ditemukan pada PATH. Struktur, kunci sitasi, dan label diperiksa langsung dari sumber; kompilasi menggunakan compiler desktop yang tersedia. Tidak dipasang perangkat tambahan dan tidak diubah pengaturan proyek.

## Urutan revisi yang disarankan

1. Tegaskan pertanyaan evaluasi dan dasar kontribusi pada akhir Penelitian Terdahulu, lalu cocokkan dengan sasaran Bab I dan protokol Bab IV.
2. Lengkapi konsep penilaian otomatis dan batasnya, serta uraian pemotongan yang benar-benar digunakan.
3. Isi Gambar 2.1, perbaiki tujuan rujukan subbab, dan perjelas nama baseline Marcel.
4. Lengkapi penanda akses dokumentasi dan rapikan pengantar/pengelompokan bila diperlukan.
