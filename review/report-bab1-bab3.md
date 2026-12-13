# Telaah lanjutan BAB III dan BAB I PASsistant

29 November 2026, WIB. Telaah pengembangan untuk draf tugas akhir. Cakupan utama meliputi BAB III (3.1–3.2) dan BAB I (1.1–1.6). BAB II, IV, dan V digunakan untuk memeriksa keselarasan metode, rancangan, dan pelaporan. Laporan review masing-masing bab yang terdahulu dipertahankan sebagai rekam perubahan.

**Kompilasi dan tampilan.** Build Oleafly terbaru tercatat berhasil dengan status ok: true dan tanpa galat. Hash PDF proyek cocok dengan keluaran build. BAB I berada pada halaman PDF 19–23 (cetak 1-1–1-5) dan BAB III pada halaman PDF 39–45 (cetak 3-1–3-7). Seluruh rentang diperiksa melalui ekstraksi teks dan tampilan halaman. Rujukan otomatis dan sitasi yang diperiksa tampil. Rujukan manual dari BAB II ke Subbab 3.1.1 tetap terlihat dalam teks walaupun bagian tersebut belum ada.

## Ringkasan

BAB I sudah menyatakan satu rumusan masalah, tiga sasaran yang dapat diperiksa, dan batas evaluasi teknis. Subbab 3.2 menerjemahkan tiga kelompok persoalan menjadi usulan fitur PASsistant yang sejalan dengan tujuan tersebut. Namun, Subbab 3.1 masih mengurutkan nama bab dan menyebut teknologi yang berbeda dari BAB V. Dasar masalah dalam konteks program studi juga masih memerlukan jejak ke contoh dokumen, sementara Gambar 1.1 perlu memperjelas pemisahan umpan balik pengembangan dari evaluasi akhir.

## Kekuatan

- **Sasaran BAB I dapat diperiksa.** Sasaran basis pengetahuan, alur tanya jawab, dan evaluasi telah dipasangkan dengan pemeriksaan metadata, skenario penerimaan, dan penilaian konteks, jawaban, serta dukungan sitasi. Celah utama dari review BAB I terdahulu sudah ditangani. Project/b1-bab1.tex:40–45.
- **Lingkup membatasi klaim dengan jelas.** BAB I menetapkan dokumen akademik publik dan percakapan teks serta membatasi evaluasi pada kemampuan teknis. Batas tersebut memberi ruang untuk bukti parsial, pertanyaan lanjutan, dan evaluasi prototipe tanpa perlu mengukur dampak layanan organisasi. Project/b1-bab1.tex:51–56.
- **Rantai masalah dan solusi mudah diikuti.** Tiga faktor pada Tabel 3.2 dipakai kembali pada Tabel 3.3 untuk menghubungkan persebaran ketentuan dengan basis pengetahuan, penelusuran manual dengan pencarian bersitasi, dan bahasa sehari-hari dengan pengelolaan konteks. Project/b3-bab3.tex:199–201 dan :303–310.
- **Visual yang sempat bermasalah sudah membaik.** Gambar 1.1 tampil, Tabel 3.1 memiliki judul dan penanda lanjutan, serta kedua fishbone berada dalam batas lebar teks pada PDF yang diperiksa. Project/b1-bab1.tex:64–65 dan Project/b3-bab3.tex:66–71, :177, :281.

## Komentar mayor

### M1. Tabel 3.1 belum menggambarkan pelaksanaan penelitian PASsistant

Tabel 3.1 mengikuti enam bagian laporan dari Pendahuluan hingga Kesimpulan. Tahap 3 menyebut “pengkodean rest api menggunakan golang” dan “balck box”. Diagram pada baris tersebut hanya menampilkan identifikasi aktor dan kebutuhan. BAB V mendokumentasikan Python, FastAPI, dan uji unit serta API. Tahap 5 juga mencantumkan distribusi kepada pengguna dan deployment tanpa menjelaskan statusnya. Penyiapan data berjawaban rujukan, pemisahan set pengembangan dan evaluasi akhir, serta evaluasi kualitas RAG juga belum memiliki tahap yang dapat ditemukan dalam tabel. Pembaca belum bisa mengikuti bagaimana rancangan menghasilkan bukti untuk menjawab rumusan masalah. Project/b3-bab3.tex:78–95, Project/b1-bab1.tex:71–76, dan Project/b5-bab5.tex:15, :71, :298–311.

Gunakan lima tahap yang sudah diperkenalkan di Subbab 1.5 dan tulis keluaran yang dapat diperiksa pada masing-masing tahap. Rangka yang bisa dipakai:

| Tahap | Keluaran yang dicatat |
| --- | --- |
| Analisis dokumen dan studi literatur | Contoh hambatan penelusuran, daftar kebutuhan, dan batas lingkup. |
| Penyiapan sumber dan data uji | Inventaris korpus, lokasi bukti, pertanyaan dan jawaban rujukan, serta pembagian set. |
| Pembangunan perangkat lunak | Rancangan, implementasi PASsistant, dan catatan revisi yang didukung hasil pengujian pengembangan. |
| Pengujian dan evaluasi | Rekaman uji perangkat lunak, lalu hasil evaluasi RAG, sitasi, dan skenario khusus saat tersedia. |
| Kesimpulan dan saran | Ketercapaian tiap sasaran, batas bukti, dan saran berdasarkan temuan. |

Tunjukkan penerapan XP dengan satu alur yang benar-benar dapat ditelusuri dari kebutuhan ke rancangan, implementasi, dan bukti uji. Misalnya, KF-03 dapat diikuti sampai skenario U-03 dan status U-03a–c. Jika ada revisi berdasarkan pengujian, sebutkan perubahannya dengan bukti yang tersedia. BAB II masih menunjuk “Subbab 3.1.1”; tambahkan subbab tersebut apabila memang diperlukan, atau arahkan rujukan otomatis ke bagian yang menjelaskan penerapan XP. Jelaskan deployment sebagai rencana terpisah bila belum dilaksanakan. Project/b2-bab2.tex:130, Project/b4-bab4.tex:73, Project/b4-rancangan.tex:230, dan Project/a8-lampiran.tex:81–85.

### M2. Dasar kebutuhan lokal belum dapat ditelusuri dari BAB I ke BAB III

BAB I menyatakan bahwa analisis dokumen menjadi dasar perumusan kebutuhan. BAB III menyebut “observasi dan studi literatur”, lalu menempatkan persebaran ketentuan, penelusuran manual, dan perbedaan istilah dalam fishbone. Bagian tersebut belum mengaitkan tiap faktor dengan sumber, edisi, halaman, atau contoh pertanyaan yang dapat diperiksa. Studi Pounce dan Marcel memberi konteks studi terdahulu. Untuk penerapan pada Teknik Informatika Unpas, pembaca tetap memerlukan contoh dari dokumen yang dianalisis. Judul dan kotak akibat pada Gambar 3.1 juga dapat terbaca sebagai temuan tentang pengalaman mahasiswa, sementara uraian pengantar menggunakan bahasa kemungkinan. Project/b1-bab1.tex:11–15, :21, :24, dan Project/b3-bab3.tex:82, :105, :140–141, :199–201.

Tambahkan contoh ringkas berdasarkan dokumen yang benar-benar diperiksa. Sebutkan identitas dan edisi sumber, lokasi ketentuan, contoh pertanyaan, serta alasan jawabannya memerlukan penelusuran. Satu contoh dapat menunjukkan syarat yang tersebar antara tabel dan paragraf, bila memang ditemukan. Jika observasi dilakukan, jelaskan objek, cara, waktu, dan catatan yang mendasari faktor. Jika dasar yang tersedia berupa analisis dokumen dan literatur, seragamkan istilahnya dan nyatakan fishbone sebagai pemetaan risiko penelusuran. Tandai pertanyaan buatan sebagai skenario. Rujuk contoh yang sama pada kedua bab agar konteks lokal mengarah langsung ke kebutuhan BAB IV.

### M3. Panah umpan balik perlu membedakan pengembangan dari evaluasi akhir

Gambar 1.1 memperlihatkan panah dari satu kotak “Pengujian fungsional dan evaluasi kualitas” kembali ke pembangunan. BAB I sudah meminta pemisahan data pengembangan dari set evaluasi akhir. BAB IV juga menyatakan bahwa data akhir tidak digunakan untuk memilih instruksi atau parameter pada pelaksanaan yang sama. Diagram belum menunjukkan dari pengujian mana umpan balik berasal, sehingga tahap penilaian akhir dapat terbaca sebagai bagian dari penyetelan sistem. Project/figures/alur-bab1.tex:7–15, Project/b1-bab1.tex:73–75, dan Project/b4-rancangan.tex:198–204.

Beri label pada panah balik, misalnya “uji pengembangan”, dan tunjukkan evaluasi akhir setelah konfigurasi serta set penilaian ditetapkan. Gunakan pemisahan yang sama dalam Tabel 3.1. Jika pertanyaan set akhir kemudian dipakai untuk memperbaiki sistem, catat penggunaan ulang serta status hasil sesuai prosedur yang sudah disiapkan pada BAB V. Project/b5-evaluasi.tex:13.

## Komentar minor

- **Kolom literatur pada Tabel 3.1.** Tahap pertama berisi unsur laporan dan lima tahap berikutnya kosong. Isi dengan acuan yang memang dipakai, atau ubah menjadi kolom keluaran atau rujukan bab bila itu kegunaan yang diinginkan. Tambahkan rujukan Tabel 3.1 pada pengantar 3.1. Project/b3-bab3.tex:11, :66–80, :83–95.
- **Diagram tahap dan naskah.** “Menentukan Lingkup Tugas Akhir” muncul dua kali dan hanya dua kotak pertama terhubung panah. Pada penulisan ulang, gunakan daftar kegiatan atau tampilkan alur sesuai urutan yang benar. Benahi “Metodelogi”, “Kontruksi”, dan “Langkah - langkah”. Project/b3-bab3.tex:40, :78–79, :92.
- **Pengelola dan sumber.** Frasa “Pengelola basis pengetahuan menyiapkan dokumen yang dapat diakses melalui chatbot” dapat menyiratkan bahwa mahasiswa dapat membuka berkas asal dari chatbot. Jelaskan apakah sistem menyajikan informasi, petikan, dan rujukan, serta bagaimana berkas asli tersedia bila diperlukan. Project/b1-bab1.tex:51–53 dan Project/b4-bab4.tex:41–43.
- **Cakupan uji bukti parsial.** Lingkup pada 1.4 menyebut bukti tidak tersedia, sementara metode pada 1.5 memakai “bukti yang tidak memadai” dan BAB IV membedakan bukti lengkap, parsial, serta kosong. Gunakan rumusan konsisten agar posisi kasus parsial jelas. Project/b1-bab1.tex:55 dan :75, Project/b4-rancangan.tex:232.
- **Pemenggalan Tabel 3.3.** Satu dari tiga baris berada sendirian pada halaman 3-7 di bawah kepala kolom tanpa label lanjutan. Setelah Subbab 3.1 dirapikan, periksa apakah ketiga kategori dapat dibaca pada satu halaman. Project/b3-bab3.tex:292–305.

## Catatan per baris

| Berkas | Baris | Bagian yang ditinjau | Tindakan | Tingkat |
| --- | ---: | --- | --- | --- |
| Project/b1-bab1.tex | 15 | “dirumuskan melalui analisis struktur dokumen” | Tambahkan contoh dokumen lokal dengan lokasi ketentuan. | Mayor |
| Project/b1-bab1.tex | 51 | “dokumen yang dapat diakses melalui chatbot” | Nyatakan keluaran dan cara mengakses sumber asal. | Minor |
| Project/b1-bab1.tex | 55 | “bukti yang tidak tersedia” | Nyatakan posisi kasus bukti parsial dalam kelompok evaluasi. | Minor |
| Project/b2-bab2.tex | 130 | “dibahas pada Subbab 3.1.1” | Sediakan bagian penerapan XP atau ubah tujuan rujukan. | Mayor |
| Project/b3-bab3.tex | 68 | “Literatur dan Referensi” | Isi dengan acuan yang relevan atau sesuaikan judul kolom. | Minor |
| Project/b3-bab3.tex | 79 | “Menentukan Lingkup Tugas Akhir” | Hapus duplikasi saat diagram disusun ulang. | Minor |
| Project/b3-bab3.tex | 82 | “observasi dan studi literatur” | Jelaskan bukti observasi atau samakan dengan metode analisis yang digunakan. | Mayor |
| Project/b3-bab3.tex | 85 | “pengkodean rest api menggunakan golang” | Selaraskan tahapan, teknologi, dan bentuk pengujian dengan BAB I dan V. | Mayor |
| Project/b3-bab3.tex | 92 | “Melakukan Deployment” | Beri status yang sesuai dengan bukti pelaksanaan. | Mayor |
| Project/b3-bab3.tex | 199 | “pedoman, kurikulum, dan petunjuk teknis” | Cantumkan contoh dan lokasi sumber yang mendukung penetapan faktor. | Mayor |
| Project/b3-bab3.tex | 292 | “Analisis solusi masalah pelayanan informasi akademik” | Periksa kembali pemenggalan tabel. | Minor |
| Project/figures/alur-bab1.tex | 15 | Panah dari pengujian dan evaluasi ke pembangunan. | Bedakan umpan balik pengembangan dan evaluasi akhir. | Mayor |

## Penilaian pengembangan

| Dimensi | Nilai / 5 | Dasar |
| --- | ---: | --- |
| Pertanyaan dan lingkup | 4 | Rumusan masalah, sasaran, dan batas evaluasi cukup spesifik. Project/b1-bab1.tex:32–56. |
| Landasan konsep dan kontribusi | 3 | Penelitian terdahulu mendasari pilihan teknis. Penerapannya pada konteks lokal masih membutuhkan contoh yang dapat diperiksa. Project/b1-bab1.tex:11–21. |
| Kesesuaian metode dan rancangan | 2 | BAB I sudah menguraikan alur penelitian, tetapi Tabel 3.1 masih menampilkan teknologi dan kegiatan yang berbeda serta tidak memetakan evaluasi inti. Project/b1-bab1.tex:71–76 dan Project/b3-bab3.tex:82–95. |
| Analisis, klaim, dan ketidakpastian | 3 | Solusi dinyatakan sebagai usulan. Status beberapa faktor sebagai risiko atau hasil pengamatan perlu diperjelas. Project/b3-bab3.tex:105, :199–201, dan :303–310. |
| Transparansi dan keterulangan | 3 | BAB I dan IV sudah meminta pemisahan data serta pencatatan konfigurasi. BAB III belum menunjukkan artefak atau acuan pada tiap tahap. Project/b1-bab1.tex:73–75 dan Project/b3-bab3.tex:68–95. |

Nilai digunakan untuk memandu revisi kedua bab. Pedoman studi klinis dan tinjauan sistematis tidak diterapkan karena objeknya adalah pengembangan serta evaluasi teknis prototipe perangkat lunak.

## Batas telaah

Peninjauan memakai sumber LaTeX, PDF hasil build yang tersedia, catatan sumber lokal untuk Pounce dan Marcel, serta bagian terkait BAB II, IV, dan V. Catatan observasi pengguna dan inventaris korpus akhir belum tersedia untuk pemeriksaan faktor lokal. Bukti evaluasi RAG belum dinilai pada telaah ini.
