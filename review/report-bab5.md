# Review Bab V — Implementasi dan Pengujian

Tanggal: 29 November 2026, Asia/Jakarta. Dokumen utama: `Project/laporan.tex`.

Lingkup: review pengembangan Bab V, Subbab 5.1–5.8, dengan Bab I, Bab III–IV, Lampiran A, dan rekaman pengujian sebagai konteks. Diasumsikan sebagai draf penulis sendiri sesuai permintaan langsung pengguna. Tidak ada penilaian editorial atau nilai akademik akhir. Naskah dan kode aplikasi tidak diedit.

Status kompilasi: berhasil melalui `oleafly-cli.exe build --json`, `ok: true`, `errors: []`. PDF hasil build berjumlah 95 halaman. Bab V berada pada halaman PDF 69–82, bernomor cetak 56–69. Teks Lampiran A pada halaman PDF 90–95 juga diperiksa. Tidak ditemukan penanda `??` pada kedua rentang tersebut.

## Ringkasan

Bab V menyajikan implementasi PASsistant secara runtut dari lingkungan, pengolahan dokumen, percakapan, pencarian, hingga penyusunan jawaban dan kontrol layanan. Pelaporan hasil uji lokal cukup teliti: penggunaan layanan pengganti, pengecualian evaluasi model, serta batas penafsiran angka kelulusan dijelaskan dengan jelas. Angka 282 lulus konsisten dengan XML, CSV, log, dan penjumlahan tabel lampiran. Namun, cakupan yang ditulis sampai 5.8 belum menyediakan hasil evaluasi kualitas konteks, jawaban, dan dukungan sitasi yang menjadi sasaran Bab I dan rancangan Bab IV. Selain itu, perbedaan konvensi halaman yang sudah diungkapkan dalam naskah masih memengaruhi kebutuhan keterlacakan, dan status ketercapaian setiap kriteria penerimaan perlu dibuat eksplisit. Temuan mengenai evaluasi yang belum dilaporkan perlu dipahami sebagai pekerjaan pada kelanjutan draf ini.

## Kekuatan

- **Batas bukti dijelaskan secara konsisten.** `Project/b5-bab5.tex:249`, `:251`, `:277`, dan `:287` membedakan pemeriksaan logika lokal dari keluaran model, OCR, dan infrastruktur nyata. Durasi pytest juga tidak dipakai sebagai waktu respons layanan.
- **Rekap pengujian dapat diperiksa.** `Project/b5-bab5.tex:255` dan `Project/a8-lampiran.tex:20` sesuai dengan 282 kasus pada XML dan CSV, terdiri atas 200 unit dan 82 API dari 47 modul. Tabel per berkas juga berjumlah 282.
- **Uraian teknis mempertahankan batas implementasi yang penting.** `Project/b5-bab5.tex:173` membedakan registri agen dari checkpoint, `:199` membedakan petikan lama dan bukti yang dibawa kembali, serta `:203` menjelaskan sifat opsional grounding editor.
- **Keterbatasan yang ditemukan dilaporkan.** `Project/b5-bab5.tex:243` menyatakan cakupan otorisasi yang tersedia, sedangkan `:285` mengungkapkan masalah konvensi halaman.
- **Struktur bab dan rujukan internal terbaca baik.** Delapan subbab utama mengikuti alur sistem; tabel hasil dan tiga petikan kode tampil serta dirujuk dengan nomor yang terisi pada PDF hasil build.

## Komentar mayor

### M1. Hasil evaluasi inti RAG belum dilaporkan

- **Lokasi.** `Project/b5-bab5.tex:249` dan `:287`; konteks `Project/b1-bab1.tex:40`, `:53`, `:85`, serta `Project/b4-rancangan.tex:187`–`:195`.
- **Observasi.** Bab V menyatakan bahwa “evaluasi RAGAS tidak termasuk pelaksanaan ini” dan bahwa ketercapaian kualitas jawaban masih memerlukan verifikasi lanjutan. Bagian hasil hanya memuat jumlah keputusan uji perangkat lunak. Belum ada inventaris korpus yang benar-benar dievaluasi, jumlah pertanyaan akhir, jawaban rujukan, hasil retrieval, skor kualitas, atau penilaian dukungan klaim dalam bab ini.
- **Mengapa penting.** Sasaran ketiga Bab I mencakup kecukupan konteks, kesetiaan jawaban, kesesuaian dengan rujukan, dan dukungan sitasi. Kelulusan kasus dengan LLM pengganti belum menyediakan hasil untuk sasaran tersebut. Pembaca belum dapat menilai keberhasilan PASsistant menjawab pertanyaan akademik berdasarkan sumbernya.
- **Tindakan yang disarankan.** Pada kelanjutan Bab V, laporkan korpus dan versi data, konfigurasi aktif, jumlah kasus per kategori, hasil per pertanyaan, ringkasan metrik yang direncanakan, penilaian sitasi, serta contoh berhasil dan gagal. Pisahkan pertanyaan dengan bukti lengkap, parsial, kosong, dan percakapan lanjutan. Sertakan jumlah penilaian yang gagal atau tidak dapat dinilai dan jelaskan pemeriksaan manusia terhadap rujukan serta hasil penilai otomatis. Jika tahap ini belum dikerjakan, tandai ketercapaian sasaran evaluasi sebagai belum dinilai dan pertahankan status bab sebagai hasil parsial.
- **Bahan yang sudah ditemukan.** Repositori aplikasi memuat `experiments/FINAL_RESULTS.md` bertanggal 27 Oktober 2026, termasuk hasil dan keterbatasan eksperimen terdahulu. Arsip itu dapat diaudit untuk menentukan hasil mana yang masih sesuai dengan cakupan, revisi kode, korpus, dan konfigurasi akhir. Review ini tidak memvalidasi atau mengadopsi angka eksperimen lama sebagai hasil Bab V.

### M2. Ketidaksesuaian konvensi halaman perlu ditutup sebagai temuan keterlacakan

- **Lokasi.** `Project/b5-bab5.tex:285`; `Project/a8-lampiran.tex:89` dan `:108`; kriteria `Project/b4-rancangan.tex:176`.
- **Observasi.** Naskah menyebut bahwa “pengindeksan menyimpan nomor berbasis satu, sedangkan pembentuk sitasi menambahkan satu”. Pemeriksaan statis terhadap kode yang tersedia mengonfirmasi kedua operasi: `src/services/indexing.py:236` memakai `page_index + 1`, payload pada `:274` menyimpan nilai itu, dan `src/services/response_generation.py:234` menambahkan satu saat membuat halaman tampil. Untuk payload dari jalur tersebut, halaman sumber 1 dapat ditampilkan sebagai 2. Uji indeks menggunakan halaman berbasis satu, sedangkan uji sitasi menyiapkan halaman berbasis nol.
- **Mengapa penting.** KNF-01 dan N-01 mensyaratkan halaman yang cocok dengan sumber. Kesalahan ini dapat mengarahkan pembaca ke halaman yang berbeda, meskipun nomor sitasi dan teks petikan konsisten. Pengungkapan masalah dalam naskah sudah tepat; bukti penutupan temuan belum tersedia pada hasil yang dilaporkan.
- **Tindakan yang disarankan.** Nyatakan status N-01 secara eksplisit sebagai belum terpenuhi pada aspek halaman sampai perbaikan terverifikasi. Pada tahap perbaikan aplikasi, tetapkan satu konvensi halaman untuk payload, metadata respons, dan teks sitasi. Verifikasi alur gabungan dari metadata indeks hingga sitasi untuk halaman pertama, halaman berikutnya, halaman kosong di antaranya, serta potongan lintas halaman. Laporkan contoh nilai sebelum/sesudah dan revisi kode yang diuji. Jika mempertahankan laporan run lama, pisahkan hasil sebelum perbaikan dari run verifikasi baru.
- **Batas pemeriksaan.** Temuan kode dikonfirmasi secara statis pada repositori lokal yang kini tersedia. Review ini tidak menjalankan pipeline atau mengklaim reproduksi respons layanan nyata.

### M3. Rekap kebutuhan belum menunjukkan keputusan per kriteria penerimaan

- **Lokasi.** `Project/b5-bab5.tex:283`; `Project/a8-lampiran.tex:46`, `:62`–`:67`, `:89`–`:94`; acuan `Project/b4-rancangan.tex:135`, `:152`–`:157`, dan `:176`–`:181`.
- **Observasi.** Bab V mengarahkan pembaca ke “Pemetaan ke U-01 sampai U-06 dan N-01 sampai N-06”. Tabel lampiran sudah berisi jenis pemeriksaan dan batasnya, tetapi belum memuat keputusan per kriteria, keluaran aktual, serta identitas kasus pytest atau artefak yang mendasari keputusan tersebut. Rekap per berkas pada Tabel A.4 belum menghubungkan setiap assertion ke kriteria penerimaan tertentu.
- **Contoh konkret.** N-03 meminta pengujian ukuran berkas tepat pada batas dan satu byte di atasnya. Uji API `tests/api/documents/test_documents_api.py:100` mengganti batas PDF menjadi 16 byte untuk memeriksa penolakan ukuran berlebih. Pemeriksaan itu mendukung logika penolakan, sementara hasil untuk seluruh variasi batas 50 MiB/10 MiB yang direncanakan belum ditunjukkan pada rekap. Sebaliknya, `tests/unit/guardrails/test_input_guard.py:36` dan `:39` memang memeriksa batas panjang pesan dan satu karakter di atasnya. Kedua bagian N-03 perlu mempunyai status yang dapat dibedakan.
- **Mengapa penting.** Aturan Bab IV menetapkan kelulusan berdasarkan seluruh pemeriksaan yang berlaku. Tanpa status yang terinci, pembaca sulit mengetahui bagian yang lulus pada simulasi, belum dijalankan, atau mempunyai ketidaksesuaian yang diketahui. Angka kelulusan rangkaian otomatis belum merangkum ketercapaian seluruh kebutuhan.
- **Tindakan yang disarankan.** Tambahkan matriks dengan kolom ID kriteria/variasi, kondisi dan masukan, hasil yang diharapkan, hasil aktual, identitas bukti, serta status. Gunakan status yang jelas seperti terverifikasi pada simulasi, belum diuji, dan belum terpenuhi. Turunkan status ke tiap pemeriksaan jika satu baris U/N memuat beberapa kondisi. Untuk pemeriksaan deterministik yang memang dirancang memakai layanan pengganti, cantumkan hasil simulasi yang sudah ada. Pertahankan pemisahan penilaian model dan integrasi nyata sesuai ruang lingkupnya.

## Komentar minor

### m1. Akses ke snapshot kode dan data uji perlu dijelaskan

- **Lokasi.** `Project/b5-bab5.tex:33`; `Project/a8-lampiran.tex:38`; `research/testing/bab5-environment.json:39`.
- **Observasi.** Versi aplikasi dan hash pohon sumber/pengujian dicatat, tetapi paket bukti di proyek naskah berisi rekaman hasil tanpa snapshot kode, fixture, dan lockfile. Lokasi repositori pada README pengujian adalah jalur lokal mesin penulis. Prosedur pembentukan hash pohon juga belum dijelaskan.
- **Mengapa penting.** Pembaca perlu memperoleh isi revisi yang sama untuk mengulangi perintah dan memeriksa fixture; nilai hash saja belum menyediakan bahan tersebut.
- **Tindakan yang disarankan.** Sebutkan commit atau arsip revisi yang dipakai, lokasi atau prosedur akses yang diizinkan, lockfile, fixture, serta aturan penghitungan hash. Snapshot dapat disediakan sebagai lampiran digital atau akses terbatas sesuai kebutuhan. Informasi rahasia tidak perlu disertakan.

### m2. Tabel 5.3 menyisakan satu baris pada halaman berikutnya

- **Lokasi.** `Project/b5-bab5.tex:81`–`:102`, khususnya baris `:101`; halaman PDF 71–72, nomor cetak 58–59.
- **Observasi.** Hanya baris “Pengujian dan evaluasi” yang berpindah ke halaman berikutnya. Kepala kolom berulang, tetapi tidak ada judul bernomor yang menandai kelanjutan tabel.
- **Mengapa penting.** Pembaca harus kembali ke halaman sebelumnya untuk mengidentifikasi tabel, dan satu baris terpisah mengganggu pemindaian pemetaan modul.
- **Tindakan yang disarankan.** Usahakan tabel muat pada satu halaman melalui pemadatan redaksi atau pengaturan ruang yang tetap terbaca. Jika tetap terbelah, tambahkan penanda “Tabel 5.3 (lanjutan)” pada kepala lanjutan. Tidak ditemukan baris yang terpotong atau saling menimpa.

## Catatan per baris

Tabel diurutkan menurut berkas dan nomor baris. `major`, `minor`, dan `note` menyatakan dampak terhadap penafsiran bab.

| Berkas | Baris | Petikan | Isu atau catatan | Saran | Keparahan |
| --- | ---: | --- | --- | --- | --- |
| `Project/a8-lampiran.tex` | 38 | “hash pohon sumber dan pengujian” | Bahan untuk memperoleh revisi yang sama belum dijelaskan. | Tambahkan locator snapshot dan prosedur hash. | minor |
| `Project/a8-lampiran.tex` | 46 | “menghubungkan kasus penerimaan Bab IV” | Tabel cakupan belum memberi keputusan dan bukti spesifik tiap kriteria. | Tambahkan ID kasus uji, keluaran aktual, dan status. | major |
| `Project/a8-lampiran.tex` | 89 | “pembentuk sitasi menambah satu” | Ketidaksesuaian halaman memengaruhi N-01. | Pertahankan sebagai temuan terbuka sampai verifikasi gabungan. | major |
| `Project/a8-lampiran.tex` | 91 | “Kasus batas pada Bab IV tetap menjadi acuan pemeriksaan tambahan” | Status variasi N-03 yang belum dijalankan belum terinci. | Pisahkan status batas pesan dan batas ukuran setiap format. | major |
| `Project/a8-lampiran.tex` | 94 | “waktu awal keluaran internal” | Batas pengukuran sudah dibedakan dari penerimaan klien. | Pertahankan perbedaan ini saat hasil profil waktu ditambahkan. | note |
| `Project/b5-bab5.tex` | 33 | “hash sumber dan pengujian pada catatan lingkungan” | Identitas revisi perlu diikuti cara mengakses snapshot. | Hubungkan ke arsip/commit dan petunjuk pengulangan. | minor |
| `Project/b5-bab5.tex` | 73 | “Nilai aktif pada eksperimen layanan nyata perlu dicatat tersendiri” | Pemisahan default dan konfigurasi aktif sudah tepat. | Gunakan manifest konfigurasi aktif saat melaporkan evaluasi. | note |
| `Project/b5-bab5.tex` | 101 | “Pengujian dan evaluasi” | Baris terakhir Tabel 5.3 berada sendiri di halaman berikutnya. | Padatkan tabel atau beri judul lanjutan. | minor |
| `Project/b5-bab5.tex` | 173 | “tidak dengan sendirinya membersihkan checkpoint” | Batas sesi dijelaskan dengan baik. | Pertahankan batas ini pada kesimpulan tentang keadaan sesi. | note |
| `Project/b5-bab5.tex` | 201 | “memerlukan evaluasi jawaban” | Perilaku jawaban beberapa aspek belum dinilai dari keluaran nyata dalam bab ini. | Laporkan hasil lengkap, parsial, dan kosong pada kelanjutan evaluasi. | major |
| `Project/b5-bab5.tex` | 249 | “evaluasi RAGAS tidak termasuk pelaksanaan ini” | Hasil sasaran evaluasi kualitas Bab I belum dilaporkan. | Lengkapi hasil pada data dan konfigurasi akhir. | major |
| `Project/b5-bab5.tex` | 255 | “282 kasus lulus” | Angka sesuai XML/CSV/log dan rekap tabel. | Pertahankan denominasi kasus otomatis serta cakupan yang dipilih. | note |
| `Project/b5-bab5.tex` | 277 | “bukan jumlah pertanyaan akademik” | Batas penafsiran jumlah kasus sudah jelas. | Pertahankan ketika jumlah pertanyaan evaluasi ditambahkan. | note |
| `Project/b5-bab5.tex` | 283 | “Pemetaan ke U-01 sampai U-06 dan N-01 sampai N-06” | Status ketercapaian dan bukti per kriteria belum eksplisit. | Tambahkan matriks keputusan terpisah dari rekap pytest. | major |
| `Project/b5-bab5.tex` | 285 | “pembentuk sitasi menambahkan satu” | Alur payload indeks dapat menampilkan halaman satu angka lebih besar. | Selaraskan konvensi dan laporkan hasil verifikasi. | major |
| `Project/b5-bab5.tex` | 287 | “memerlukan verifikasi lanjutan” | Keterbatasan sudah diakui; sasaran yang belum dinilai perlu diberi status. | Tutup bab dengan rekap capaian parsial dan pekerjaan tersisa. | major |

## Penilaian perkembangan bab

Rubrik ordinal untuk umpan balik atas dukungan bukti dalam draf: 0 tidak ada bukti yang dapat dinilai, 1 dukungan terbatas, 2 dukungan campuran, 3 dukungan substansial, 4 dukungan kuat. Rentang dalam kurung menyatakan ketidakpastian penilaian informal, bukan interval statistik. Tidak dihitung skor gabungan atau nilai akhir.

| Dimensi | Status dan skor | Dasar |
| --- | --- | --- |
| Pertanyaan dan ruang lingkup | Dinilai: 3/4 (2–3) | `Project/b5-bab5.tex:8` dan `:249` membatasi hasil lokal dengan jelas; cakupan akhir evaluasi yang dijanjikan Bab I masih perlu dilengkapi. |
| Landasan literatur dan kontribusi | Tidak dinilai dalam lingkup ini | Bab V berfokus pada implementasi; audit literatur dan kebaruan seluruh karya memerlukan penilaian tersendiri atas Bab II serta sumbernya. |
| Kesesuaian metode dan rancangan | Dinilai: 2/4 (2–3) | `Project/b5-bab5.tex:251` sesuai untuk verifikasi logika, tetapi belum mencakup evaluasi inti dan seluruh kriteria `Project/b4-rancangan.tex:152`–`:195`. |
| Analisis, klaim, dan ketidakpastian | Dinilai: 2/4 (2–3) | Angka `Project/b5-bab5.tex:255` terverifikasi dan batas `:277` serta `:287` tepat; analisis hasil kualitas jawaban belum tersedia. |
| Transparansi dan keterulangan | Dinilai: 3/4 (2–3) | `Project/a8-lampiran.tex:12`–`:40` menyediakan prosedur dan rekaman; akses snapshot serta keputusan per kriteria masih perlu ditambahkan. |

Pola penilaian menunjukkan pelaporan uji lokal yang cukup kuat dengan celah pada kelengkapan evaluasi penelitian dan penutupan temuan halaman.

## Verifikasi yang dilakukan

- Membaca seluruh sumber Bab V, Lampiran A, tabel per berkas, dan bagian konteks Bab I, III, IV, serta Bab VI. Bab VI masih memuat panduan template sehingga belum digunakan sebagai bukti capaian penelitian.
- Membaca bibliografi yang terhubung melalui `Project/untouch/xx-daftarpustaka.tex`. Bab V tidak memuat klaim perbandingan literatur yang memerlukan penelusuran eksternal pada review ini.
- Memeriksa XML asli: 282 kasus, 0 gagal, 0 error, 0 dilewati; 200 unit dan 82 API pada 47 modul. CSV juga berisi 282 kasus dan penjumlahan tabel LaTeX adalah 282.
- Memeriksa log: 35,58 detik dan tiga peringatan Qdrant sesuai ringkasan naskah. Angka ini adalah durasi rangkaian pytest.
- Menjalankan kompilasi dokumen dan membaca teks hasil build Bab V serta Lampiran A. Seluruh 14 halaman Bab V dirender untuk tinjauan susunan halaman, dengan pemeriksaan gambar halaman individual untuk kode dan ringkasan hasil. Tidak ditemukan isi yang terpotong atau bertumpuk pada rentang Bab V.
- Log kompilasi memuat dua overfull hbox di `Project/b3-bab3.tex:168` dan `:270`, serta peringatan paket inputenc/ragged2e. Temuan tersebut berada di luar isi Bab V.
- Indeks statis proyek melaporkan label listing dan beberapa token lain sebagai unresolved. Label listing tersedia pada sumber, nomor Kode 5.1–5.3 terisi di PDF, dan log build tidak melaporkan rujukan tersebut sebagai undefined. Token dari makro/template tidak diperlakukan sebagai cacat Bab V tanpa konfirmasi pada hasil kompilasi.
- Memeriksa kode lokal terbatas untuk jalur nomor halaman serta contoh uji batas masukan. Tidak menjalankan ulang pytest atau evaluasi model.

## Pedoman pelaporan

Objeknya adalah prototipe perangkat lunak RAG dan pengujian teknis. CONSORT, STROBE, PRISMA, dan ARRIVE tidak diterapkan. Acuan utama penilaian adalah sasaran Bab I, kontrak dan kriteria penerimaan Bab IV, kesesuaian bukti dengan klaim, serta keterulangan pelaksanaan.

## Batas review

- Review ini bersifat lokal dan berfokus pada Bab V yang saat ini berhenti pada 5.8. Tidak ada teks naskah yang dikirim ke layanan pencarian atau evaluasi eksternal.
- Hasil 282 kasus diperiksa terhadap rekaman yang tersedia, tanpa menjalankan ulang pengujian. Review tidak menyatakan reproduksi eksperimen perangkat lunak atau layanan nyata.
- Pemeriksaan kode memakai repositori lokal pada lokasi yang disebut dalam `research/testing/README.md`. Kesamaan snapshot historis tidak direkonstruksi dari hash pohon karena aturan pembentukan hash tidak disertakan.
- Mutu OCR, retrieval, jawaban model, dukungan semantik sitasi, konsistensi penyimpanan nyata, dan waktu penerimaan keluaran di klien belum dapat disimpulkan dari rekaman pengujian lokal ini.
- Arsip eksperimen lama ditemukan, tetapi data mentah, konfigurasi, kualitas rujukan, dan kesesuaiannya dengan versi akhir belum diaudit. Keberadaan arsip tersebut belum menutup M1.
- Tidak dilakukan audit keamanan menyeluruh, verifikasi edisi dokumen akademik, atau pemeriksaan bibliografi eksternal.
- Tool Oleafly untuk catatan sesi, todo, dan navigasi lokasi tidak tersedia pada sesi ini. Pemetaan dan pemeriksaan build dilakukan melalui CLI; lokasi sumber disediakan dalam laporan.

## Urutan tindak lanjut

1. Tuntaskan konvensi halaman dan verifikasi lintas komponen agar evaluasi sitasi memakai lokasi yang benar.
2. Lengkapi matriks keputusan per kriteria penerimaan, termasuk status yang belum terpenuhi atau belum diuji.
3. Audit kelayakan arsip eksperimen yang ada, lalu lengkapi hasil evaluasi pada korpus, konfigurasi, dan data akhir yang dinyatakan.
4. Tambahkan locator snapshot kode serta rapikan kelanjutan Tabel 5.3.

Hanya laporan review ini yang ditambahkan; sumber naskah dan kode aplikasi tidak diubah.

## Tindak lanjut catatan terpilih — 29 November 2026

Bagian ini mencatat revisi setelah review atas permintaan pengguna. Nomor baris pada tabel review di atas tetap merujuk versi yang diperiksa saat review dibuat.

| Lokasi semula | Tindak lanjut pada naskah | Status catatan |
| --- | --- | --- |
| `Project/a8-lampiran.tex:46` | Tabel A.2 diubah menjadi matriks per pemeriksaan, dengan kondisi, hasil yang diharapkan, ringkasan hasil aktual, nama kasus bukti, dan status. Varian dibedakan melalui akhiran huruf. | Pelaporan diperbaiki. |
| `Project/a8-lampiran.tex:89` | N-01a membatasi kelulusan pada pemetaan komponen. N-01b berstatus P (belum terpenuhi), menyebut pergeseran halaman 1 menjadi 2, serta tetap menjadi temuan terbuka sampai penyelarasan dan verifikasi alur gabungan. | Status temuan diperjelas; masalah kode masih terbuka. |
| `Project/a8-lampiran.tex:91` | N-03a–N-03d mengidentifikasi bukti yang tersedia. N-03b memuat batas 4.000/4.001 karakter. N-03e–N-03i memisahkan PDF, PNG, JPEG, GIF, dan WEBP pada batas ukuran bawaan serta satu byte di atasnya, masing-masing berstatus B (belum diuji). | Pelaporan variasi diperbaiki. |
| `Project/b5-bab5.tex:283` | Ringkasan Bab V merujuk matriks keputusan, menjelaskan status T/B/P, dan menyebut secara eksplisit N-01b serta batas pesan dan ukuran berkas pada N-03. | Ringkasan diselaraskan. |

Matriks menggunakan keputusan dari rekaman 29 November 2026 dan ringkasan assertion pada kode uji. Seluruh 31 rujukan nama kasus yang dicantumkan ditemukan pada CSV dengan modul yang tidak ambigu dan status `passed`; nama fungsi berparameter menunjuk variasi yang tercatat. Tidak ada pengujian aplikasi atau evaluasi model yang dijalankan ulang, dan rekap 282 kasus tidak diubah.

Kompilasi sesudah revisi berhasil dengan `ok: true` dan `errors: []`; `Project/laporan.pdf` diperbarui menjadi 100 halaman. Teks PDF tidak memuat penanda `??` pada rentang yang diperiksa. Halaman Bab V yang berubah dan seluruh halaman matriks lampiran dirender serta diperiksa secara visual. Tidak ditemukan tabel terpotong atau saling menimpa; kepala tabel lanjutan menyertakan nomor tabel. Peringatan overfull yang tersisa berada pada Bab III seperti sebelum revisi. Kerangka Subbab 5.9 dan 5.10 yang sudah ada sebelum revisi dipertahankan.
