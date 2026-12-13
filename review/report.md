# Review Bab I — Pendahuluan

> Tindak lanjut 28 November 2026: Bab I telah direvisi berdasarkan analisis dokumen dan studi literatur, dengan evaluasi teknis berbasis skenario. Pengguna mengonfirmasi bahwa penelitian tidak memiliki hasil survei atau wawancara. Tujuan evaluasi diperjelas, rujukan ke Subbab 3.1.1 dan 4.12 dihapus dari Bab I, dan diagram alur dilengkapi. Kompilasi ulang berhasil setelah direktori kompilasi diarahkan ke `Project`; tampilan tujuh halaman Bab I telah diperiksa. Kerangka enam bab dinyatakan sebagai rencana laporan akhir; penyelarasan isi Bab V–VI masih merupakan pekerjaan pada bab terkait. Laporan di bawah merekam kondisi sebelum revisi sehingga nomor barisnya bersifat historis.

Tanggal: 28 November 2026. Dokumen utama: `Project/laporan.tex`. Objek utama: seluruh `Project/b1-bab1.tex`, dengan pemeriksaan silang terhadap identitas penelitian, daftar pustaka, dan bagian terkait pada Bab II–VI. Review ini diasumsikan sebagai umpan balik pengembangan untuk draf tugas akhir milik pengguna.

**Status kompilasi:** upaya kompilasi baru melalui compiler bawaan Codex berakhir dengan `Compilation timed out` saat penyiapan format dan pengunduhan dependensi. Tidak ada lokasi kesalahan sumber Bab I yang ditetapkan oleh hasil tersebut. Log Oleafly yang sudah ada juga mencatat masalah direktori pembacaan `a0-identitas.tex` pada `Project/laporan.tex:23`; itu merupakan hasil pemeriksaan terdahulu, bukan diagnosis dari percobaan baru ini. Tampilan diperiksa menggunakan PDF yang sudah tersedia, `Project/laporan.pdf`, halaman PDF 13–18, yang bernomor cetak 1–6. Teks Bab I pada PDF tersebut sesuai dengan bagian sumber yang ditinjau. Keberhasilan kompilasi ulang seluruh proyek belum terverifikasi.

## Ringkasan

Bab I mengusulkan PASsistant sebagai chatbot informasi akademik berbahasa Indonesia berbasis RAG dan LLM untuk mahasiswa Teknik Informatika Universitas Pasundan. Argumen bergerak dari kebutuhan informasi, penggunaan antarmuka percakapan, pencarian bukti, sampai jawaban bersitasi dan penjelasan ketika bukti tidak memadai. Susunan ini mudah diikuti, dan pembatasan produk sebagai sarana informasi membantu menjaga kewajaran tujuan. Tiga prioritas revisi adalah memperkuat dasar masalah pada konteks lokal, menghubungkan tujuan dengan ukuran keberhasilan yang dapat diperiksa, serta menyelaraskan rujukan dan sistematika dengan isi proyek saat ini. Ada pula gambar alur yang belum tampil dan beberapa batas evaluasi yang perlu diperjelas.

## Kekuatan

- **Alur latar belakang terarah.** `Project/b1-bab1.tex:9`, `:11`, `:13`, dan `:15` menghubungkan contoh kebutuhan akademik dengan pilihan pendekatan secara bertahap. Bab tidak dibuka dengan uraian teknologi yang panjang tanpa konteks pengguna.
- **Kehati-hatian terhadap bukti sudah menjadi bagian desain.** `Project/b1-bab1.tex:17` membedakan keberadaan sitasi dari dukungan sumber terhadap klaim, lalu membahas jawaban parsial. Ini merupakan dasar yang tepat untuk menyusun evaluasi, asalkan diteruskan menjadi indikator yang eksplisit.
- **Batas kewenangan produk jelas.** `Project/b1-bab1.tex:44` mengecualikan keputusan akademik, perubahan data mahasiswa, dan integrasi dengan rekam resmi. Pembatasan ini sesuai dengan fokus layanan informasi.
- **Kasus evaluasi tidak disamakan seluruhnya.** `Project/b1-bab1.tex:45` memisahkan pertanyaan dengan jawaban rujukan dari skenario bukti tidak tersedia dan pertanyaan lanjutan. Pemisahan ini layak dipertahankan.

## Komentar mayor

### M1. Dasar masalah pada konteks lokal belum cukup ditunjukkan

- **Lokasi:** `Project/b1-bab1.tex:9`, `:13`, dan `:22` — Latar Belakang dan Identifikasi Masalah.
- **Pengamatan:** Bab menyebut bahwa “tantangannya adalah menghubungkan pertanyaan mahasiswa dengan ketentuan yang relevan”, tetapi penjelasan lokal masih berupa ilustrasi. Laman kurikulum menunjukkan adanya informasi terstruktur; belum ditunjukkan bagaimana layanan informasi saat ini berjalan, bagian apa yang menyulitkan pengguna, dan dari mana kebutuhan tersebut diketahui.
- **Mengapa penting:** dasar penerapan sistem di program studi tertentu perlu dapat dibedakan dari kemungkinan masalah yang berlaku umum. Keberadaan tabel kurikulum belum cukup untuk menyimpulkan frekuensi kesulitan, beban layanan, atau besarnya manfaat chatbot. Naskah saat ini juga belum mengklaim angka-angka tersebut, sehingga revisi sebaiknya menjaga kehati-hatian yang sudah ada.
- **Tindakan yang disarankan:** tambahkan satu paragraf berbasis bukti yang memang tersedia, misalnya hasil analisis dokumen dengan lokasi sumber, catatan observasi layanan, atau ringkasan wawancara yang terdokumentasi. Jelaskan sumber dan waktu pengamatan. Jika bukti yang tersedia hanya analisis dokumen, nyatakan masalah sebagai kebutuhan penelusuran yang ditemukan melalui analisis tersebut dan batasi klaimnya. Survei kuantitatif baru tidak otomatis diperlukan; jangan mengisi celah ini dengan angka atau temuan yang belum dikumpulkan.

### M2. Tujuan kualitas jawaban belum dihubungkan dengan cara menentukan ketercapaiannya

- **Lokasi:** `Project/b1-bab1.tex:17`, `:32`, `:33`, `:34`, dan `:62` — Latar Belakang, Tujuan, serta Pengujian dan Evaluasi.
- **Pengamatan:** sasaran terakhir berbunyi “menilai kualitas jawaban serta konteks berdasarkan data uji yang tersedia”. Bab belum menjelaskan secara ringkas aspek kualitas apa yang menjadi bukti ketercapaian. Sementara itu, masalah utamanya mencakup dukungan bukti terhadap klaim, kelengkapan aspek pertanyaan, dan keterlacakan sumber. Rujukan ke rancangan pengujian belum dapat menyelesaikan celah ini karena Subbab 4.12 belum tersedia pada sumber saat ini.
- **Mengapa penting:** sistem yang menghasilkan jawaban dan penanda sitasi belum tentu memenuhi kebutuhan dukungan bukti yang ditekankan latar belakang. Pembaca perlu mengetahui bagaimana tujuan pembangunan akan diperiksa, tanpa menuntut seluruh rumus atau detail instrumen dimasukkan ke Bab I.
- **Tindakan yang disarankan:** tambahkan ringkasan hubungan sasaran dengan bukti evaluasinya, lalu uraikan protokol pada bab metode/pengujian yang benar. Contohnya: keterlacakan metadata diperiksa terhadap dokumen asal; kualitas pencarian dinilai dari kecukupan konteks; jawaban diperiksa terhadap rujukan; ketepatan dukungan sitasi diperiksa pada klaim dan petikan terkait; serta pertanyaan lanjutan dan bukti tidak memadai diuji melalui skenario tersendiri. Jelaskan kriteria interpretasi atau penerimaan yang beralasan sebelum hasil dipakai untuk menyatakan tujuan tercapai. Jangan menyamakan penyebutan RAGAS dengan penilaian seluruh aspek tersebut secara otomatis.

### M3. Rujukan metode dan sistematika belum sesuai dengan isi proyek

- **Lokasi:** `Project/b1-bab1.tex:61`, `:62`, `:72`, `:73`, `:74`, dan `:75`.
- **Pengamatan yang dapat dipastikan:**
  - Baris 61 menyatakan pemetaan XP dibahas pada “Subbab 3.1.1”. `Project/b3-bab3.tex` memiliki Bagian 3.1 Rancangan Penelitian, tetapi tidak memiliki subbagian tersebut atau pemetaan XP yang dijanjikan.
  - Baris 62 menunjuk “Subbab 4.12”. Sumber `Project/b4-bab4.tex` saat ini hanya memuat dua bagian utama, Analisis Kebutuhan Sistem dan Pemodelan Berbasis Skenario; bagian rancangan pengujian yang ditunjuk belum ada.
  - Baris 74 menyebut Bab V Implementasi dan Evaluasi, sedangkan `Project/b5-bab5.tex:6` berjudul Kesimpulan dan Saran dan masih berisi petunjuk template.
  - Baris 75 menyebut Bab VI Penutup, sedangkan `Project/b6-bab6.tex:1` berjudul Penulisan dengan LaTeX — INI HANYA TUTORIAL. Berkas itu masih dimasukkan pada mode laporan melalui `Project/laporan.tex:81`.
  - Uraian Bab III pada baris 72 menjanjikan kerangka berpikir, gambaran produk, dan profil konteks; bagian-bagian itu belum tersedia sebagai pembahasan yang dijanjikan. Uraian Bab IV pada baris 73 juga melampaui isi sumber yang ada.
- **Mengapa penting:** pembaca tidak dapat mengikuti alasan pemilihan metode dan evaluasi melalui rujukan yang diberikan. Ini merupakan ketidaksesuaian antarbagian draf, bukan bukti bahwa implementasi atau pengujian tidak pernah dilakukan.
- **Tindakan yang disarankan:** tetapkan struktur akhir laporan, lengkapi bagian yang memang akan dipakai, dan selaraskan uraian sistematika dengan isi aktual. Gunakan rujukan otomatis ke label bagian setelah bagian sasaran tersedia. Jika bagian-bagian tersebut masih direncanakan, tandai statusnya secara konsisten sebagai rancangan; jangan menyajikannya sebagai uraian yang sudah dapat ditemukan pembaca.

## Komentar minor

### m1. Gambar 1.1 belum berisi diagram

**Lokasi:** `Project/b1-bab1.tex:49` dan `:53`–`:54`. Baris `includegraphics` dikomentari sehingga lingkungan gambar hanya memuat caption. Pemeriksaan visual halaman cetak 5 mengonfirmasi bahwa diagram tidak tampil. Masukkan diagram alur yang sesuai dengan tahapan dan siklus pengembangan, atau hilangkan rujukan serta caption sampai gambar tersedia. Ganti penyebutan nomor gambar yang ditulis manual dengan rujukan otomatis saat revisi dilakukan.

### m2. Batas dokumen sumber masih terlalu umum

**Lokasi:** `Project/b1-bab1.tex:42`. Frasa “dokumen akademik yang relevan” dan “dokumen tingkat fakultas yang sesuai” belum memberi gambaran yang cukup tentang sumber untuk topik kurikulum, cuti, biaya, dan ujian susulan yang digunakan sebagai contoh. Sebutkan kategori dan edisi sumber yang benar-benar dipakai, atau arahkan pembaca ke inventaris korpus pada bagian yang tersedia. Batasan bahwa jawaban mengikuti edisi dokumen sudah tepat; jangan menyebut dokumen tersebut paling mutakhir tanpa pemeriksaan.

### m3. Peran data pengembangan dan data uji perlu dibedakan

**Lokasi:** `Project/b1-bab1.tex:60`. Pernyataan “Test set digunakan untuk menelaah tipe pertanyaan, jawaban rujukan, dan petikan pembanding” belum menjelaskan apakah contoh yang sama juga dipakai untuk menyesuaikan sistem. Ini belum membuktikan kebocoran evaluasi. Jelaskan di bagian metode apakah ada data pengembangan terpisah, kapan set evaluasi ditetapkan, bagaimana rujukan divalidasi, dan apakah hasil hanya menggambarkan skenario yang sudah diketahui selama pengembangan. Jika satu set dipakai secara berulang untuk pengembangan, laporkan batas interpretasinya secara terbuka.

### m4. Posisi kontribusi penerapan dapat ditegaskan

**Lokasi:** `Project/b1-bab1.tex:11` dan `:19`. Bab sudah membatasi fokus pada penerapan dan tidak membuat klaim kebaruan algoritmik. Tambahkan satu kalimat yang menghubungkan penelitian terdahulu dengan kontribusi penerapan PASsistant, misalnya cakupan dokumen, konteks pengguna, atau aspek evaluasi yang benar-benar dilaksanakan. Jangan menyatakan bahwa chatbot akademik berbahasa Indonesia atau sitasi halaman belum pernah diteliti; Bab II sendiri membahas pembanding yang dekat pada `Project/b2-bab2.tex:197`–`:205`.

### m5. Status fitur tambahan pada Bab IV belum dijelaskan dalam lingkup Bab I

**Lokasi:** `Project/b1-bab1.tex:43`–`:44`, dibandingkan dengan `Project/b4-bab4.tex:64`–`:65`. Bab IV memasukkan lampiran percakapan dan demonstrasi rekam mahasiswa dengan data sintetis sebagai kebutuhan fungsional. Bab I belum menjelaskan apakah keduanya bagian evaluasi utama atau demonstrasi tambahan. Ini tidak bertentangan langsung dengan pengecualian integrasi rekam resmi, tetapi batasnya perlu diperjelas agar cakupan yang dinilai konsisten.

## Catatan per lokasi

Seluruh lokasi pada tabel berikut merujuk `Project/b1-bab1.tex`; urutan mengikuti nomor baris sumber.

| Baris | Petikan singkat | Masalah | Saran | Keparahan |
| --- | --- | --- | --- | --- |
| 9 | “pengguna tetap perlu menemukan baris” | Menjelaskan karakter tugas, belum menunjukkan masalah layanan lokal | Kaitkan dengan bukti analisis atau pengamatan yang tersedia | major |
| 11 | “dasar untuk mempertimbangkan chatbot” | Hubungan dengan kontribusi penerapan belum eksplisit | Tambahkan transisi singkat menuju fokus PASsistant | minor |
| 13 | “Sebagai ilustrasi” | Kebutuhan lokal terutama masih berbentuk ilustrasi | Bedakan ilustrasi dari temuan analisis konteks | major |
| 17 | “klaim yang belum sepenuhnya didukung” | Masalah dukungan klaim perlu dibawa ke evaluasi | Tentukan pemeriksaan dukungan sitasi, tidak hanya keberadaannya | major |
| 34 | “menilai kualitas jawaban serta konteks” | Dimensi dan bukti ketercapaian belum cukup jelas | Hubungkan sasaran dengan ukuran dan protokol penilaian | major |
| 42 | “dokumen akademik yang relevan” | Identitas dan batas korpus belum cukup terlihat | Ringkas kategori/edisi dan rujuk inventaris sumber | minor |
| 43 | “Fungsi utama mencakup” | Status lampiran dan demonstrasi sintetis belum disebut | Selaraskan cakupan dengan kebutuhan Bab IV | minor |
| 49 | “Gambar 1.1 merangkum alur” | Diagram yang dirujuk belum tampil | Lengkapi diagram atau tunda rujukannya | minor |
| 53 | “% ... includegraphics” | Pemuatan gambar dinonaktifkan | Sertakan aset yang benar ketika diagram siap | minor |
| 60 | “Test set digunakan untuk menelaah” | Hubungan data pengembangan dan evaluasi belum dilaporkan | Jelaskan pemisahan atau batas evaluasinya | minor |
| 61 | “Subbab 3.1.1” | Bagian pemetaan XP belum tersedia | Lengkapi pemetaan dan gunakan label bagian | major |
| 62 | “Subbab 4.12” | Bagian rancangan pengujian belum tersedia | Selaraskan rujukan dengan bagian yang benar-benar ada | major |
| 72 | “kerangka berpikir teoretis, gambaran produk” | Cakupan uraian melampaui isi Bab III saat ini | Sesuaikan sistematika atau lengkapi bagian sasaran | major |
| 73 | “perancangan arsitektur ... rancangan pengujian” | Pembahasan yang dijanjikan belum tersedia pada Bab IV | Samakan uraian dengan struktur akhir | major |
| 74 | “Bab V ... Implementasi dan Evaluasi” | Bab V saat ini Kesimpulan dan Saran | Selaraskan pembagian bab dan berkas | major |
| 75 | “Bab VI ... Penutup” | Bab VI saat ini tutorial LaTeX | Selaraskan isi dan struktur akhir laporan | major |

## Penilaian per dimensi

Penilaian ini merangkum dukungan yang tampak dalam draf Bab I untuk keperluan revisi, bukan nilai akademik, penilaian penulis, atau keputusan publikasi. Skala ordinal 0–4: 1 dukungan terbatas, 2 dukungan campuran, 3 dukungan substansial, dan 4 dukungan kuat. Bukti yang belum tersedia ditandai terpisah dan tidak diberi skor nol. Rentang menunjukkan ketidakpastian penilaian pembaca, bukan interval kepercayaan statistik. Tidak dihitung skor gabungan.

| Dimensi | Status | Skor / rentang | Dasar |
| --- | --- | --- | --- |
| Pertanyaan dan lingkup | Dinilai | 3 / 2–3 | Pertanyaan dan batas kewenangan jelas pada baris 24 dan 44; dasar kebutuhan lokal serta batas korpus masih perlu dipertegas |
| Landasan literatur dan kontribusi | Dinilai | 3 / 2–3 | Literatur dihubungkan dengan alur argumen pada baris 11–17; posisi kontribusi penerapan dapat dibuat lebih eksplisit |
| Kesesuaian metode dan rancangan | Dinilai | 2 / 1–3 | Baris 49–62 menguraikan tahap pembangunan dan evaluasi, tetapi rujukan rinci serta bukti ketercapaian belum tersedia |
| Analisis, klaim, dan ketidakpastian hasil | Belum dapat dinilai | — | Bab I belum menyajikan hasil; review ini tidak menilai performa empiris sistem |
| Transparansi dan keterulangan | Dinilai | 2 / 1–3 | Baris 42 dan 45 memberi batas sumber dan skenario; baris 60–62 belum memberi jalur lengkap menuju protokol/data uji yang dapat diperiksa |

## Pemeriksaan sitasi

- Ketujuh kunci sitasi yang dipakai Bab I (`ref-1`, `ref-2`, `ref-3`, `ref-4`, `ref-5`, `ref-9`, dan `ref-10`) memiliki entri pada `Project/a7-pustaka.bib`. Kecocokan kunci tidak dengan sendirinya membuktikan dukungan isi sumber.
- Pemeriksaan terbatas atas `ref-1` menunjukkan bahwa laman yang dirujuk memang menyajikan kurikulum 2021 dengan kode mata kuliah, nama, dan SKS per semester. Laman tersebut dapat mendukung contoh format informasi pada baris 9; laman itu tidak digunakan sebagai bukti frekuensi kesulitan mahasiswa. [Laman kurikulum IF UNPAS](https://if.unpas.ac.id/berita/mata-kuliah-baru-program-studi-teknik-informatika-unpas/).
- Judul, penulis, tahun, dan rentang halaman `ref-3` sesuai dengan rekaman ACL Anthology. Abstraknya mendukung deskripsi umum Marcel sebagai asisten admisi yang memakai RAG dengan sumber universitas pada baris 11. Pemeriksaan ini terbatas pada metadata dan abstrak. [Trienes et al., Marcel](https://aclanthology.org/2025.emnlp-demos.13/).
- Metadata dan abstrak `ref-5` mendukung pembedaan kualitas jawaban dan kualitas sitasi, serta kemungkinan dukungan sitasi yang tidak lengkap, sebagaimana digunakan pada baris 17. Pemeriksaan ini tidak menggantikan audit seluruh klaim terhadap teks lengkap. [Gao et al., Enabling Large Language Models to Generate Text with Citations](https://aclanthology.org/2023.emnlp-main.398/).
- Isi lengkap dan penunjuk halaman sumber Page–Gehlbach, Lewis, Pressman, serta RAGAS tidak diverifikasi dalam review ini. Tidak ada kesimpulan bahwa referensi tersebut keliru.

## Pedoman pelaporan

CONSORT, STROBE, PRISMA, dan ARRIVE tidak diterapkan karena objek yang ditinjau adalah pendahuluan tugas akhir pengembangan perangkat lunak. Kesesuaian format dengan pedoman resmi tugas akhir program studi belum diaudit karena pedoman tersebut tidak tersedia dalam bahan review.

## Batas review

- Review utama mencakup Bab I. Bab lain dibaca pada bagian yang diperlukan untuk memeriksa konsistensi dan rujukan; laporan ini bukan review penuh seluruh tugas akhir.
- Naskah, daftar pustaka, konfigurasi, dan sumber gambar tidak diedit. Satu-satunya keluaran review yang ditambahkan ke proyek adalah laporan ini.
- PDF yang diperiksa adalah salinan yang telah tersedia. Keenam halaman Bab I telah dibaca dan diperiksa secara visual: teks terbaca, tidak terlihat tumpang tindih yang menghalangi pembacaan, dan Gambar 1.1 hanya menampilkan caption. Kompilasi baru tidak selesai sehingga status build bersih tidak dapat dinyatakan.
- Data observasi/wawancara, inventaris korpus, data uji, keluaran evaluasi, dan kode implementasi tidak tersedia sebagai bahan verifikasi pada review ini. Ketiadaan bahan tersebut dalam review tidak berarti bahan itu tidak dimiliki penulis.
- Pemeriksaan sumber eksternal dibatasi pada tiga sumber publik di atas. Teks draf tidak dikirim sebagai kueri pencarian.
- Angka penilaian bersifat formatif dengan ketidakpastian pembaca tunggal; tidak dikalibrasi terhadap penilai lain dan tidak merupakan ukuran mutu yang tervalidasi.
