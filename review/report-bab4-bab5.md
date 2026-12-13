# Telaah lanjutan BAB IV dan BAB V PASsistant

29 November 2026, WIB. Dokumen utama Project/laporan.tex. Telaah pengembangan mencakup BAB IV (4.1–4.7), BAB V (5.1–5.10), dan kaitannya dengan Lampiran A. Dasar pembandingnya adalah sasaran BAB I, definisi metrik BAB II, skema BAB III, dan laporan review sebelumnya. Laporan ini memakai draf terkini dan mengikuti keputusan untuk mempertahankan placeholder hasil RAG sementara.

**Kompilasi dan tampilan.** Build Oleafly terbaru tercatat berhasil dengan status ok: true dan tanpa galat. Hash PDF proyek cocok dengan keluaran build. BAB IV terdapat pada halaman PDF 47–68 (cetak 4-1–4-22) dan BAB V pada halaman PDF 69–90 (cetak 5-1–5-22). Kedua rentang diperiksa melalui ekstraksi teks dan pratinjau visual. Kode 5.1 tampil dan dirujuk dengan benar di PDF, walaupun pemetaan statis Oleafly menandainya. Tidak ditemukan penanda rujukan ganda tanda tanya pada kedua bab.

## Ringkasan

BAB IV kini memetakan enam kebutuhan fungsional ke empat use case dan menetapkan kriteria uji, arsitektur, serta cara mengukur kualitas RAG. BAB V menjelaskan implementasi dan mendokumentasikan 282 uji lokal yang lulus, sementara Subbab 5.9–5.10 sudah menyediakan struktur pelaporan untuk evaluasi akhir. Rekaman lokal mendukung sebagian pemeriksaan penerimaan. Bukti penilaian mutu jawaban masih belum tersedia, kesalahan nomor halaman masih terbuka, dan beberapa kriteria perlu dihubungkan lebih tegas ke hasil atau artefak yang akan dipakai untuk menilainya.

## Kekuatan

- BAB IV sekarang memberi dasar yang bisa diperiksa untuk menautkan fungsi ke kebutuhan. Tabel 4.4 mencakup KF-01 sampai KF-06 dan Tabel 4.13–4.14 memberikan kondisi dan keluaran yang diharapkan. Rancangan inti dan skenario pengelolaan sumber yang belum tersedia pada review sebelumnya kini sudah ada. Project/b4-bab4.tex:151–157, Project/b4-skenario-tambahan.tex:17–25, dan Project/b4-rancangan.tex:226–266.
- Bukti pengujian lokal dapat ditelusuri. XML dan CSV masing-masing memuat 200 uji unit dan 82 uji API berstatus lulus. Log mencatat 282 lulus, tiga peringatan, dan 35,58 detik. Semua nama kasus yang dirujuk di matriks lampiran ditemukan pada rekaman pengujian. Project/b5-bab5.tex:298–337 dan Project/a8-lampiran.tex:49–53.
- Lampiran A sekarang mencatat status per pemeriksaan. Hitungan baris matriks adalah 28 terverifikasi pada cakupan yang dinyatakan, 13 belum diuji, dan 1 belum terpenuhi. Jumlah itu merujuk pada 42 baris pemeriksaan penerimaan. Project/b5-bab5.tex:343–349 dan Project/a8-lampiran.tex:71–175.
- BAB V memisahkan mutu jawaban, dukungan petikan, kecocokan lokasi sumber, dan waktu respons. Draf juga membedakan kegagalan layanan dari kegagalan penilaian serta memberi setiap pertanyaan bobot yang sama ketika ada pengulangan. Project/b5-evaluasi.tex:83–89 dan :159–189, serta Project/b5-pembahasan.tex:37–73.

## Komentar mayor

### M1. Sasaran evaluasi RAG masih menunggu hasil

BAB I memasukkan kecukupan konteks, kesetiaan dan ketepatan jawaban, serta dukungan sitasi sebagai sasaran. Subbab 5.9–5.10 saat ini berisi format pelaporan dengan 80 penanda pengisian. Status ini sesuai dengan keputusan yang dicatat penulis. Uji lokal dan contoh sitasi dengan data simulasi mendukung perilaku komponen yang diuji. Temuan tersebut belum menyediakan nilai kualitas PASsistant pada korpus akademik akhir atau dasar untuk memilih konfigurasi.

Saat hasil siap diisikan, prioritaskan satu pelaksanaan yang dapat ditelusuri dari versi korpus dan konfigurasi aktif sampai keluaran per pertanyaan, jawaban rujukan, metrik, pemeriksaan sitasi, dan keputusan per skenario. Tampilkan jumlah kasus layak dan berhasil dinilai serta alasan kegagalan. Jika konfigurasi dibandingkan, tampilkan hasil pada pasangan pertanyaan yang sama dan berapa pasangan yang tidak lengkap. Selaraskan pembahasan dan BAB VI setelah cakupan bukti akhir diketahui. Project/b1-bab1.tex:42, Project/b5-evaluasi.tex:5, :65–89, dan :121, Project/b5-pembahasan.tex:13–23, serta research/notes/bab5-data-evaluasi.md:5.

### M2. Ketepatan halaman sumber masih belum memenuhi N-01

Pengindeks menyimpan nomor halaman berbasis satu pada daftar lokasi dalam payload. Pembentuk sitasi meneruskan daftar itu, tetapi mengambil lokasi pertama untuk kolom halaman tampil dan menambah satu lagi. Karena itu, halaman sumber pertama dapat tampil sebagai halaman 2. Untuk potongan lintas halaman, daftar lokasi dan kolom halaman tampil juga memiliki peran berbeda. Hal ini langsung memengaruhi keterlacakan yang dijanjikan oleh KNF-01 dan mengganggu penilaian kecocokan metadata di Tabel 5.9.

Pertahankan status P pada N-01b sampai satu konvensi diterapkan pada alur lengkap. Verifikasi keluaran sitasi dari payload indeks untuk halaman pertama, halaman berikutnya, dan satu potongan lintas halaman. Nyatakan bagaimana daftar seluruh lokasi dapat diperiksa dan apa arti kolom halaman tampil. Project/b4-rancangan.tex:256, Project/b5-bab5.tex:347, Project/a8-lampiran.tex:129–131, dan Project/b5-evaluasi.tex:183–189. Pemeriksaan kode lokal mengonfirmasi operasi tersebut pada src/services/indexing.py:241 dan :279 serta src/services/response_generation.py:178–186 dan :224–232.

### M3. Titik pengukuran Passage Recall@k perlu ditetapkan

BAB IV dan BAB V membedakan k potongan utama dari konteks setelah penambahan tetangga atau perluasan graf. Pada kode yang diperiksa, kandidat digabung, perluasan graf yang aktif berjalan, bukti lama dapat disisipkan untuk pertanyaan lanjutan, lalu daftar dipotong menjadi k dan tetangga dapat ditambahkan. Penyusun konteks kemudian dapat menyaring kembali potongan. Akibatnya, daftar k setelah perluasan graf tidak dapat sekaligus mewakili hasil sebelum perluasan. Tanpa titik pencatatan yang eksplisit, dua konfigurasi dapat menghasilkan angka dengan arti berbeda.

Tetapkan satu titik untuk Passage Recall@k dan cantumkan apakah potongan graf serta bukti dari giliran sebelumnya ikut dihitung. Apabila analisis menilai tambahan cakupan dari graf, simpan kandidat berperingkat dengan aturan dan anggaran k yang sama sebelum dan sesudah graf, lalu simpan konteks yang benar-benar diserahkan ke generator secara terpisah. Gunakan definisi itu pada narasi dan Tabel 5.7. Project/b4-rancangan.tex:159–161 dan :285, Project/b5-evaluasi.tex:83 dan :93–95, serta src/utils/nodes/retrieval.py:162–199 dan src/services/response_generation.py:75–91.

### M4. Sebagian kriteria penerimaan belum memiliki pasangan bukti yang eksplisit

U-04 menetapkan kondisi bukti lengkap, parsial, dan kosong. Tabel 5.10 mencantumkan dua kondisi terakhir. Kelompok utama dapat memuat pertanyaan dengan bukti lengkap, tetapi hubungan antara hasil metriknya dan keputusan lulus U-04 untuk pertanyaan dua aspek belum ditetapkan. Pada U-05, BAB IV menetapkan pembatalan HTTP biasa, SSE, dan WebSocket. Lampiran memetakan pembatalan SSE dan WebSocket, sementara baris HTTP biasa hanya memeriksa respons berhasil. Kasus pembatalan HTTP biasa dengan respons 409 dan keberhasilan giliran berikutnya sudah tercatat lulus dalam CSV. Pengiriman Telegram melalui layanan publik juga disebut belum diperiksa di dalam baris adaptor yang berstatus T.

Tambahkan tautan dari kondisi U-04 bukti lengkap ke lokasi dan aturan keputusan per kasus. Lengkapi U-05 dengan bukti pembatalan HTTP biasa dan pisahkan status uji adaptor dari status pengiriman kanal nyata jika keduanya termasuk kriteria penerimaan. Ikhtisar singkat per U dan N di 5.8 akan membantu pembaca melihat status kebutuhan tanpa menyimpulkannya dari jumlah kasus pytest. Project/b4-rancangan.tex:35–41 dan :230–234, Project/b5-evaluasi.tex:200–225, Project/a8-lampiran.tex:87–99, serta research/testing/bab5-test-cases.csv:210.

## Komentar minor

- Caption Gambar 4.1 menggunakan frasa “pembagian akses kedua aktor”. Gunakan “pembagian peran kedua aktor” agar maknanya selaras dengan keterangan tentang cakupan otorisasi operasi dokumen. Project/b4-bab4.tex:133 dan Project/b4-rancangan.tex:68.
- Gambar 4.8 mengaitkan ketepatan dukungan sitasi dengan petikan dan halaman. Tabel 5.9 sudah memisahkan dukungan petikan dari kecocokan metadata. Tambahkan baris metadata pada Gambar 4.8 atau jelaskan pembagian tersebut di caption. Pertahankan beda antara halaman yang terbukti salah dan sumber yang tidak dapat diperiksa. Project/figures/peta-evaluasi-bab4.tex:27–30, Project/b4-rancangan.tex:289, dan Project/b5-evaluasi.tex:179–189.
- Tabel 5.2 pada halaman 5-1 dimulai dengan satu baris sebelum berlanjut. Tabel 5.9 menyisakan satu dari tiga baris pada halaman 5-18. Setelah hasil diisi dan tata letak stabil, pertimbangkan memindahkan awal kedua tabel agar barisnya lebih mudah dibandingkan. Project/b5-bab5.tex:52 dan Project/b5-evaluasi.tex:166.

## Catatan per baris

| Berkas | Baris | Bagian yang ditinjau | Tindakan | Tingkat |
| --- | ---: | --- | --- | --- |
| Project/a8-lampiran.tex | 97 | “Pengiriman melalui layanan Telegram publik belum diperiksa” | Pisahkan keputusan uji adaptor dan pengiriman kanal jika keduanya wajib. | Mayor |
| Project/a8-lampiran.tex | 99 | “Permintaan HTTP biasa” | Tambahkan pemeriksaan pembatalan HTTP yang sudah tercatat. | Mayor |
| Project/b4-bab4.tex | 133 | “pembagian akses kedua aktor” | Gunakan “pembagian peran kedua aktor”. | Minor |
| Project/b4-rancangan.tex | 232 | “bukti lengkap, parsial, dan kosong” | Tautkan ketiganya ke keputusan aktual per skenario. | Mayor |
| Project/b4-rancangan.tex | 285 | “k potongan utama” | Tetapkan titik pengambilan potongan dan perlakuan terhadap graf serta bukti lama. | Mayor |
| Project/b5-bab5.tex | 52 | “Paket utama yang digunakan” | Periksa ulang pemenggalan tabel setelah tata letak final. | Minor |
| Project/b5-bab5.tex | 347 | “pembentuk sitasi kembali menambahkan satu” | Satukan konvensi dan verifikasi sitasi dari payload indeks. | Mayor |
| Project/b5-evaluasi.tex | 5 | “seluruh hasil evaluasi RAG ... masih berupa placeholder” | Isi dari pelaksanaan yang dapat dilacak saat hasil tersedia. | Mayor |
| Project/b5-evaluasi.tex | 166 | “Format hasil pemeriksaan klaim dan sitasi” | Usahakan tiga baris hasil berada pada satu halaman. | Minor |
| Project/figures/peta-evaluasi-bab4.tex | 27 | “Klaim dan sitasinya” | Bedakan dukungan petikan dari kecocokan metadata pada gambar. | Minor |

## Penilaian pengembangan

| Dimensi | Nilai / 5 | Dasar |
| --- | ---: | --- |
| Pertanyaan dan lingkup | 4 | Batas bahasa, jenis sumber, fungsi, serta keluaran utama jelas. Project/b1-bab1.tex:32–55 dan Project/b4-bab4.tex:19. |
| Landasan konsep dan kontribusi | 4 | Tujuan keterlacakan diterjemahkan menjadi model data dan rancangan evaluasi yang mengacu pada BAB II. Project/b4-rancangan.tex:72–113 dan :273–291. |
| Kesesuaian metode dan rancangan | 3 | Kriteria penerimaan, pemisahan data, dan pengukuran dirancang. Titik pengambilan potongan dan beberapa pasangan kriteria–bukti masih perlu dipastikan. Project/b4-rancangan.tex:198–236 dan :285. |
| Analisis, klaim, dan ketidakpastian | 3 | Uji lokal dilaporkan sesuai cakupan. Mutu RAG, profil waktu layanan, dan kesesuaian halaman akhir masih terbuka. Project/b5-bab5.tex:298–349 dan Project/b5-evaluasi.tex:5. |
| Transparansi dan keterulangan | 3 | Rekaman pytest tersedia dan keputusan simulasi dibatasi dengan jelas. Rekaman evaluasi akhir per pertanyaan serta konfigurasi aktif masih harus dilengkapi. Project/a8-lampiran.tex:16–53 dan Project/b5-evaluasi.tex:65–89. |

Nilai merangkum dukungan bukti pada draf kedua bab untuk keperluan revisi. Penelitian ini mengembangkan dan mengevaluasi prototipe perangkat lunak, sehingga pedoman pelaporan studi klinis dan tinjauan sistematis tidak diterapkan.

## Batas telaah

Pengujian aplikasi dan model tidak dijalankan ulang. Pemeriksaan angka menggunakan XML, CSV, dan log yang sudah tersedia, sedangkan pemeriksaan jalur halaman dan urutan retrieval dilakukan secara statis terhadap kode lokal. Kualitas jawaban pada korpus akhir, OCR pada dokumen asli, kinerja penyedia nyata, dan hasil dari eksperimen historis berada di luar bukti yang dinilai. BAB VI dibaca sebagai konteks dan masih memuat instruksi template pada bagian kesimpulan (Project/b6-bab6.tex:13).
