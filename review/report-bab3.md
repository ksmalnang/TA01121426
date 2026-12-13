# Review Bab III — Skema Penelitian

Tanggal: 29 November 2026, Asia/Jakarta. Dokumen utama: `Project/laporan.tex`.

Lingkup: seluruh `Project/b3-bab3.tex`, Subbab 3.1–3.2.2, dengan pemeriksaan silang pada tujuan dan tahapan Bab I, uraian XP pada Bab II, rancangan evaluasi Bab IV, serta lingkungan implementasi Bab V. Ini merupakan draf umpan balik pengembangan atas naskah penulis sendiri, sesuai permintaan langsung pengguna. Naskah tidak diedit.

Status kompilasi: build baru melalui `oleafly-cli.exe build ... --json` berhasil, `ok: true`, `build.ok: true`, dan `errors: []`. Salinan hasil pemeriksaan ditempatkan di direktori sementara tanpa menimpa `Project/laporan.pdf`. PDF berjumlah 106 halaman; seluruh Bab III diperiksa melalui ekstraksi teks dan render halaman PDF 41–47, bernomor cetak 27–33. Tidak ditemukan penanda `??` pada rentang tersebut. Dua peringatan `Overfull \hbox` pada diagram Bab III dijelaskan pada m4.

## Ringkasan

Bab III memetakan tahapan penelitian serta hubungan masalah penelusuran informasi akademik dengan solusi PASsistant. Subbab 3.2 sudah mempunyai alur yang jelas: tiga kelompok faktor dianalisis, kemudian diterjemahkan menjadi basis pengetahuan, pencarian bukti, jawaban bersumber, dan dukungan konteks percakapan. Namun, Subbab 3.1 belum mengikuti penelitian yang dijelaskan pada bab lain: tabel masih menyebut Go, belum menjabarkan siklus XP, dan belum memetakan penyiapan data serta evaluasi kualitas RAG. Dasar penetapan faktor sebab-akibat juga perlu diperlihatkan agar pembaca dapat membedakan karakteristik dokumen, dugaan risiko teknis, dan temuan penggunaan yang benar-benar diamati. Prioritas revisi ialah menyelaraskan tabel tahapan dan memperjelas dasar analisis; kerangka tiga faktor pada Subbab 3.2 dapat dipertahankan.

## Kekuatan

- **Pemetaan masalah ke solusi konsisten.** Tiga faktor pada `Project/b3-bab3.tex:101` dan `:191`–`:193` kembali digunakan pada `:201` dan `:293`–`:295`. Pembaca dapat mengikuti alasan pengolahan dokumen, bantuan penelusuran, dan pengelolaan konteks percakapan.
- **Keterlacakan sumber menjadi bagian solusi.** `Project/b3-bab3.tex:294` menyebut dokumen dan halaman yang tersedia sebagai dasar pemeriksaan jawaban, sesuai sasaran Bab I.
- **Solusi dinyatakan sebagai rancangan.** `Project/b3-bab3.tex:201`, `:203`, dan `:300` menggunakan bahasa usulan serta mengakui keadaan informasi tidak tersedia. Bagian ini tidak mengklaim peningkatan pelayanan yang sudah terukur.
- **Visual dan tabel pendukung tampil.** Kedua fishbone dan dua tabel analisis dapat dibaca pada PDF. Rujukan otomatis ke gambar, tabel analisis, dan Subbab 3.2.1 terisi.

## Komentar mayor

### M1. Metode pada tabel tahapan bertentangan dengan implementasi PASsistant

- **Lokasi.** `Project/b3-bab3.tex:79`, Tahap 3; pembanding `Project/b5-bab5.tex:13` dan `:57`.
- **Observasi.** Hasil tahap menyebut “pengkodean rest api menggunakan golang, dan pengujian dengan metode balck box”. Bab V menyatakan aplikasi dikembangkan menggunakan Python dan memuat FastAPI sebagai penyedia antarmuka. Diagram pada baris `:80` sendiri hanya berisi identifikasi aktor dan kebutuhan, sehingga uraian hasil juga melampaui kegiatan yang diperlihatkan.
- **Mengapa penting.** Ini menimbulkan dua versi tentang pekerjaan yang dilakukan: pembaca tidak dapat mengetahui apakah Go merupakan bagian sistem, rencana yang dibatalkan, atau isi tabel yang belum diperbarui. Pengujian fungsional saja juga belum mewakili evaluasi kualitas jawaban yang menjadi tujuan penelitian.
- **Tindakan yang disarankan.** Sesuaikan kegiatan dan hasil tahap dengan pekerjaan PASsistant yang benar-benar dilakukan. Tempatkan implementasi pada tahap pembangunan yang sesuai, gunakan Python bila teknologi perlu disebut di sini, dan bedakan pengujian perangkat lunak dari evaluasi konteks, jawaban, serta sitasi. Perubahan ini perlu mencakup isi tabel dan diagramnya, bukan hanya mengganti kata “golang”.

### M2. Skema belum memetakan alur penelitian dan aktivitas XP yang dijanjikan

- **Lokasi.** `Project/b3-bab3.tex:72`–`:89`, terutama `:76`, `:79`, `:85`, dan `:86`; pembanding `Project/b1-bab1.tex:58`, `:71`–`:74`, `Project/b2-bab2.tex:99`, serta `Project/b4-rancangan.tex:187`–`:195` dan `:252`–`:278`.
- **Observasi.** Enam tahap mengikuti nama bab, dari Pendahuluan sampai Kesimpulan. Kolom “Hasil” masih banyak menjelaskan kegiatan umum, misalnya “mengetahui kebutuhan” dan “membuat perangkat lunak”. Penyiapan korpus dan metadata, penyusunan pertanyaan/jawaban rujukan, pemisahan data pengembangan dan evaluasi akhir, serta penilaian kualitas RAG belum tampak sebagai kegiatan dan keluaran. Diagram juga belum memperlihatkan umpan balik pengujian. Bab II mengarahkan pembaca ke “Subbab 3.1.1” untuk penerapan XP, sedangkan Bab III langsung berpindah dari 3.1 ke 3.2.
- **Mengapa penting.** Skema belum menghubungkan tujuan penelitian dengan bukti yang akan dipakai untuk menilai ketercapaiannya. Pembaca memperoleh urutan penyusunan laporan, tetapi belum memperoleh gambaran utuh proses penelitian. Ketidakhadiran 3.1.1 juga meninggalkan janji penjelasan metode yang tidak terpenuhi.
- **Tindakan yang disarankan.** Susun kembali tahapan berdasarkan pekerjaan dan artefaknya: analisis dokumen/literatur; penyiapan sumber dan data uji; pembangunan perangkat lunak; pengujian dan evaluasi; serta penarikan kesimpulan. Tunjukkan hubungan *planning–design–coding–testing* dan umpan balik perbaikan pada tahap pembangunan sesuai pelaksanaan sebenarnya. Jelaskan ringkas atau beri rujukan ke Bab IV untuk pemeriksaan metadata, konteks, jawaban, sitasi, pertanyaan lanjutan, serta bukti lengkap/parsial/kosong. Nyatakan hasil tahap sebagai artefak yang dapat diperiksa, seperti daftar kebutuhan, inventaris sumber, data uji, aplikasi, dan rekaman evaluasi. Tambahkan bagian penerapan XP yang memang diperlukan atau perbaiki tujuan rujukan Bab II dengan label otomatis. Tidak perlu memindahkan seluruh rincian teknis Bab IV ke Bab III atau mengarang jumlah iterasi yang belum tercatat.

### M3. Dasar analisis sebab-akibat dan penyebutan observasi belum dapat ditelusuri

- **Lokasi.** `Project/b3-bab3.tex:76`, `:99`–`:101`, dan `:191`–`:193`; pembanding `Project/b1-bab1.tex:13`, `:19`, dan `:54`.
- **Observasi.** Tahap 2 menyebut kebutuhan diperoleh melalui “observasi dan studi literatur”. Bagian sebab-akibat selanjutnya mengelompokkan persebaran ketentuan, penelusuran manual, perbedaan istilah, dan konteks pertanyaan. Belum ada dokumen/edisi/halaman contoh, catatan analisis, atau penjelasan tentang observasi apa yang mendasarinya. Bahasa “dapat” pada analisis sudah membatasi kepastian, tetapi status setiap faktor belum dijelaskan.
- **Mengapa penting.** Tanpa dasar tersebut, pembaca dapat mengira diagram merupakan hasil observasi kesulitan mahasiswa. Bab I justru menetapkan analisis dokumen dan evaluasi teknis sebagai dasar penelitian, serta mengecualikan pengukuran dampak pelayanan. Keberadaan paragraf dan tabel sendiri juga belum menunjukkan kegagalan penelusuran; perlu dijelaskan kondisi yang menimbulkan risiko, misalnya syarat dan pengecualian berada di bagian berbeda.
- **Tindakan yang disarankan.** Nyatakan sumber analisis secara eksplisit. Untuk setiap faktor, berikan contoh dari dokumen yang benar-benar dipilih: identitas/edisi, lokasi ketentuan, kebutuhan menggabungkan bukti, atau contoh pertanyaan yang menunjukkan perbedaan istilah. Tandai contoh pertanyaan buatan sebagai skenario analitis, bukan rekaman pertanyaan mahasiswa. Jika observasi memang dilakukan, jelaskan objek, cara, dan catatannya sesuai pelaksanaan; jika tidak, selaraskan tahap 2 dengan analisis dokumen dan studi literatur. Sajikan fishbone sebagai pemetaan dugaan risiko teknis sampai ada bukti empiris yang mendukung hubungan kausal. Revisi ini dapat dilakukan dalam lingkup penelitian sekarang tanpa menambahkan survei pengguna.

## Komentar minor

### m1. Kolom literatur dan referensi belum menjalankan fungsinya

- **Lokasi.** `Project/b3-bab3.tex:67`, `:74`, `:77`, `:80`, `:83`, `:86`, dan `:89`.
- **Observasi.** Kolom pertama yang terisi memuat “Latar belakang”, “Identifikasi masalah”, “Tujuan TA”, dan “Lingkup TA”; lima tahap berikutnya kosong. Isi tersebut merupakan komponen laporan, sehingga judul kolom tidak sesuai dengan datanya.
- **Tindakan yang disarankan.** Isi dengan sumber atau rujukan bagian yang benar-benar mendasari tiap tahap, misalnya landasan RAG, pengembangan XP, dan evaluasi yang sudah tersedia dalam bibliografi. Jika yang hendak dicatat adalah artefak atau bagian laporan, ubah judul kolom agar sesuai dan isi secara konsisten. Tidak setiap baris harus dipaksakan mempunyai sitasi ilmiah.

### m2. Tabel tahapan tidak mempunyai judul dan identitas rujukan

- **Lokasi.** `Project/b3-bab3.tex:65`–`:71`; PDF 41–44 dan daftar tabel pada PDF 14.
- **Observasi.** Tabel empat halaman langsung dimulai dengan kepala kolom, tanpa `\caption` dan `\label`. Daftar tabel kemudian dimulai dari Tabel 3.2 untuk Bab III; nomor 3.1 tidak mempunyai entri berjudul. Kepala kolom sudah berulang pada setiap halaman.
- **Tindakan yang disarankan.** Tambahkan judul bernomor, label, dan kalimat pengantar yang merujuk tabel. Beri penanda kelanjutan agar pembaca yang membuka halaman kedua hingga keempat langsung mengetahui identitasnya. Gunakan nomor keluaran LaTeX sebagai acuan; nama label seperti `tab-3.3` tidak harus sama dengan nomor tampil.

### m3. Diagram tahapan mengandung duplikasi dan hubungan proses yang tidak jelas

- **Lokasi.** `Project/b3-bab3.tex:40`, `:73`, `:77`, `:80`, `:83`, `:86`, dan `:89`; PDF 41–44.
- **Observasi.** “Menentukan Lingkup Tugas Akhir” muncul dua kali pada Tahap 1. Panah antarproses hanya menghubungkan dua kotak pertama tahap tersebut; kotak lain dan semua tahap berikutnya tampil tanpa hubungan antarproses. Konektor bernomor hanya menghubungkan kelompok besar. Ejaan yang perlu diperbaiki mencakup “Metodelogi” pada `:73`, “balck box” pada `:79`, dan “Kontruksi” pada `:86`.
- **Tindakan yang disarankan.** Hapus duplikasi dan tentukan apakah kotak menyatakan daftar kegiatan atau alur berurutan. Jika berupa alur, gambar hubungan dan umpan balik yang sesuai; jika berupa daftar, gunakan tampilan daftar yang tidak menyiratkan urutan proses. Seragamkan kapitalisasi dan gunakan “metodologi”, “black box”, serta “konstruksi”. Ringkas uraian umum tahap pertama agar ruang tabel sebanding dengan informasi yang diberikan.

### m4. Kedua fishbone melewati batas lebar teks

- **Lokasi.** `Project/b3-bab3.tex:107`–`:168` dan `:209`–`:270`; PDF 45–46, nomor cetak 31–32.
- **Observasi.** Log build baru melaporkan `Overfull \hbox (25.47823pt too wide)` pada baris `:168` dan `:270`. Pemeriksaan visual mengonfirmasi kotak akibat/hasil melewati batas kanan teks. Tulisan tetap terlihat dan tidak terpotong oleh tepi kertas.
- **Tindakan yang disarankan.** Tata ulang rentang koordinat dan jarak cabang agar lebar keseluruhan berada dalam `\linewidth`. Bila memakai penskalaan, periksa kembali ukuran huruf pada halaman penuh. Pertahankan keterbacaan teks yang sudah cukup baik pada kedua diagram.

## Catatan per baris

Tabel diurutkan menurut berkas dan nomor baris. `major` menandai substansi metode atau dasar bukti; `minor` menandai ketepatan penyajian; `note` menandai bagian yang sudah membantu pembaca.

| Berkas | Baris | Petikan | Isu atau catatan | Saran | Keparahan |
| --- | ---: | --- | --- | --- | --- |
| `Project/b3-bab3.tex` | 40 | `(p1.south)--(p2.north)` | Hubungan hanya dua kotak pertama; alur kegiatan lain tidak jelas. | Nyatakan daftar atau lengkapi hubungan proses. | minor |
| `Project/b3-bab3.tex` | 65 | `\begin{longtable}` | Tabel tahapan tanpa caption dan label. | Tambahkan identitas serta kepala lanjutan tabel. | minor |
| `Project/b3-bab3.tex` | 67 | “Literatur dan referensi” | Judul tidak sesuai isi dan banyak sel kosong. | Selaraskan judul dan data kolom. | minor |
| `Project/b3-bab3.tex` | 72 | “Menentukan topik yang cocok” | Hasil tahap berupa uraian kegiatan umum. | Sebutkan artefak konkret dan hubungannya dengan tujuan. | major |
| `Project/b3-bab3.tex` | 73 | “Menentukan Lingkup Tugas Akhir” | Kegiatan muncul dua kali; ada “Metodelogi”. | Hapus duplikasi dan perbaiki ejaan. | minor |
| `Project/b3-bab3.tex` | 74 | “1. Latar belakang” | Komponen laporan ditempatkan sebagai literatur. | Gunakan rujukan yang sesuai atau ganti fungsi kolom. | minor |
| `Project/b3-bab3.tex` | 76 | “observasi dan studi literatur” | Kegiatan observasi tidak dijelaskan dasarnya. | Nyatakan sumber dan cara pengumpulan kebutuhan yang sebenarnya. | major |
| `Project/b3-bab3.tex` | 79 | “rest api menggunakan golang” | Bertentangan dengan Python/FastAPI pada Bab V. | Selaraskan isi tahap dengan aplikasi aktual. | major |
| `Project/b3-bab3.tex` | 80 | “identifikasi aktor” | Diagram tidak sesuai hasil yang menyebut desain, kode, dan uji. | Cocokkan kegiatan dan keluaran tahap. | major |
| `Project/b3-bab3.tex` | 85 | “membuat perangkat lunak” | Belum memetakan aktivitas XP dan keluaran evaluasi. | Jelaskan siklus pembangunan dan rujukan rancangan uji. | major |
| `Project/b3-bab3.tex` | 86 | “Melakukan Pengujian Sistem” | Penyiapan data serta evaluasi konteks/jawaban/sitasi tidak terlihat. | Tambahkan kegiatan evaluasi dan artefaknya dalam skema. | major |
| `Project/b3-bab3.tex` | 99 | “faktor-faktor yang dapat menyebabkan” | Dasar penetapan faktor belum dapat ditelusuri. | Nyatakan status analitis dan contoh bukti dokumen. | major |
| `Project/b3-bab3.tex` | 168 | `\end{tikzpicture}` | Fishbone pertama 25,47823 pt melebihi lebar teks. | Sesuaikan tata letak ke lebar teks. | minor |
| `Project/b3-bab3.tex` | 191 | “pedoman, kurikulum, dan petunjuk teknis” | Sumber masih disebut sebagai jenis dokumen. | Berikan identitas/edisi dan contoh lokasi ketentuan. | major |
| `Project/b3-bab3.tex` | 193 | “bahasa sehari-hari, singkatan” | Belum ada contoh atau asal penetapan risiko istilah. | Beri contoh analitis yang ditandai atau bukti penggunaan aktual. | major |
| `Project/b3-bab3.tex` | 201 | “disusun berdasarkan faktor penyebab” | Kelompok solusi mengikuti kelompok masalah secara konsisten. | Pertahankan pemetaan tiga faktor. | note |
| `Project/b3-bab3.tex` | 203 | “RAG digunakan untuk mengambil informasi” | Landasan teknis disertai kunci sitasi yang tersedia. | Pertahankan; audit dukungan sumber lengkap berada di luar review ini. | note |
| `Project/b3-bab3.tex` | 270 | `\end{tikzpicture}` | Fishbone kedua 25,47823 pt melebihi lebar teks. | Sesuaikan koordinat dan periksa ukuran huruf. | minor |
| `Project/b3-bab3.tex` | 294 | “rujukan dokumen dan halaman yang tersedia” | Keterlacakan menjadi bagian eksplisit solusi. | Pertahankan hubungan dengan kebutuhan dan pengujian Bab IV. | note |
| `Project/b3-bab3.tex` | 300 | “menjelaskan keterbatasan jawaban” | Klaim dibatasi pada perilaku yang dirancang. | Pertahankan dan hubungkan pemeriksaannya ke skema evaluasi. | note |

## Penilaian deskriptif

Skala ringkas lokal 1–5 digunakan hanya untuk membantu menentukan bagian naskah yang perlu diperbaiki: 1 berarti dukungan belum tersedia, 3 berarti sebagian didukung, dan 5 berarti dukungan serta penelusurannya lengkap. Ini bukan nilai akademik, penilaian penulis, atau ukuran tervalidasi. Aspek yang tidak sesuai fungsi bab tidak diberi angka.

| Dimensi | Skor | Dasar |
| --- | --- | --- |
| Pertanyaan dan lingkup | 3/5 | `:99` dan `:201` memberi arah masalah/solusi, tetapi tabel `:72`–`:89` belum mengikuti cakupan teknis Bab I. |
| Landasan literatur dan kontribusi | 3/5 | Prinsip RAG dirujuk pada `:203`; rujukan tahapan `:74`–`:89` belum lengkap. Bab ini tidak perlu mengulang kajian Bab II. |
| Kesesuaian metode dan rancangan | 2/5 | Go pada `:79`, ketiadaan pemetaan XP, serta data/evaluasi pada `:85`–`:89` menghambat pemahaman proses penelitian. |
| Analisis hasil dan ketidakpastian empiris | Tidak berlaku | Bab III menyajikan skema dan usulan. Hasil eksperimen tidak dinilai sebagai kewajiban bab ini; dasar penalaran sebab-akibat sudah dibahas pada M3. |
| Transparansi dan keterulangan | 2/5 | Sumber analisis `:76`, `:99`, dan `:191`–`:193` belum terlacak; artefak tiap tahap perlu diperjelas. |

Pola penilaian menunjukkan kebutuhan utama pada pelaporan metode dan dasar analisis. Tidak dihitung skor gabungan karena fungsi tiap aspek berbeda dan satu aspek tidak berlaku.

## Pedoman pelaporan

Bab ini merupakan skema pembangunan dan evaluasi teknis sistem informasi berbasis RAG. CONSORT, STROBE, PRISMA, dan ARRIVE tidak diterapkan karena jenis penelitiannya berbeda. Kriteria review mengikuti kesesuaian tujuan, kegiatan, artefak, evaluasi, dan batas klaim yang dinyatakan naskah.

## Batas pemeriksaan

- Review mencakup seluruh Bab III. Bab lain dipakai untuk memeriksa konsistensi; tidak dilakukan review ulang seluruh naskah.
- Tidak dijalankan aplikasi, eksperimen RAG, atau pengumpulan data pengguna. Kompilasi dokumen yang berhasil tidak membuktikan kebenaran sistem atau efektivitas pelayanan.
- Bibliografi diperiksa untuk keberadaan kunci `ref-4` yang dipakai Bab III. Isi lengkap artikel Lewis dan dokumen akademik sumber tidak diaudit pada review ini; tidak ada klaim verifikasi sitasi menyeluruh.
- Tidak ada dokumen institusi yang menetapkan format wajib Bab III dalam bahan yang ditelaah. Saran susunan dan format merupakan pertimbangan keterbacaan serta konsistensi internal.
- Indeks Oleafly digunakan untuk pemetaan. Peringatan indeks global tidak otomatis diperlakukan sebagai kesalahan Bab III; rujukan bab ini diperiksa pada keluaran PDF. `update_todos` dan `show_location` tidak tersedia, sehingga lokasi temuan disajikan sebagai berkas dan nomor baris.
- Hanya laporan ini yang ditambahkan. Berkas sumber naskah dan PDF pada `Project/` tidak diedit atau ditimpa.
