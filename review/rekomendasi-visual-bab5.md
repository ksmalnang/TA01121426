# Review peluang visualisasi Bab V

Tanggal: 29 November 2026. Lingkup: penyajian visual Bab V berdasarkan `Project/b5-bab5.tex`, PDF terakhir yang berhasil dikompilasi, serta visual Bab IV sebagai pembanding. Review ini tidak mengubah sumber naskah atau membuat gambar final.

## Temuan utama

Bab V saat ini memuat empat tabel, tiga petikan kode, dan belum memuat lingkungan gambar. Tabel perangkat, paket, pemetaan modul, dan hasil pengujian sudah memberikan jeda pada Subbab 5.1, 5.2, dan 5.8. Bagian 5.3–5.7 lebih membutuhkan visual karena uraian dominan menjelaskan hubungan data, urutan proses, pilihan jalur, dan perubahan keadaan. Halaman PDF 73–80, khususnya 76–78, memperlihatkan kepadatan tersebut.

Paket yang disarankan adalah enam visual utama, dengan tiga prioritas pertama: pemetaan chunk ke halaman, perbedaan strategi pencarian, dan contoh hubungan jawaban dengan sitasi. Setiap visual perlu mengambil alih penjelasan tertentu dari paragraf. Penambahan gambar sambil mempertahankan seluruh pengulangan teks akan memperpanjang bab tanpa cukup mengurangi beban baca.

Bab IV sudah memiliki diagram arsitektur serta sequence diagram unggah dan percakapan. Visual baru Bab V sebaiknya memperinci implementasi dan keluaran yang belum terlihat pada gambar tersebut.

## Enam visual utama

| ID | Lokasi sumber | Bentuk yang disarankan | Pertanyaan pembaca yang dijawab | Prioritas |
| --- | --- | --- | --- | --- |
| V1 | `Project/b5-bab5.tex:119`–`:138`, Subbab 5.3.2 | Ilustrasi rentang halaman, potongan, overlap, dan metadata sumber | Bagaimana potongan teks tetap terhubung ke halaman asalnya? | Paling tinggi |
| V2 | `Project/b5-bab5.tex:152`–`:165`, Subbab 5.4.1 | Graf eksekusi LangGraph yang mengikuti simpul kode | Apa yang dijalankan untuk pertanyaan dokumen, sapaan, bukti kosong, dan kesalahan? | Tinggi |
| V3 | `Project/b5-bab5.tex:179`–`:193`, Subbab 5.5 | Diagram tiga jalur alternatif retrieval | Apa perbedaan similarity, RRF, dan reranker, serta kapan konteks tambahan masuk? | Paling tinggi |
| V4 | `Project/b5-bab5.tex:199`–`:211`, Subbab 5.6 | Panel jawaban dan metadata sitasi yang diberi anotasi | Bagaimana penanda dalam jawaban terhubung ke petikan serta identitas sumber? | Paling tinggi |
| V5 | `Project/b5-bab5.tex:233`–`:237`, Subbab 5.7.2 | Diagram keadaan proses dengan garis waktu peristiwa | Bagaimana streaming berakhir, bagaimana pembatalan bekerja, dan titik waktu apa yang dicatat? | Tinggi |
| V6 | `Project/b5-bab5.tex:249`–`:251`, Subbab 5.8.1 | Diagram batas pengujian API dan dependensi pengganti | Bagian mana yang benar-benar dieksekusi dan bagian mana yang dikendalikan oleh pengujian? | Tinggi |

### V1. Ilustrasi chunk, overlap, dan keterlacakan halaman

**Tempat:** setelah pengantar Subbab 5.3.2, dekat paragraf baris 121.

**Isi visual:** dua atau tiga halaman sumber disusun sebagai pita teks dengan batas halaman yang jelas. Di bawahnya, tampilkan potongan yang berada pada satu halaman dan potongan yang melintasi batas halaman. Hubungkan potongan ke metadata ringkas: identitas dokumen, identitas potongan, rentang karakter, dan daftar halaman. Tandai area overlap menggunakan arsiran serta label.

**Nilai bagi pembaca:** hubungan rentang karakter dan halaman lebih mudah dilihat daripada dibaca dari daftar atribut payload. Contoh ini juga menjelaskan mengapa lokasi perlu dipertahankan ketika suatu kalimat muncul berulang.

**Pemadatan teks:** ringkas uraian baris 121 dan 136 menjadi satu paragraf yang menunjuk bagian penting gambar. Kode 5.1 dapat dipersingkat atau ditempatkan di lampiran jika informasi atributnya sudah tergambar. Pertahankan uraian batas pemetaan ketika status halaman tidak tersedia.

**Ketelitian:** beri label sebagai ilustrasi skematis bila tidak menggunakan dokumen aktual. Angka 1.024 token adalah batas maksimum dan 128 token adalah target overlap; gambar tidak boleh mengesankan bahwa semua chunk berukuran sama atau semua overlap tepat 128 token. Gambar menjelaskan pemetaan pada pengindeks. Konversi halaman pada pembentuk sitasi tetap menjadi temuan terbuka N-01b.

**Usulan caption:** “Pemetaan rentang teks dan potongan terhadap halaman sumber pada pengindeksan dokumen.”

### V2. Graf eksekusi percakapan sesuai implementasi

**Tempat:** setelah paragraf pengantar baris 152.

**Isi visual:** tampilkan simpul `router_node`, `retrieve`, `generate_response`, `fallback_response`, dan `handle_error`, dengan kondisi pada panah serta keadaan akhir. Nama simpul mengikuti `src/graphs/workflow.py`. Cabang bukti kosong harus memperlihatkan bahwa `fallback_response` diteruskan ke `generate_response` pada implementasi yang diperiksa.

**Nilai bagi pembaca:** Kode 5.2 hanya memperlihatkan keputusan awal. Graf dapat sekaligus menjelaskan jalur respons umum, pencarian, bukti kosong, dan kesalahan yang tersebar pada beberapa paragraf.

**Pemadatan teks:** graf dapat menggantikan Kode 5.2 dan sebagian uraian baris 163–165. Sisakan penjelasan singkat mengenai mekanisme klasifikasi dan alasan pemilihan jalur. Rincian klasifikasi kata kunci/Jev/LLM dapat tetap berada dalam paragraf bila memasukkannya membuat graf terlalu padat.

**Ketelitian:** pengolahan unggah, OCR, dan pengindeksan tidak dimasukkan sebagai simpul percakapan. Diagram ini berbeda dari arsitektur Bab IV karena menunjukkan simpul eksekusi dan kondisi perpindahannya.

**Usulan caption:** “Graf eksekusi percakapan PASsistant beserta jalur bukti kosong dan penanganan kesalahan.”

### V3. Perbandingan tiga strategi retrieval

**Tempat:** setelah paragraf yang memperkenalkan tiga strategi pada baris 181.

**Isi visual:** gunakan tiga lajur yang sejajar. Awalnya adalah kueri yang sudah disiapkan; setiap lajur memperlihatkan tahapan strategi yang berbeda. Similarity menunjukkan pencarian semantik; RRF menunjukkan pencarian semantik dan BM25 yang digabung melalui peringkat; reranker menunjukkan pembentukan kandidat, penilaian ulang, pemilihan potongan utama, lalu penambahan tetangga jika digunakan. Tampilkan potongan utama dan konteks akhir sebagai dua kelompok yang berbeda.

**Nilai bagi pembaca:** perbedaan strategi, arti top-k, dan penambahan tetangga saat ini dijelaskan melalui beberapa paragraf berturut-turut. Diagram perbandingan menjadikan perbedaan itu terlihat langsung.

**Pemadatan teks:** ringkas baris 181–185 menjadi satu paragraf perbandingan dan satu paragraf tentang batas penafsiran skor. Jelaskan cache serta perluasan graf pada paragraf berikutnya; keduanya tidak harus dimasukkan ke gambar yang sama.

**Ketelitian:** tulis “alternatif strategi sesuai konfigurasi” agar tiga lajur tidak terbaca sebagai tiga proses yang selalu dijalankan bersamaan. Penambahan tetangga ditempelkan pada jalur reranker. Jika Neo4j ikut ditampilkan, beri penanda opsional dan jelaskan bahwa fitur tidak aktif pada nilai bawaan. Besarnya skor antarlajur tidak digambarkan sebagai probabilitas yang setara. Diagram menunjukkan mekanisme, tanpa memberi peringkat keberhasilan strategi.

**Usulan caption:** “Perbedaan jalur pemilihan bukti pada strategi similarity, RRF, dan reranker.”

### V4. Contoh jawaban dan sitasi dengan anotasi

**Tempat:** dekat pengantar Subbab 5.6.2, baris 207.

**Isi visual:** satu panel menampilkan jawaban pendek dengan penanda [1] dan [2]. Panel di sebelahnya memperlihatkan metadata sitasi dan petikan yang bersesuaian. Garis penghubung menjelaskan nomor sitasi, identitas dokumen, identitas potongan, halaman bila tersedia, serta penanda `is_cited`. Tampilkan kandidat sumber yang tidak dikutip hanya jika perbedaannya menjadi pokok pembahasan.

**Nilai bagi pembaca:** contoh tersebut memperlihatkan produk implementasi yang belum terlihat dalam bab sekarang. Pembaca dapat memahami perbedaan antara teks jawaban, penanda sitasi, dan daftar metadata tanpa harus membayangkan struktur respons.

**Pemadatan teks:** ringkas uraian baris 207–209 menjadi penjelasan singkat tentang hubungan yang ditandai pada gambar. Pertahankan satu kalimat bahwa kecocokan nomor dan metadata belum membuktikan dukungan semantik terhadap klaim.

**Ketelitian:** bahan yang dapat digunakan sekarang adalah fixture pengujian yang sudah tersedia, dengan label jelas sebagai contoh simulasi. Screenshot respons aplikasi atau Telegram digunakan setelah keluaran benar-benar ditangkap. Contoh keluaran model nyata memerlukan rekaman yang sesuai dan pemeriksaan terhadap sumbernya. Nomor halaman pada contoh harus mengikuti hasil aktual atau diberi label sebagai struktur yang diharapkan; masalah halaman yang sudah diketahui tidak boleh tersamarkan oleh gambar.

**Usulan caption:** “Hubungan penanda jawaban dan metadata sitasi pada contoh keluaran pengujian terkendali.”

### V5. Siklus proses streaming dan pembatalan

**Tempat:** di Subbab 5.7.2 setelah pengantar baris 233.

**Isi visual:** panel pertama menunjukkan proses aktif yang dapat berakhir sebagai selesai, gagal, atau dibatalkan. Panel kedua berupa garis waktu ringkas: permintaan diterima, proses dimulai, peristiwa status, teks pertama, dan status akhir. Tandai batas waktu keseluruhan serta keluaran pertama internal. Bila waktu penerimaan klien ditambahkan, gambarkan sebagai titik ukur berbeda.

**Nilai bagi pembaca:** aturan status akhir, pengenal proses, pembatalan kooperatif, dan pengukuran waktu saat ini dikemas dalam paragraf panjang. Visual dapat memisahkan perubahan keadaan dari penjelasan waktunya.

**Pemadatan teks:** ringkas baris 233–237 dengan merujuk cabang serta penanda waktu pada gambar. Pertahankan batas replay dalam memori dan penjelasan bahwa pekerjaan di penyedia eksternal dapat selesai setelah proses pengguna dibatalkan.

**Ketelitian:** hasil terlambat dari pekerjaan yang dibatalkan tidak boleh digambarkan berubah menjadi status selesai pada proses tersebut. Gunakan penanda waktu simbolik jika tidak ada rekaman pengukuran yang disajikan. Nilai waktu simulasi dalam uji telemetry harus diberi label simulasi bila dipakai sebagai contoh.

**Usulan caption:** “Status akhir proses percakapan dan titik pencatatan waktu pada keluaran bertahap.”

### V6. Batas eksekusi pada pengujian API

**Tempat:** setelah paragraf tentang penggantian dependensi pada baris 251.

**Isi visual:** tampilkan permintaan HTTPX melalui ASGI ke rute aplikasi, validasi, pengelolaan proses, dan respons. Gunakan batas serta legenda untuk membedakan komponen aplikasi yang dieksekusi dari dependensi OCR, LLM, pengindeksan, atau penyimpanan yang diganti sesuai kasus. Nama komponen pengganti harus mengikuti fixture yang dipilih sebagai contoh.

**Nilai bagi pembaca:** gambar akan membuat cakupan bukti lokal lebih cepat dipahami. Ini juga membantu menjelaskan hubungan antara 282 kasus lulus dan pemeriksaan penerimaan yang masih terbuka.

**Pemadatan teks:** uraian baris 249–251 dapat dipadatkan menjadi lingkup pemilihan kasus dan satu paragraf interpretasi gambar. Perintah serta rincian pelaksanaan tetap di Lampiran A.

**Ketelitian:** jangan menggambarkan seluruh dependensi selalu diganti dengan cara yang sama pada setiap kasus. Sebutkan bahwa gambar adalah contoh susunan pengujian API, sedangkan pengujian unit mempunyai batas masing-masing. Diagram ini tidak menjadi klaim kelulusan integrasi infrastruktur nyata.

**Usulan caption:** “Batas komponen aplikasi dan dependensi pengganti pada contoh pengujian API melalui ASGI.”

## Kandidat tambahan bila masih diperlukan

| Lokasi | Kandidat | Kapan layak dipakai |
| --- | --- | --- |
| `Project/b5-bab5.tex:169`–`:173`, Subbab 5.4.2 | Contoh dua giliran yang menampilkan pesan, kueri mandiri, dan bukti yang dipakai kembali | Jika pengelolaan konteks menjadi aspek utama kontribusi atau pembaca masih sulit mengikuti uraian sesi setelah V2. Pisahkan contoh rujukan lanjutan dari pergantian topik; beri label simulasi bila dibuat dari fixture. |
| `Project/b5-bab5.tex:142`–`:146`, Subbab 5.3.3 | Swimlane pengindeksan ulang dan penghapusan | Jika ingin menonjolkan urutan persiapan vektor, penguncian, perubahan indeks, invalidasi cache, dan sinkronisasi graf. Penghapusan indeks lama dan penulisan baru tidak boleh digambarkan atomik tanpa bukti transaksi. |
| `Project/b5-bab5.tex:283`, Subbab 5.8.3 | Matriks status ringkas dengan simbol T/B/P dan rujukan ke pemeriksaan lampiran | Jika pembaca membutuhkan ringkasan capaian dalam badan bab. Pertahankan status per aspek; T pada komponen dan P pada alur halaman tidak digabung menjadi satu tanda lulus untuk KNF-01. |

Kandidat tambahan tidak perlu dimasukkan seluruhnya. Pilih berdasarkan ruang dan peran masing-masing penjelasan. Matriks lampiran yang sudah rinci tetap menjadi sumber keputusan.

## Visual untuk Subbab 5.9–5.10 setelah data tersedia

Subbab 5.9 dan 5.10 saat ini masih berupa kerangka. Bentuk berikut dapat disiapkan sebagai rencana penyajian, tetapi grafik hasil belum dapat diisi dari rekaman 282 uji perangkat lunak.

| Bagian | Visual yang sesuai | Data minimum yang diperlukan |
| --- | --- | --- |
| 5.9.1 Korpus dan data evaluasi | Tabel inventaris korpus dan komposisi kategori pertanyaan | Identitas/edisi dokumen, cakupan, jumlah pertanyaan, pembagian kategori, dan versi data. |
| 5.9.3 Hasil pencarian bukti | Titik skor per pertanyaan; perbandingan berpasangan potongan utama dan konteks akhir | Rentang bukti rujukan, hasil retrieval, k aktif, asal konteks tambahan, serta hasil per pertanyaan. Bedakan metrik untuk potongan utama dari cakupan setelah perluasan. |
| 5.9.4 Kualitas jawaban | Plot distribusi dengan titik pengamatan untuk setiap metrik | Skor tiap pertanyaan, jumlah yang berhasil dinilai, kegagalan penilaian, serta konfigurasi penilai. |
| 5.9.5 Sitasi | Contoh klaim–petikan dengan anotasi dan matriks hasil penilaian dukungan | Teks klaim, sumber yang dikutip, hasil penilaian, dan alasan untuk kasus yang tidak dapat dinilai. |
| 5.9.6 Bukti tidak memadai dan percakapan lanjutan | Matriks kondisi dan hasil, disertai contoh percakapan | Kasus lengkap/parsial/kosong, ambigu/tanpa riwayat/topik baru, keputusan aktual, dan denominator setiap kelompok. |
| 5.10.2 Perbandingan konfigurasi | Grafik berpasangan atau selisih per pertanyaan | Pertanyaan yang sama pada konfigurasi yang dibandingkan, dengan semua perubahan kondisi dicatat. |
| 5.10.3 Analisis kesalahan | Contoh kasus dengan anotasi lokasi kegagalan; diagram batang kategori bila jumlah kasus memadai | Kategori yang didefinisikan, keputusan pengelompokan, jumlah kasus, serta aturan untuk kasus dengan beberapa jenis kesalahan. |
| 5.10.4 Waktu respons | Titik pengukuran atau boxplot menurut kanal, cache, dan beban | Pengamatan waktu layanan yang sebenarnya, jumlah pengulangan, status proses, dan kondisi uji. Durasi pytest tidak dipakai sebagai waktu respons. |

## Bagian yang cukup dipertahankan dan prinsip pemadatan

- Tabel lingkungan dan versi pada 5.1 sudah cocok dengan jenis informasinya. Diagram tambahan untuk daftar paket akan memberi sedikit manfaat.
- Tabel pemetaan modul pada 5.2 tetap berguna untuk mencari lokasi implementasi. Diagram arsitektur umum dapat dirujuk dari Bab IV.
- Tabel 5.4 cukup untuk menyampaikan 200 unit dan 82 API yang lulus. Diagram pai atau indikator “100% lulus” akan mengulang informasi dan belum menjelaskan ketercapaian kebutuhan.
- Prioritaskan gambar yang mempunyai satu pesan utama. Pecah panel hanya jika hubungan antarpanel memang diperlukan; rincian cache, graf, sesi, dan semua strategi tidak perlu dipaksakan ke satu gambar besar.
- Setiap gambar didahului pengantar singkat dan diikuti interpretasi serta batasnya. Narasi yang hanya menyebut ulang setiap kotak atau panah dapat dihapus saat revisi.
- Caption menjelaskan apa yang perlu diperhatikan. Gunakan sumber yang jelas untuk contoh keluaran, dan bedakan ilustrasi, fixture pengujian, serta hasil layanan nyata.
- Untuk naskah ini, diagram terstruktur dapat dibuat sebagai TikZ yang dapat diedit dan mengikuti tipografi dokumen. Screenshot cocok untuk bukti antarmuka atau keluaran aktual. Grafik hasil dibuat dari data evaluasi yang tersimpan. Hindari mengubah semua jenis informasi menjadi gambar raster.

## Dasar dan batas review

Sumber Bab V dibaca sampai kerangka Subbab 5.10. Visual arsitektur serta dua sequence diagram Bab IV diperiksa untuk menghindari pengulangan. PDF terakhir memiliki 100 halaman dan status build berhasil tanpa error; halaman PDF 73–80 dirender ulang untuk menilai kepadatan penyajian. Review ini berfokus pada kecocokan bentuk visual dan kesempatan pemadatan. Belum ada gambar baru yang dimasukkan, pengujian aplikasi baru, atau klaim hasil evaluasi tambahan.
