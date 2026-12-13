# Review Bab IV - Analisis dan Perancangan

> Catatan cakupan terbaru: rekomendasi tentang fitur lampiran percakapan dan rekam sintetis tidak lagi menjadi kebutuhan aktif setelah kedua fitur tersebut dihapus dari kode. Lihat [penyesuaian cakupan Bab IV](penyesuaian-cakupan-bab4.md). Isi review berikut merekam kondisi naskah sebelum revisi.

Tanggal: 28 November 2026. Objek utama: seluruh `Project/b4-bab4.tex` (238 baris), tiga gambar yang disertakan, serta halaman PDF 44-52 (halaman cetak 32-40). Pemeriksaan silang menggunakan tujuan dan lingkup Bab I, landasan konsep dan rujukan internal Bab II, skema penelitian Bab III, dan struktur Bab V. Ini adalah draf umpan balik pengembangan untuk naskah pengguna, bukan penilaian kelulusan atau keputusan publikasi. Laporan Bab I yang sudah ada di `review/report.md` dipertahankan.

**Status kompilasi dan tampilan:** percobaan baru melalui compiler Codex berakhir dengan `Compilation timed out`, sehingga keberhasilan percobaan itu tidak terverifikasi. Namun, catatan build Oleafly yang tersedia di `.oleafly/build/oleafly-build.json` menyatakan `ok: true` dan `errors: []`. Hash SHA-256 `Project/laporan.pdf` sama dengan PDF keluaran build tersebut. Isi Bab IV pada PDF sesuai dengan bagian sumber yang diperiksa; ketiga diagram tampil. Tidak ada dasar untuk menyatakan gambar hilang atau Bab IV gagal dikompilasi. Pemeriksaan visual menemukan tulisan sequence diagram terlalu kecil pada ukuran halaman saat ini.

## Ringkasan

Bab IV menetapkan dua aktor, delapan kebutuhan fungsional, lima kebutuhan nonfungsional, serta tiga use case untuk PASsistant. Pemisahan layanan dokumen publik, lampiran percakapan, dan demonstrasi rekam sintetis sudah jelas. Skenario tanya jawab juga memperhatikan bukti parsial dan pergantian topik. Kekurangan utamanya adalah rancangan teknis inti belum dituliskan, sebagian kebutuhan belum memiliki alur interaksi, dan rencana pengujian belum cukup operasional untuk menentukan ketercapaian kebutuhan. Prioritas revisi sebaiknya dimulai dari tiga celah tersebut sebelum pemolesan bahasa.

## Kekuatan

- **Batas layanan jelas.** `Project/b4-bab4.tex:14` membatasi rekam mahasiswa pada data sintetis serta mengecualikan keputusan akademik resmi dan perubahan data institusi. Ini konsisten dengan lingkup pada `Project/b1-bab1.tex:52` dan `:53`.
- **Kebutuhan berorientasi keluaran.** `Project/b4-bab4.tex:61` sampai `:68` memasangkan kemampuan sistem dengan keluaran yang diharapkan. Bentuk ini memudahkan penurunan kasus penerimaan.
- **Kecukupan bukti diperhatikan.** `Project/b4-bab4.tex:66` dan `:169` membedakan bagian pertanyaan yang didukung sumber dari informasi yang belum dapat dipastikan. Contoh durasi dan biaya cuti membuat perilakunya mudah dipahami tanpa mengklaim ketentuan akademik tertentu.
- **Keterulangan dan pengukuran waktu mulai dirumuskan.** `Project/b4-bab4.tex:97` dan `:98` meminta pencatatan konfigurasi, keluaran per pertanyaan, waktu awal keluaran, serta waktu keseluruhan. Pemisahan kondisi penggunaan hasil tersimpan juga membantu interpretasi kinerja.

## Komentar mayor

### M1. Rancangan inti RAG belum tersedia, sementara naskah merujuk bagian yang belum ada

- **Lokasi:** `Project/b4-bab4.tex:8`, `:104`, dan `:238`; pemeriksaan silang `Project/b1-bab1.tex:85`, `Project/b2-bab2.tex:80`, `:114`, `:123`, `:164`, dan `:173`.
- **Observasi:** Bab IV hanya memiliki Subbab 4.1 dan 4.2. Kalimat terakhir menyatakan bahwa detail pengindeksan dan answer generation dibahas pada “Subbab 4.8 dan 4.10”, tetapi kedua bagian itu belum ada. Bab II juga mengarahkan pembaca ke rancangan alur, graf, pencarian, dan evaluasi pada bagian Bab IV yang belum tersedia. Gambar 4.2 memperlihatkan permintaan, pencarian ke Qdrant, dan pengembalian jawaban; keputusan internal yang menghubungkan bukti dengan jawaban belum dijelaskan pada bagian lain bab.
- **Mengapa penting:** kebutuhan menjelaskan perilaku yang diinginkan, tetapi belum cukup untuk memperlihatkan bagaimana rancangan memenuhi tujuan keterlacakan, konteks percakapan, dan dukungan bukti. Pembaca belum dapat memeriksa hubungan antara teori pada Bab II dengan pilihan rancangan PASsistant.
- **Tindakan:** tambahkan rancangan yang memang digunakan: hubungan komponen; struktur dokumen, potongan, identitas/edisi sumber, lokasi halaman, dan sesi; alur ekstraksi/OCR serta pemotongan; pencarian dan pemilihan konteks; pembentukan jawaban bersitasi; serta penanganan bukti tidak cukup. Terangkan keputusan dan parameter yang menentukan perilaku, dengan alasan secukupnya. Tidak perlu menambahkan komponen yang tidak digunakan. Setelah susunannya tetap, perbarui rujukan internal menggunakan label dan `\ref`, termasuk rujukan dari Bab II.

### M2. Cakupan kebutuhan belum tersambung lengkap ke use case dan skenario

- **Lokasi:** `Project/b4-bab4.tex:64`, `:65`, `:67`, `:68`, `:141` sampai `:143`, dan `:214` sampai `:215`; gambar yang disisipkan pada `:116`, `:228`, dan `:234`.
- **Observasi:** KF-04 dan KF-05 tidak muncul dalam pemetaan use case. KF-08 dicantumkan pada UC-03, tetapi alurnya hanya menjelaskan unggah/pengindeksan dan pembaruan daftar setelah unggah; pemrosesan ulang serta penghapusan sumber belum dijelaskan. KF-07 dipetakan ke UC-01, tetapi keluaran bertahap, pembatalan, dan status terminal belum mempunyai alur yang dapat diperiksa.
- **Mengapa penting:** pemetaan saat ini belum menunjukkan bahwa seluruh fungsi yang dinyatakan wajib telah dirancang. Mengunggah berkas dan menghapus sumber memerlukan pemicu serta kondisi akhir yang berbeda. Pencantuman kode kebutuhan saja belum membuktikan cakupannya.
- **Tindakan:** lengkapi skenario atau subalur untuk kebutuhan yang belum tercakup, lalu petakan ke kasus uji. Fungsi pendukung dapat tetap menjadi subalur; tidak semuanya harus menjadi use case baru. Bila suatu fitur memang ditunda atau dikeluarkan, selaraskan daftar kebutuhan dan lingkupnya secara eksplisit.

| Kebutuhan | Cakupan yang terlihat | Pelengkap yang diperlukan |
| --- | --- | --- |
| KF-01 | UC-03 dan skenario unggah | Pertahankan; perjelas status gagal setelah berkas lolos validasi. |
| KF-02 | UC-01 dan UC-02 | Hubungkan dengan rancangan pencarian dan generasi pada M1. |
| KF-03 | UC-02 dan bagian `opt` Gambar 4.2 | Tetapkan perilaku ketika rujukan ambigu, sesi tidak tersedia, atau topik berubah. |
| KF-04 | Belum dipetakan | Tambahkan alur lampiran dan pemeriksaan bahwa isinya tidak masuk indeks bersama. |
| KF-05 | Belum dipetakan | Tambahkan alur demonstrasi rekam sintetis, termasuk data yang tidak tersedia. |
| KF-06 | Alternatif UC-01/UC-02 | Pertahankan pemisahan jawaban parsial dan bukti kosong; tentukan hasil yang dapat diperiksa. |
| KF-07 | Kode kebutuhan tercantum pada UC-01 | Jelaskan kanal, keluaran bertahap, pembatalan, serta status selesai/gagal/dibatalkan. |
| KF-08 | Kode kebutuhan tercantum pada UC-03 | Tambahkan peninjauan daftar, pemrosesan ulang, dan penghapusan beserta dampaknya pada hasil pencarian. |

### M3. Rencana pengujian dan kriteria penerimaan belum operasional

- **Lokasi:** `Project/b4-bab4.tex:44`, `:75`, `:96` sampai `:102`, dan `:220`; pemeriksaan silang `Project/b1-bab1.tex:40`, `:72`, `:74`, serta `Project/b2-bab2.tex:80` dan `:173`.
- **Observasi:** tabel kebutuhan disebut menjadi dasar “kriteria penerimaan”, tetapi belum ada pemetaan ke kasus uji dengan masukan, keadaan awal, hasil rujukan, dan aturan lulus. Baris 102 mengakui target waktu respons belum ditetapkan. Batas berkas, pembatasan permintaan, dan kemampuan tiap kanal juga belum dinyatakan konkret. Penilaian kualitas konteks, jawaban, dan sitasi yang dijanjikan di Bab I/II belum memiliki protokol pada Bab IV.
- **Mengapa penting:** pencatatan waktu menunjukkan hasil pengukuran, tetapi belum menentukan apakah kebutuhan kinerja terpenuhi. Begitu pula, keberadaan jawaban dan penanda sitasi belum menunjukkan bahwa jawaban mencakup aspek yang benar dan sitasinya mendukung klaim. Penilai berbeda dapat memberi keputusan berbeda bila kriterianya tidak ditentukan.
- **Tindakan:** tambahkan tabel kebutuhan-ke-kasus-uji yang memuat kondisi awal, masukan, keluaran yang diharapkan, sumber bukti, dan aturan penilaian. Untuk evaluasi kualitas, nyatakan pemilihan dokumen/edisi, penyusunan pertanyaan dan jawaban rujukan beserta rentang bukti, pemisahan data pengembangan dari evaluasi akhir, konfigurasi yang dikendalikan, metrik yang dipakai, serta pemeriksaan sitasi. Bedakan pengujian utama dokumen publik dari pertanyaan lanjutan, bukti tidak cukup, lampiran, dan data sintetis sebagaimana lingkup Bab I. Tetapkan kondisi pengukuran waktu dan, bila hendak menyimpulkan lulus kinerja, ambang yang beralasan sebelum evaluasi akhir. Jika waktu hanya diprofilkan, jelaskan tujuan deskriptif tersebut. Jangan mengisi ambang atau hasil dengan angka perkiraan yang belum diukur/disepakati.

## Komentar minor

### m1. Tulisan sequence diagram terlalu kecil pada ukuran cetak

- **Lokasi:** `Project/b4-bab4.tex:228` dan `:234`, Gambar 4.2 dan 4.3 pada halaman cetak 39-40.
- **Observasi:** ketiga gambar tampil, tetapi label pesan pada kedua sequence diagram jauh lebih kecil daripada teks naskah. Pembaca perlu memperbesar halaman untuk membaca detailnya.
- **Mengapa penting:** diagram memuat urutan pesan yang seharusnya membantu memeriksa rancangan.
- **Tindakan:** perbesar font pada sumber diagram dan kurangi ruang kosong antarelemen, atau pecah alur percakapan awal dan lanjutan menjadi gambar terpisah. Periksa kembali pada ukuran halaman cetak. Konsistensi jalur berkas gambar dapat dirapikan kemudian; jalur saat ini terbukti berhasil pada PDF yang diperiksa.

### m2. Ambiguitas rujukan dan kekurangan bukti perlu dibedakan dalam UC-02

- **Lokasi:** `Project/b4-bab4.tex:192`; pembanding `Project/b2-bab2.tex:64`.
- **Observasi:** “rujukan tetap ambigu atau bukti tidak tersedia” diberi keluaran umum berupa penjelasan keterbatasan. Keduanya merupakan keadaan berbeda: pada keadaan pertama, sistem belum mengetahui pertanyaan yang dimaksud; pada keadaan kedua, pertanyaannya sudah jelas tetapi sumber tidak mencukupi.
- **Mengapa penting:** klarifikasi dapat menyelesaikan ambiguitas tanpa mengakhiri alur sebagai kegagalan bukti.
- **Tindakan:** jelaskan kapan sistem meminta klarifikasi, misalnya semester awal yang dimaksud, dan kapan memberikan jawaban parsial atau respons bukti tidak tersedia. Selaraskan dengan skenario penerimaan.

### m3. Diagram unggah belum menunjukkan kegagalan setelah validasi

- **Lokasi:** `Project/b4-bab4.tex:95`, `:215`, dan gambar yang disisipkan pada `:234`.
- **Observasi:** Gambar 4.3 membedakan berkas valid dan tidak valid. Kegagalan OCR/pengindeksan setelah validasi serta kelanjutan pemrosesan berkas lain yang dinyatakan pada skenario UC-03 belum tampak.
- **Mengapa penting:** berkas valid belum tentu berhasil diolah dan tersedia untuk pencarian.
- **Tindakan:** tambahkan cabang kegagalan dan pengulangan per berkas, atau beri rujukan ke rancangan penanganan kegagalan yang menjelaskan status akhir serta nasib hasil parsial. Pastikan status berhasil berkaitan dengan ketersediaan hasil pada indeks.

### m4. Lokasi hasil pada Bab V belum sesuai isi proyek saat ini

- **Lokasi:** `Project/b4-bab4.tex:220` dan `Project/b5-bab5.tex:6` sampai `:9`.
- **Observasi:** Bab IV menjanjikan hasil pengujian pada Bab V, sedangkan berkas Bab V saat ini masih berjudul “Kesimpulan dan Saran” dan berisi petunjuk template. Bab I sudah merencanakan Bab V sebagai implementasi dan evaluasi.
- **Mengapa penting:** pembaca belum memperoleh kelanjutan yang dijanjikan. Ini merupakan pekerjaan penyelarasan struktur draf, bukan tuntutan agar hasil eksperimen ditempatkan di Bab IV.
- **Tindakan:** sesuaikan struktur Bab V dengan sistematika yang dipilih dan perbarui rujukan setelah bagian hasil tersedia.

## Catatan baris

| Berkas | Baris | Petikan | Masalah | Saran | Keparahan |
| --- | --- | --- | --- | --- | --- |
| `Project/b4-bab4.tex` | 44 | “dasar ... kriteria penerimaan sistem” | Kriteria belum diturunkan ke kasus uji konkret. | Tambahkan pemetaan kebutuhan, masukan, hasil rujukan, dan aturan penilaian. | major |
| `Project/b4-bab4.tex` | 64 | “menerima lampiran” | KF-04 belum memiliki skenario. | Jelaskan alur lampiran dan pemisahannya dari indeks bersama. | major |
| `Project/b4-bab4.tex` | 65 | “rekam mahasiswa menggunakan data sintetis” | KF-05 belum memiliki skenario. | Tambahkan alur demonstrasi dan data tidak tersedia. | major |
| `Project/b4-bab4.tex` | 67 | “keluaran bertahap dan pembatalan” | Tidak ditunjukkan pada alur UC-01. | Tetapkan perilaku dan status terminal per kanal. | major |
| `Project/b4-bab4.tex` | 95 | “dokumen atau halaman yang terdampak” | Detail ini belum tampak pada diagram unggah. | Jelaskan status gagal dan hasil parsial. | minor |
| `Project/b4-bab4.tex` | 96 | “sesuai batas yang ditetapkan” | Nilai/batas dan matriks kanal belum dinyatakan. | Rujuk tabel konfigurasi serta skenario pemeriksaannya. | major |
| `Project/b4-bab4.tex` | 102 | “Target kuantitatif ... belum ditetapkan” | Pengukuran belum menjadi aturan lulus kinerja. | Tetapkan ambang beralasan sebelum evaluasi atau nyatakan sebagai profil deskriptif. | major |
| `Project/b4-bab4.tex` | 143 | “KF-01, KF-08” | UC-03 belum mencakup pemrosesan ulang/penghapusan. | Tambahkan subalur dan kondisi akhir yang sesuai. | major |
| `Project/b4-bab4.tex` | 192 | “rujukan tetap ambigu atau bukti tidak tersedia” | Dua kondisi disatukan. | Bedakan klarifikasi dari respons kekurangan bukti. | minor |
| `Project/b4-bab4.tex` | 215 | “berkas lain tetap dapat diproses” | Kelanjutan batch belum tampak pada diagram. | Tambahkan iterasi per berkas dan cabang gagal. | minor |
| `Project/b4-bab4.tex` | 220 | “dicatat terpisah pada Bab V” | Bab V masih berupa template kesimpulan. | Selaraskan struktur bab dengan rencana implementasi/evaluasi. | minor |
| `Project/b4-bab4.tex` | 228 | `4-05-04-1.png` | Label pesan terlalu kecil pada PDF. | Ubah komposisi/font atau pecah alur. | minor |
| `Project/b4-bab4.tex` | 234 | `4-05-04-2.png` | Label kecil; kegagalan pascavalidasi belum digambarkan. | Perbesar tulisan dan lengkapi cabang atau rujukan detail. | minor |
| `Project/b4-bab4.tex` | 238 | “Subbab 4.8 dan 4.10” | Bagian tujuan rujukan belum ada. | Lengkapi rancangan inti, lalu gunakan rujukan berbasis label. | major |

## Penilaian pengembangan

Skala ordinal 1-5 merangkum dukungan yang terlihat pada draf; penilaian ini terbatas pada Bab IV dan bukan nilai akademik. Dimensi tanpa bahan yang sesuai ditandai tidak dinilai, bukan diberi skor rendah.

| Dimensi | Skor | Dasar |
| --- | --- | --- |
| Kejelasan tujuan dan lingkup | 4/5 | Dua aktor dan batas dokumen publik/data sintetis jelas pada `Project/b4-bab4.tex:14` dan `:18`; rincian kemampuan kanal masih perlu ditetapkan. |
| Landasan literatur dan kontribusi | Tidak dinilai | Fokus bab adalah rancangan; verifikasi dukungan sumber dan kebaruan penelitian tidak dilakukan dalam review ini. |
| Kesesuaian metode dan rancangan | 2/5 | Kebutuhan serta skenario inti tersedia, tetapi rancangan proses utama yang dirujuk pada `Project/b4-bab4.tex:238` belum tersedia dan cakupan pada `:143` belum lengkap. |
| Analisis hasil, klaim, dan ketidakpastian | Tidak dinilai | Bab IV belum menyajikan hasil empiris; tidak ada dasar menilai keberhasilan sistem atau ketidakpastian hasil. |
| Transparansi dan keterulangan | 3/5 | Pencatatan konfigurasi diminta pada `Project/b4-bab4.tex:97`, tetapi protokol pengujian dan kriteria pada `:102` serta `:220` masih perlu dilengkapi. |

Pola penilaian menunjukkan bahwa lingkup lebih matang daripada rincian rancangan dan verifikasinya. Tidak dihitung skor total karena dua dimensi tidak dinilai.

## Pedoman pelaporan

Bab ini membahas rancangan sistem perangkat lunak. CONSORT, STROBE, PRISMA, dan ARRIVE tidak sesuai dengan jenis pekerjaan yang diperiksa; checklist tersebut tidak dipaksakan pada bab ini.

## Batas review

- Tidak ada berkas naskah atau gambar sumber yang diubah. Hanya laporan review ini yang ditambahkan; gambar sementara untuk pemeriksaan PDF disimpan di direktori visualisasi di luar proyek.
- Seluruh sumber Bab IV, ketiga gambar asli, dan teks halaman PDF 44-52 diperiksa. Tata letak seluruh rentang ditinjau melalui lembar kontak, dengan pemeriksaan halaman penuh untuk kedua sequence diagram. Bab lain digunakan sebagai konteks dan pemeriksaan silang, bukan direview menyeluruh.
- Tidak dilakukan pengujian aplikasi, audit kode PASsistant, reproduksi eksperimen, atau pemeriksaan korpus/data evaluasi. Review tidak menyimpulkan bahwa fitur yang belum dijelaskan pasti belum diimplementasikan.
- Ketentuan durasi/biaya cuti tidak diverifikasi terhadap dokumen institusi. Di bab ini, keduanya diperlakukan sebagai contoh skenario, bukan fakta akademik yang telah dibuktikan.
- Tidak dilakukan penelusuran web atau verifikasi isi referensi eksternal. Tidak ada sitasi langsung dalam Bab IV; konsistensi konsep diperiksa terhadap uraian lokal pada Bab II.
- Alat Oleafly `project_map`, `update_todos`, dan `show_location` tidak tersedia pada sesi ini. Struktur dan lokasi dibangun dari sumber lokal; pemeriksaan memakai checklist dan rubrik lokal skill review manuskrip. Keberhasilan compiler Codex tetap belum terverifikasi meskipun catatan build Oleafly dan PDF yang tersedia menunjukkan keluaran berhasil.
