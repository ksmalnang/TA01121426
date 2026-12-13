# Review Subbab 3.2.1 — Analisis Sebab-Akibat

Ditelaah pada 1 Desember 2026 (WIB). Dokumen utama: `Project/laporan.tex`. Objek utama: `Project/b3-bab3.tex` baris `103–207` (Subbab 3.2.1 Analisis Sebab-Akibat), dengan pemeriksaan silang terhadap Bab I (`Project/b1-bab1.tex`), Bab II (`Project/b2-bab2.tex`), Subbab 3.2.2 (`Project/b3-bab3.tex:208–310`), Bab IV (`Project/b4-bab4.tex`, `Project/b4-rancangan.tex`), Bab V (`Project/b5-evaluasi.tex`, `Project/b5-pembahasan.tex`), gaya tabel proyek (`Project/tables/formal-styles.tex`), konfigurasi rujukan (`Project/untouch/xx-preambles.tex`), serta bibliografi (`Project/a7-pustaka.bib`). Asumsi: umpan balik pengembangan atas draf tugas akhir milik pengguna; seluruh berkas naskah tidak diubah.

**Status kompilasi:** Build terakhir yang tersimpan pada `.oleafly/build/oleafly-build.json` (1 Desember 2026, 04:45 WIB, lebih baru dari perubahan terakhir `Project/b3-bab3.tex` pada 29 November 2026) berstatus `ok: true` dengan `errors: []` dan tanpa peringatan `Overfull \hbox` pada Bab III. Pemetaan nomor tampil dan penempatan halaman diperiksa melalui `.oleafly/build/b3-bab3.aux` (Subbab 3.2.1 berada pada halaman cetak `3-4` hingga `3-5`; `fig-3.3` tampil sebagai Gambar 3.1 dan `tab-3.3` sebagai Tabel 3.2).

## Ringkasan

Subbab 3.2.1 memetakan risiko teknis penelusuran dokumen akademik ke dalam tiga faktor—informasi akademik, metode penelusuran, serta bahasa dan konteks pertanyaan—melalui diagram *fishbone* (Gambar 3.1) dan tabel penjabaran (Tabel 3.2). Dibandingkan draf sebelumnya, bahasa pada bagian ini sudah jauh lebih hati-hati karena membingkai keluaran sebagai pemetaan risiko teknis tanpa mengklaim hasil observasi mahasiswa, dan lebar diagram *fishbone* kini berada dalam batas lebar teks. Namun, tiga kelemahan substansial masih mengganggu kekokohan argumen: klaim dasar "analisis dokumen akademik dan studi literatur" belum memiliki satu pun sitasi atau contoh dokumen lokal yang dapat ditelusuri; beberapa cabang *fishbone* masih membalik arah kausal atau mencampurkan pencarian manual manusia dengan kegagalan kueri *stateless*; serta persoalan penting dari Bab I dan Bab IV—yakni ketiadaan bukti, kesesuaian edisi dokumen, dan verifikasi dukungan sitasi—belum terwakili di 3.2.1. Selain itu, Tabel 3.2 belum mengikuti gaya tabel formal proyek (Gaya A) dan tercatat `12 pt` lebih sempit daripada lebar teks.

## Kekuatan

- **Pembingkaian risiko yang terjaga.** `Project/b3-bab3.tex:105`, `:140–141`, dan `:199–201` secara konsisten memakai istilah *risiko teknis* dan modalitas (*dapat menyebabkan*, *dapat tersebar*, *dapat melewatkan*). Hal ini selaras dengan lingkup Bab I (`Project/b1-bab1.tex:56`) yang membatasi evaluasi pada aspek teknis tanpa survei atau wawancara pengguna.
- **Kesinambungan kerangka tiga faktor ke Subbab 3.2.2.** Pengelompokan pada `Project/b3-bab3.tex:108` dan `:199–201` langsung diteruskan satu-ke-satu ke analisis solusi pada `Project/b3-bab3.tex:209` dan `:303–305`, sehingga alur masalah-ke-usulan mudah diikuti.
- **Geometri diagram bersih dari pelebaran kotak.** Koordinat TikZ pada `Project/b3-bab3.tex:114–175` terentang dari `0 cm` hingga sekitar `14,88 cm` di dalam lebar teks `16 cm`, tanpa peringatan `Overfull \hbox` pada log kompilasi terbaru (`.oleafly/build/_oleafly_entry.log:1530–1540`).

## Komentar mayor

### M1. Dasar "analisis dokumen akademik dan studi literatur" belum dapat ditelusuri di dalam Subbab 3.2.1

- **Lokasi.** `Project/b3-bab3.tex:105`, `:151–174`, dan `:199–201` (Subbab 3.2.1 Analisis Sebab-Akibat); pembanding `Project/b1-bab1.tex:15`, `:21`, `Project/b2-bab2.tex:20`, `:45`, `:84`, `:93`, dan `Project/b5-evaluasi.tex:9`.
- **Observasi.** Paragraf pembuka menyatakan: *"Analisis dokumen akademik dan studi literatur digunakan untuk merumuskan kebutuhan PASsistant dalam konteks Program Studi Teknik Informatika Universitas Pasundan."* (`:105`). Namun, sepanjang `Project/b3-bab3.tex:103–207` tidak terdapat satu pun kunci sitasi (`\cite{...}`) maupun satu pun contoh konkret dokumen, edisi, bagian/halaman, atau istilah dari konteks Program Studi Teknik Informatika Universitas Pasundan. Seluruh isi Gambar 3.1 dan Tabel 3.2 masih berupa pernyataan generik yang dapat berlaku pada institusi mana pun.
- **Mengapa penting.** Ketika sebuah subbab menyatakan dua sumber landasan (telaah dokumen lokal dan studi literatur) tetapi tidak menautkan keduanya pada argumen, pembaca dan penguji tidak dapat membedakan faktor yang berasal dari literatur penelitian terdahulu dari faktor yang benar-benar ditemukan pada dokumen target. Celah keterlacakan ini sudah menjadi catatan pada telaah sebelumnya (`review/report-bab3.md` M3 dan `review/report-bab1-bab3.md` M2) dan belum tertutup setelah penghapusan frasa jenis dokumen pada `:199`.
- **Tindakan yang disarankan.**
  1. Tautkan faktor risiko dengan sumber primer yang sudah tersedia di `Project/a7-pustaka.bib`: misalnya Trienes *et al.* (`ref-3`) dan Elgohary *et al.* (`ref-20`) untuk ketergantungan konteks pertanyaan lanjutan, Gao *et al.* (`ref-5`) untuk keterlacakan sumber dan dukungan klaim, serta Duan *et al.* (`ref-13`) atau Bennani & Moslonka (`ref-14`) untuk kerentanan struktur tabel dan pemisahan syarat/pengecualian.
  2. Sertakan 1–2 contoh ringkas dari dokumen akademik Program Studi Teknik Informatika Universitas Pasundan yang benar-benar ditelaah (nama dokumen, edisi/tahun, lokasi ketentuan), misalnya aturan yang tersebar antara paragraf dan tabel atau perbedaan istilah sehari-hari mahasiswa terhadap istilah baku dokumen. Apabila inventaris korpus belum dibekukan (sebagaimana masih berstatus `[ISI]` di `Project/b5-evaluasi.tex:9`), tandai contoh pertanyaan secara eksplisit sebagai *skenario analitis*.
  3. Tambahkan satu kalimat penegasan pada `:105` bahwa pemetaan ini bersifat analitis berbasis dokumen dan literatur—bukan hasil survei atau wawancara pengguna—sehingga batas pembuktiannya jelas.

### M2. Kelemahan logika sebab-akibat dan percampuran skenario pencarian pada cabang *fishbone*

- **Lokasi.** `Project/b3-bab3.tex:133–175` (Gambar 3.1) dan `:199–201` (Tabel 3.2); pembanding `Project/b2-bab2.tex:45`, `:84`.
- **Observasi.** Ditemukan empat ketidaktajaman logika kausal:
  1. **Sebab bernada solusi/kewajiban:** Sub-sebab `:174` menulis *"Ketentuan terkait dibaca bersama"* mengarah ke akibat *"Risiko jawaban akademik tidak lengkap atau sulit ditelusuri sumbernya"*. Membaca ketentuan terkait secara bersamaan adalah *kebutuhan* atau *tindakan pencegahan*, bukan penyebab kegagalan.
  2. **Karakteristik netral tanpa mekanisme risiko:** Sub-sebab `:156` menulis *"Penyajian dalam paragraf dan tabel"* dan `:199` hanya menyebut *"termasuk paragraf dan tabel"* tanpa menjelaskan mekanisme mengapa tabel memicu risiko (misalnya pemisahan judul kolom dari nilai atau pemisahan pengecualian di luar tabel, berbeda dari uraian jelas pada `Project/b2-bab2.tex:45`).
  3. **Percampuran mode pencarian manual vs kueri lepas (*stateless*):** Faktor *Metode penelusuran* (`:171`, `:200`) menyoroti *"Pencarian dokumen secara manual"*, tetapi Faktor *Bahasa dan konteks pertanyaan* (`:165`, `:201`) menyebut *"Pertanyaan lanjutan bergantung konteks"* yang berisiko *"kehilangan konteks yang diperlukan untuk memahami pertanyaan"*. Hilangnya konteks percakapan terjadi pada pencarian berbasis kata kunci lepas atau *chatbot* tanpa memori percakapan (`ref-3`), bukan pada manusia yang membaca dokumen secara manual. Selain itu, subjek penelusur tidak ditegaskan secara konsisten (mahasiswa mencari sendiri vs petugas layanan).
  4. **Tumpang tindih antar-cabang:** *"Ketentuan tersebar antardokumen"* (`:153`, `:199`) dan *"Ketentuan terkait dibaca bersama"* (`:174`, `:200`) pada dasarnya mengulang risiko yang sama (membaca satu bagian melewatkan syarat lain).
- **Mengapa penting.** Diagram *fishbone* harus menampilkan kondisi bermasalah yang benar-benar mengarah ke akibat dan terpisah secara konseptual. Rumusan sebab yang terbalik atau netral, serta percampuran skenario manual dan kueri *stateless*, membuat pembaca sulit memahami proses mana yang sedang didiagnosis sebelum solusi RAG ditawarkan pada 3.2.2.
- **Tindakan yang disarankan.**
  1. Ubah label `:174` menjadi kondisi hambatan yang jelas arah kausalnya (misalnya *"Pemeriksaan rujukan silang dan sumber masih manual"* atau *"Keterkaitan antarketentuan rawan terlewat"*).
  2. Perjelas mekanisme risiko penyajian tabel pada `:156` dan `:199` (misalnya *"Syarat dan pengecualian terpisah antara paragraf dan tabel"*).
  3. Tetapkan satu kerangka acuan yang konsisten pada `:105` dan `:200–201`: bedakan secara eksplisit antara keterbatasan penelusuran dokumen tanpa bantuan kontekstual (pencarian manual/kata kunci) dan tantangan teknis yang harus ditangani antarmuka tanya jawab berbasis dokumen.

### M3. Cakupan Subbab 3.2.1 belum memuat risiko ketiadaan bukti, edisi dokumen, dan verifikasi keterlacakan sumber dari Bab I dan Bab IV

- **Lokasi.** `Project/b3-bab3.tex:140–175`, `:199–201`, dan `:206`; pembanding `Project/b1-bab1.tex:27–29`, `Project/b3-bab3.tex:310`, `Project/b4-bab4.tex:75`, `:106`, dan `Project/b4-rancangan.tex:113`.
- **Observasi.** Kotak akibat Gambar 3.1 (`:141`) menyatakan dua sisi risiko: jawaban *"tidak lengkap"* atau *"sulit ditelusuri sumbernya"*. Namun:
  1. Tidak satu pun dari enam sub-sebab Gambar 3.1 (`:153–174`) menjelaskan mengapa jawaban *sulit ditelusuri sumbernya* atau mengapa klaim jawaban belum tentu sesuai dengan petikan yang dirujuk (padahal ini adalah Identifikasi Masalah #3 pada `Project/b1-bab1.tex:29` dan KNF-01 pada `Project/b4-bab4.tex:106`).
  2. Risiko **informasi tidak tersedia/parsial dalam dokumen** serta **perbedaan edisi atau masa berlaku dokumen**—yang menjadi Identifikasi Masalah #1–#2 Bab I (`:27–28`), muncul di penutup Subbab 3.2.2 (`:310`: *"Apabila informasi yang dibutuhkan belum tersedia dalam dokumen..."*), serta menjadi KF-04 (`Project/b4-bab4.tex:75`) dan aturan edisi (`Project/b4-rancangan.tex:113`)—tidak terpetakan sama sekali di 3.2.1.
  3. Paragraf penutup `:206` juga melewatkan aspek struktur tabel (`:156`, `:199`) saat merangkum dasar perancangan sistem.
- **Mengapa penting.** Subbab 3.2.1 berfungsi menjembatani Identifikasi Masalah (Bab I) dengan Usulan Solusi (Subbab 3.2.2) dan Kebutuhan Sistem (Bab IV). Ketika masalah ketiadaan bukti, edisi sumber, dan verifikasi rujukan tidak muncul pada analisis sebab-akibat tetapi langsung muncul sebagai solusi di `:310` dan kebutuhan di Bab IV, ketertelusuran kebutuhan (*requirements traceability*) menjadi terputus.
- **Tindakan yang disarankan.** Lengkapi isi ketiga faktor yang sudah ada tanpa perlu menambah faktor baru: (a) masukkan keterbatasan cakupan dan edisi dokumen ke dalam faktor *Informasi akademik* (`:199`); (b) gantikan sub-sebab yang tumpang tindih pada *Metode penelusuran* (`:174`) dengan penyebab sulitnya pelacakan sumber (*"Lokasi dokumen dan halaman perlu ditelusuri terpisah"*); dan (c) perbarui `:206` agar secara eksplisit menyinggung keterbatasan cakupan/edisi dokumen, pembacaan struktur paragraf-tabel, serta keterlacakan klaim ke petikan sumber.

## Komentar minor

### m1. Tabel 3.2 (`tab-3.3`) belum mengikuti Gaya A proyek dan 12 pt lebih sempit daripada lebar teks

- **Lokasi.** `Project/b3-bab3.tex:184–203`; pembanding `Project/tables/formal-styles.tex:15–25`, `review/implementasi-tabel-gaya-a.md:9`, dan `.oleafly/build/b3-bab3.aux:17–20`.
- **Observasi.** Bab II, IV, V, dan Lampiran A menggunakan gaya tabel bersama (`\formaltablesetup`, `\formalrowsep`, `\judullanjutan`, `\endlastfoot`), sedangkan Tabel 3.2 belum diselaraskan. Akibatnya: (a) perhitungan lebar pada `:187` mengurangkan `6\tabcolsep` padahal tabel `@{}` tiga kolom hanya memiliki `4\tabcolsep` antarkolom, sehingga lebar total pada `.oleafly/build/b3-bab3.aux:17–20` adalah `443,24 pt`—tepat `12 pt` lebih sempit dari `\linewidth` (`455,24 pt`); (b) baris terakhir (`:201`) masih diakhiri `\\[0.4em]` yang menambah celah kosong tidak merata di atas `\bottomrule`; (c) `\endhead` (`:192–196`) tidak memuat `\judullanjutan{3}{tab-3.3}` apabila tabel berpindah halaman; dan (d) `\small\singlespacing` (`:185–186`) redundan karena `formal-styles.tex:7` sudah menerapkan `\gayaisitabel` pada `longtable`.
- **Tindakan yang disarankan.** Terapkan format Gaya A secara penuh: gunakan `\formaltablesetup{3}` dengan lebar kolom berbasis `\formaltablewidth`, tambahkan `\judullanjutan{3}{tab-3.3}` di `\endhead` dan `\bottomrule\endlastfoot`, gunakan `\formalrowsep` antarbaris data, serta hapus `\\[0.4em]` pada baris terakhir dan hapus `\small\singlespacing`.

### m2. Judul (caption) Gambar 3.1 dan Tabel 3.2 lebih luas daripada cakupan teknis naskah

- **Lokasi.** `Project/b3-bab3.tex:177` dan `:188`; pembanding `:105`, `:140–141`, dan `Project/b1-bab1.tex:56`.
- **Observasi.** Naskah (`:105`) dan kotak akibat (`:141`) telah membatasi objek pada risiko teknis penelusuran dokumen dan kelengkapan/keterlacakan jawaban, tetapi kedua judul masih berbunyi *"analisis sebab-akibat pelayanan informasi akademik"*. Pada Daftar Gambar dan Daftar Tabel, rumusan ini dapat terbaca sebagai evaluasi akar masalah pelayanan administratif secara luas.
- **Tindakan yang disarankan.** Persempit kedua judul agar berdiri sendiri dan sesuai lingkup, misalnya *"Diagram \emph{fishbone} analisis sebab-akibat risiko penelusuran informasi akademik."* (`:177`) dan *"Analisis sebab-akibat risiko penelusuran informasi akademik."* (`:188`).

### m3. Ketidakkonsistenan kapitalisasi rujukan gambar, nama faktor ketiga, dan cakupan sebaran ketentuan

- **Lokasi.** `Project/b3-bab3.tex:108`, `:134`, `:153`, `:199`, dan `:201`; pembanding `Project/untouch/xx-preambles.tex:251–254`.
- **Observasi.** (a) `:108` memakai `\figref{fig-3.3}` yang menghasilkan huruf kecil *"gambar 3.1"*, berbeda dari seluruh Bab I, II, IV, dan V yang konsisten memakai kapital *"Gambar~\ref{...}"* / *"Tabel~\ref{...}"* di tengah kalimat (dan `:182` sendiri memakai `\Tabref{tab-3.3}`). (b) Kotak diagram `:134` menulis *"Bahasa dan konteks"*, sedangkan `:108`, `:201`, `:209`, dan `:305` menulis *"Bahasa dan konteks pertanyaan"*. (c) Cabang `:153` menulis *"Ketentuan tersebar antardokumen"*, sedangkan Tabel 3.2 `:199` menulis *"tersebar di beberapa bagian dokumen"* (bandingkan `:303` yang menulis *"beberapa bagian atau sumber"*).
- **Tindakan yang disarankan.** Ubah `\figref{fig-3.3}` menjadi `\Figref{fig-3.3}` (atau `Gambar~\ref{fig-3.3}`), lengkapi `:134` menjadi `Bahasa dan konteks\\pertanyaan`, dan selaraskan istilah pada `:153` dan `:199` (misalnya *"Ketentuan tersebar\\antarbagian/dokumen"*).

### m4. Penamaan label numerik lama dan potensi jeda halaman akibat `samepage`

- **Lokasi.** `Project/b3-bab3.tex:107–180`, `:178`, dan `:188`; pembanding `.oleafly/build/b3-bab3.aux:15–24`.
- **Observasi.** Label `\label{fig-3.3}` (`:178`) dan `\label{tab-3.3}` (`:188`) tampil di PDF sebagai **Gambar 3.1** dan **Tabel 3.2**. Nomor cetak sudah otomatis benar, tetapi nama label numerik yang bergeser dapat membingungkan saat penyuntingan (berbeda dari label semantik seperti `tab:b3-tahapan` di `:66` atau `fig:b4-...` di Bab IV). Selain itu, `b3-bab3.aux:15–24` menunjukkan Subbab 3.2.1 dimulai di halaman `3-4`, sedangkan blok `\begin{samepage}...\begin{figure}[H]...\end{samepage}` (`:107–180`) mendorong paragraf kedua dan Gambar 3.1 ke halaman `3-5`, yang berisiko meninggalkan ruang kosong di bawah halaman `3-4`.
- **Tindakan yang disarankan.** Pertimbangkan pembaruan label ke bentuk semantik (`fig:b3-sebab-akibat`, `tab:b3-sebab-akibat`) beserta rujukannya di `b3-bab3.tex`, dan periksa keseimbangan halaman `3-4` secara visual setelah Subbab 3.1 selesai direvisi.

## Catatan per baris

| Berkas | Baris | Petikan | Isu atau catatan | Saran | Keparahan |
| --- | ---: | --- | --- | --- | --- |
| `Project/b3-bab3.tex` | 105 | *"Analisis dokumen akademik dan studi literatur digunakan..."* | Tidak ada sitasi pustaka maupun contoh dokumen IF Unpas yang dapat ditelusuri; status analitis (tanpa survei) belum ditegaskan. | Tautkan ke literatur Bab II (`ref-3`, `ref-5`, `ref-13`, `ref-14`, `ref-20`), tambahkan contoh dokumen atau skenario analitis, dan tegaskan sifat analitis pemetaan. | major |
| `Project/b3-bab3.tex` | 107 | `\begin{samepage}` | Memaksa paragraf kedua dan Gambar 3.1 pindah bersama ke halaman `3-5`, berpotensi menyisakan ruang kosong di `3-4`. | Evaluasi ulang tata letak halaman `3-4` setelah revisi Subbab 3.1; gunakan `[htbp]` bila lebih seimbang. | minor |
| `Project/b3-bab3.tex` | 108 | `pada \figref{fig-3.3}` | Menghasilkan huruf kecil *"gambar 3.1"*, tidak konsisten dengan konvensi kapital *"Gambar ... / Tabel ..."* di Bab I, II, IV, dan V. | Ganti ke `\Figref{fig-3.3}` atau `Gambar~\ref{fig-3.3}`. | minor |
| `Project/b3-bab3.tex` | 134 | `{Bahasa dan konteks}` | Hilang kata *"pertanyaan"*, tidak seragam dengan `:108`, `:201`, `:209`, dan `:305`. | Ubah menjadi `{Bahasa dan konteks\\pertanyaan}`. | minor |
| `Project/b3-bab3.tex` | 141 | *"sulit ditelusuri sumbernya"* | Risiko keterlacakan tercantum di kotak akibat, tetapi tidak mempunyai cabang penyebab khusus pada enam sub-sebab diagram. | Tambahkan penyebab keterlacakan sumber secara eksplisit pada cabang *Metode penelusuran*. | major |
| `Project/b3-bab3.tex` | 153 | `{Ketentuan tersebar\\antardokumen}` | Menyebut *"antardokumen"*, sedangkan Tabel 3.2 `:199` menyebut *"beberapa bagian dokumen"*. | Selaraskan cakupan (antarbagian/antardokumen) antara diagram dan tabel. | minor |
| `Project/b3-bab3.tex` | 156 | `{Penyajian dalam\\paragraf dan tabel}` | Karakteristik format yang netral tanpa menyatakan mekanisme mengapa tabel memicu risiko ketidaklengkapan. | Perjelas kondisi bermasalahnya (mis. syarat/pengecualian terpisah antara paragraf dan tabel). | major |
| `Project/b3-bab3.tex` | 165 | `{Pertanyaan lanjutan\\bergantung konteks}` | Kehilangan konteks pada `:201` merupakan gejala pencarian kata kunci lepas/*chatbot* tanpa memori, bukan pembacaan manual (`:171`, `:200`). | Bedakan dan konsistenkan kerangka acuan antara pencarian manual dan pencarian berbasis kueri lepas. | major |
| `Project/b3-bab3.tex` | 174 | `{Ketentuan terkait\\dibaca bersama}` | Bernada kebutuhan/solusi (arah kausal terbalik) dan tumpang tindih dengan `:153`. | Ganti dengan kondisi hambatan nyata, misalnya penelusuran rujukan silang atau lokasi sumber secara manual. | major |
| `Project/b3-bab3.tex` | 177 | *"pelayanan informasi akademik."* | Judul gambar terlalu luas dibandingkan lingkup teknis `:105` dan kotak akibat `:141`. | Persempit ke risiko penelusuran/kelengkapan informasi akademik. | minor |
| `Project/b3-bab3.tex` | 178 | `\label{fig-3.3}` | Tampil sebagai Gambar 3.1; nomor otomatis benar tetapi nama label numerik tidak cocok. | Pertimbangkan label semantik (`fig:b3-sebab-akibat`) saat revisi. | note |
| `Project/b3-bab3.tex` | 185 | `\small` dan `\singlespacing` | Redundan terhadap `\gayaisitabel` pada `formal-styles.tex:7` dan belum memakai `\formaltablesetup{3}`. | Terapkan Gaya A secara penuh seperti Bab II, IV, V, dan Lampiran. | minor |
| `Project/b3-bab3.tex` | 187 | `...0.217620\linewidth-2\tabcolsep...` | Mengurangkan `6\tabcolsep` pada tabel `@{}` tiga kolom (`4\tabcolsep`), membuat lebar tabel `12 pt` lebih sempit dari `\linewidth`. | Gunakan `\formaltablesetup{3}` dan lebar kolom berbasis `\formaltablewidth`. | minor |
| `Project/b3-bab3.tex` | 188 | *"pelayanan informasi akademik."* | Judul tabel terlalu luas dibanding cakupan teknis; `\label{tab-3.3}` tampil sebagai Tabel 3.2. | Persempit judul ke risiko penelusuran informasi akademik; selaraskan penamaan label jika perlu. | minor |
| `Project/b3-bab3.tex` | 193 | `\endhead` tanpa `\judullanjutan` | Jika tabel terpotong antarhalaman, keterangan *"Tabel 3.2 (lanjutan)"* tidak muncul. | Tambahkan `\judullanjutan{3}{tab-3.3}` dan `\endfoot\bottomrule\endlastfoot`. | minor |
| `Project/b3-bab3.tex` | 199 | *"Ketentuan yang saling berkaitan..."* | Tidak ada contoh dokumen lokal, tidak menjelaskan mekanisme risiko tabel, dan tidak menyebut keterbatasan cakupan/edisi dokumen (`b1-bab1.tex:27–28`). | Tambahkan mekanisme risiko tabel, aspek edisi/cakupan dokumen, dan contoh dokumen/skenario. | major |
| `Project/b3-bab3.tex` | 200 | *"Penelusuran secara manual..."* | Pelaku tidak eksplisit dan tumpang tindih dengan risiko parsial di `:199`; aspek keterlacakan sumber baru disebut sekilas. | Perjelas pelaku dan fokuskan pada keterbatasan pencarian kata kunci/manual serta pelacakan lokasi sumber. | major |
| `Project/b3-bab3.tex` | 201 | `...memahami pertanyaan. \\[0.4em]` | `\\[0.4em]` pada baris terakhir menambah ruang kosong sebelum `\bottomrule`; ketiadaan bukti (`b3-bab3.tex:310`) belum dipetakan. | Ganti dengan `\formalrowsep` antarbaris (tanpa tambahan jarak di baris terakhir) dan lengkapi rantai masalah ke 3.2.2. | minor |
| `Project/b3-bab3.tex` | 206 | *"Risiko tersebut menjadi dasar..."* | Sintesis akhir tidak menyebut penanganan ketiadaan bukti/edisi dokumen, struktur tabel, maupun verifikasi dukungan sitasi (`b1-bab1.tex:27–29`, `b3-bab3.tex:310`). | Lengkapi rangkuman kebutuhan desain agar selaras dengan 3.2.2 dan Bab IV. | major |

## Penilaian deskriptif

Skala lokal 1–5 ini merupakan umpan balik pengembangan khusus untuk Subbab 3.2.1 (`1` = belum didukung, `3` = sebagian didukung, `5` = didukung lengkap dan dapat ditelusuri). Nilai ini bukan penilaian akademik, bukan peringkat, dan tidak disertai keputusan terima/tolak.

| Dimensi | Skor | Dasar |
| --- | --- | --- |
| Pertanyaan dan lingkup | 3/5 | `b3-bab3.tex:105` dan `:141` sudah membatasi fokus pada risiko teknis, tetapi judul `:177`/`:188` terlalu luas dan masalah ketiadaan bukti/edisi dari `b1-bab1.tex:27–28` belum tercakup. |
| Landasan literatur dan kontribusi | 2/5 | `b3-bab3.tex:105` mengklaim dasar studi literatur, namun `:103–207` tidak memuat satu pun sitasi atau tautan ke kajian Bab II (`ref-3`, `ref-5`, `ref-13`, `ref-14`, `ref-20`). |
| Kesesuaian metode dan rancangan | 3/5 | Pemetaan tiga faktor (`:108`, `:199–201`) tersambung rapi ke 3.2.2, tetapi cabang `:156`, `:165`, `:171`, dan `:174` masih mencampurkan level analisis dan memuat sebab yang terbalik/netral. |
| Analisis, klaim, dan ketidakpastian | 3/5 | Modalitas risiko pada `:105`, `:141`, dan `:199–201` terjaga tanpa klaim empiris berlebih, namun mekanisme risiko tabel dan keterlacakan sumber belum diuraikan secara memadai. |
| Transparansi, integritas, dan keterulangan | 2/5 | Klaim analisis dokumen Prodi Teknik Informatika Unpas pada `:105` belum disertai identitas dokumen, edisi, lokasi ketentuan, atau penandaan skenario analitis yang dapat diperiksa. |

Pola skor menunjukkan bahwa struktur dasar Subbab 3.2.1 sudah layak dipertahankan, tetapi penelusuran dasar literatur/dokumen dan ketajaman logika sebab-akibat perlu diperkuat agar rantai argumen menuju 3.2.2 dan Bab IV utuh.

## Pedoman pelaporan

Subbab ini merupakan analisis perumusan masalah untuk perancangan dan evaluasi teknis prototipe perangkat lunak berbasis RAG. Pedoman studi klinis, epidemiologi, hewan, atau tinjauan sistematis (CONSORT, STROBE, PRISMA, ARRIVE) tidak berlaku; penilaian mengikuti konsistensi logika kausal, ketertelusuran klaim ke sumber/literatur, keselarasan lintas bab, dan konsistensi format naskah.

## Batas pemeriksaan

- Telaah difokuskan pada Subbab 3.2.1 (`Project/b3-bab3.tex:103–207`), dengan Bab I, II, Subbab 3.2.2, Bab IV, dan Bab V digunakan sebagai pembanding konsistensi.
- Pemeriksaan tampilan halaman PDF terbatas pada log kompilasi (`.oleafly/build/oleafly-build.json`, `_oleafly_entry.log`), data tata letak/nomor otomatis (`.oleafly/build/b3-bab3.aux`), dan perhitungan geometri koordinat TikZ secara analitis; rasterisasi piksel halaman `3-4` dan `3-5` dari PDF tidak dapat dijalankan karena perangkat perender PDF (seperti PyMuPDF, `pdftoppm`, atau Ghostscript) tidak tersedia di lingkungan terminal ini.
- Inventaris korpus dokumen akademik final belum tersedia di naskah (`Project/b5-evaluasi.tex:9` masih `[ISI]`), sehingga kesesuaian isi contoh dokumen lokal dengan berkas sumber asli belum dapat diverifikasi.
- Tidak ada berkas naskah pada `Project/` yang diubah selama telaah ini; satu-satunya berkas yang dibuat adalah laporan ini (`review/report-3-2-1.md`).
