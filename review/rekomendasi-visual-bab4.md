# Review peluang visualisasi Bab IV

Tanggal: 29 November 2026. Fokus: mengurangi kepadatan teks melalui visual yang menjelaskan hubungan, urutan, dan keputusan. Sumber yang diperiksa: `Project/b4-bab4.tex`, `Project/b4-skenario-tambahan.tex`, `Project/b4-rancangan.tex`, dua sumber TikZ Bab IV, dua gambar sequence, serta PDF hasil kompilasi terbaru. Visual Bab V diperiksa sebagai pembanding agar rekomendasi antarbab saling melengkapi. Sumber naskah tidak diubah.

## Temuan utama

Bab IV menempati halaman PDF 47–68, dengan nomor halaman cetak 34–55. Bab ini memiliki empat gambar dan dua belas tabel. Seluruh gambar terkumpul pada Subbab 4.2–4.3, di halaman PDF 51 dan 55–57. Pembahasan setelah diagram arsitektur sampai akhir bab tidak mempunyai diagram baru. Kepadatan paling terasa pada Subbab 4.5, 4.6, dan 4.7.3–4.7.4, yang menguraikan proses dan hubungan melalui paragraf berturut-turut.

Rekomendasi utama adalah empat diagram baru pada Subbab 4.4, 4.5, 4.6, dan 4.7.3. Dua pilihan tambahan berupa matriks ringkas dapat membantu Subbab 4.3.1 dan 4.6.3. Setiap visual perlu mengambil alih sebagian penjelasan teks. Paragraf pendamping cukup menjelaskan alasan perancangan, aturan penting, dan keterbatasan yang tidak terbaca langsung dari gambar.

## Bagian yang sudah membantu pembaca

- Diagram *use case* pada `Project/b4-bab4.tex:114` sudah memperlihatkan pembagian dua aktor dan empat fungsi. Tidak diperlukan diagram aktor tambahan.
- Diagram arsitektur pada `Project/b4-rancangan.tex:7` sudah membedakan jalur percakapan dan pengolahan sumber, penyimpanan, serta komponen graf opsional. Diagram arsitektur RAG umum akan banyak mengulang gambar ini.
- Kode KF, KNF, UC, U, dan N pada tabel kebutuhan serta pengujian menyediakan keterlacakan yang berguna. Tabel tersebut tetap menjadi rujukan formal setelah uraian dan penyajiannya dipadatkan.
- Bab V sudah memiliki ilustrasi pemetaan *chunk* ke halaman, graf eksekusi LangGraph, perbandingan strategi *retrieval*, contoh sitasi, diagram *streaming*, dan batas pengujian API. Bab IV dapat berfokus pada rancangan konseptual dan perilaku yang diharapkan.

## Empat diagram yang paling disarankan

| ID | Lokasi | Bentuk | Tujuan | Prioritas |
| --- | --- | --- | --- | --- |
| V1 | Subbab 4.4; `Project/b4-rancangan.tex:45` | Diagram hubungan data konseptual | Memperlihatkan jalur dari dokumen hingga klaim dan sitasi | Tinggi |
| V2 | Subbab 4.5; `Project/b4-rancangan.tex:77` | Diagram aktivitas pengolahan dan pembaruan dokumen | Memperlihatkan tahapan, percabangan kegagalan, dan jalur pengindeksan ulang | Sangat tinggi |
| V3 | Subbab 4.6; `Project/b4-rancangan.tex:91` | Diagram alur keputusan tanya jawab | Menyatukan konteks percakapan, pencarian, dan keluaran yang diharapkan | Sangat tinggi |
| V4 | Subbab 4.7.3; `Project/b4-rancangan.tex:187` | Peta hubungan objek dan metrik evaluasi | Menjelaskan bagian yang dibandingkan oleh masing-masing metrik | Tinggi |

### V1. Hubungan dokumen, potongan, jawaban, dan sitasi

**Dasar teks:** “Model data menghubungkan berkas sumber, hasil OCR, potongan yang dicari, dan sitasi pada jawaban” (`Project/b4-rancangan.tex:47`). Tabel 4.10 menjabarkan atribut setiap objek, tetapi pembaca masih harus menyusun hubungan antardata dari isi kolom. Bagian ini tampak pada halaman cetak 45–46.

**Isi gambar:** susun jalur dokumen sumber → hasil OCR per halaman → *chunk* dan metadata lokasi → konteks jawaban. Hubungkan klaim dalam jawaban dengan sitasi, lalu hubungkan sitasi kembali ke identitas dokumen dan *chunk*. Setiap panah diberi kata kerja, misalnya “diekstraksi menjadi”, “dibagi menjadi”, dan “merujuk ke”. Sesi dan proses dapat menjadi kelompok pendamping yang menghubungkan giliran percakapan dengan jawabannya. Relasi graf, jika ditampilkan, diberi penanda opsional dan keterangan salinan teks pendukung.

**Penempatan:** setelah paragraf pengantar Subbab 4.4 dan sebelum Tabel 4.10. Gambar memperkenalkan hubungan; tabel menjadi kamus atributnya.

**Pemadatan teks:** ringkas kolom “Isi dan hubungan” menjadi identitas atau atribut utama. Hubungan yang sudah terlihat pada panah tidak perlu dijelaskan ulang dalam setiap baris. Pertahankan aturan rentang lintas halaman dan penentuan edisi sumber pada baris 73–75 sebagai aturan perancangan.

**Ketelitian:** gunakan diagram konseptual yang sesuai dengan penyimpanan Qdrant, Neo4j, dan memori proses. Hindari simbol yang mengesankan semua objek disimpan sebagai tabel relasional. Kardinalitas hanya ditambahkan jika maknanya telah ditetapkan. Gambar 5.1 sudah menjelaskan rentang karakter dan *overlap*, sehingga diagram ini cukup menampilkan hubungan antarobjek.

**Usulan judul:** “Hubungan data sumber, konteks, jawaban, dan sitasi pada PASsistant.”

### V2. Alur pengolahan dan pembaruan dokumen

**Dasar teks:** uraian berurutan pada `Project/b4-rancangan.tex:79`–`:89`, termasuk “Jika suatu berkas gagal setelah validasi, sistem melaporkan kegagalan untuk berkas tersebut dan melanjutkan berkas lain” (baris 85). Subbab ini menempati bagian halaman cetak 46–48 dan sepenuhnya berupa paragraf.

**Isi gambar:** gunakan dua panel agar label tetap terbaca.

1. Panel pengindeksan awal: berkas → validasi format/ukuran → OCR per halaman → pencatatan status halaman → pemotongan → *embedding* → penyimpanan vektor dan metadata → status per berkas. Tampilkan penolakan validasi, kegagalan pengolahan berkas, serta peringatan halaman tidak terbaca. Pemrosesan beberapa berkas ditandai dengan perulangan; kegagalan berkas setelah validasi mengarah ke pencatatan hasil berkas tersebut dan kelanjutan berkas lain.
2. Panel pembaruan sumber: permintaan pengindeksan ulang → pemeriksaan *cache* OCR → pemotongan dan pengindeksan ulang jika tersedia, atau permintaan unggah ulang jika tidak tersedia. Tampilkan operasi penghapusan melalui identifikasi dokumen dan penghapusan potongannya. Tandai penguncian per dokumen, pengosongan *cache* pencarian, dan sinkronisasi graf opsional sebagai kontrol pembaruan yang relevan.

**Penempatan:** panel pertama setelah pengantar Subbab 4.5; panel kedua dekat pembahasan pengindeksan ulang dan penghapusan. Apabila dua panel terlalu besar, panel pembaruan dapat menjadi gambar tersendiri pada tahap berikutnya.

**Pemadatan teks:** alihkan urutan kerja pada baris 79, 83, dan 85 ke gambar, kemudian sisakan penjelasan singkat tentang kualitas OCR, parameter pemotongan, dan pengertian status parsial. Baris 87–89 dapat dipadatkan dengan merujuk panel pembaruan, sambil mempertahankan risiko salinan graf tertinggal dan pemeriksaan hasil pencarian setelah penghapusan.

**Ketelitian:** diagram aktivitas ini menjelaskan proses internal dan penanganan kondisi. Gambar 4.3 yang sudah ada tetap berfungsi sebagai pertukaran pesan antarkomponen. Gambar baru perlu memperlihatkan informasi tambahan tersebut agar keduanya saling melengkapi. Status halaman tidak otomatis membuktikan seluruh isi yang diperlukan sudah berhasil diekstraksi.

**Usulan judul:** “Alur pengolahan dokumen dan pembaruan indeks beserta penanganan kegagalannya.”

### V3. Alur keputusan tanya jawab

**Dasar teks:** `Project/b4-rancangan.tex:95`–`:117`. Teks berganti dari rujukan semester, pemilihan jalur, variasi kueri, strategi pencarian, dan perluasan konteks, menuju penyusunan jawaban serta beberapa kondisi akhir. Bagian tersebut memenuhi halaman cetak 48–50 tanpa diagram.

**Isi gambar:** gunakan tiga kelompok proses: penafsiran pertanyaan, penyediaan bukti, dan penyusunan keluaran. Perlihatkan masukan teks dan sesi; penggunaan konteks ketika diperlukan; permintaan klarifikasi ketika rujukan belum jelas; pemilihan respons umum atau pencarian dokumen; pencarian dan pemilihan konteks sebagai satu subproses; serta jawaban bersitasi atau penjelasan keterbatasan bukti. Kegagalan layanan dan pembatalan ditampilkan sebagai kondisi akhir yang berbeda. Pergantian topik ditunjukkan sebagai dasar penafsiran pertanyaan baru.

**Penempatan:** setelah pengantar singkat Subbab 4.6, sebelum Subbab 4.6.1. Diagram menjadi peta untuk tiga subbab setelahnya.

**Pemadatan teks:** ubah pengulangan urutan kerja menjadi rujukan ke gambar. Pertahankan alasan pemakaian konteks, batas jumlah variasi kueri, makna $k$, perbedaan potongan utama dan konteks akhir, serta sifat opsional perluasan graf dan *grounding editor*. Penjelasan rinci tiga strategi dapat tetap singkat dan dilanjutkan oleh Gambar 5.3 pada bab implementasi.

**Ketelitian:** beri keterangan bahwa diagram menggambarkan rancangan perilaku layanan. Cabang bukti lengkap atau parsial merupakan aturan keluaran yang diharapkan dan diperiksa melalui pengujian. Diagram tidak boleh menyatakan bahwa implementasi mempunyai pemeriksa otomatis yang selalu dapat menjamin kecukupan semantik setiap aspek. Gambar 5.2 sudah menampilkan nama simpul LangGraph; diagram Bab IV cukup memakai nama proses konseptual.

**Usulan judul:** “Alur layanan tanya jawab berdasarkan konteks percakapan dan ketersediaan bukti.”

### V4. Peta evaluasi konteks, jawaban, dan sitasi

**Dasar teks:** “Pertama, konteks dinilai terhadap klaim jawaban rujukan. Kedua, klaim jawaban sistem dinilai terhadap konteks ... Ketiga, kesesuaian dan cakupan jawaban dibandingkan dengan rujukan” (`Project/b4-rancangan.tex:191`). Uraian metrik memenuhi bagian halaman cetak 53–54. Pembaca harus mengingat beberapa pasangan objek penilaian sekaligus.

**Isi gambar:** tempatkan lima objek dengan nama yang jelas: rentang bukti rujukan, jawaban rujukan, potongan utama/konteks akhir, jawaban sistem, serta sitasi dan sumber asal. Hubungkan objek yang dibandingkan dengan label metrik:

- Rentang bukti rujukan dan $k$ potongan utama: *Passage Recall*@$k$.
- Klaim jawaban rujukan dan konteks: *Context Recall*.
- Klaim jawaban sistem dan konteks generator: *Faithfulness*.
- Jawaban sistem dan jawaban rujukan: *Factual Correctness*.
- Klaim yang memerlukan bukti dan sitasinya: cakupan sitasi; klaim, petikan, serta halaman asal: ketepatan dukungan sitasi.

Gunakan dua panel jika hubungan terlalu silang: satu panel metrik *retrieval* dan jawaban, satu panel pemeriksaan sitasi. Panah berarti pasangan yang dibandingkan, sehingga legenda perlu menyatakan makna itu.

**Penempatan:** setelah paragraf pembuka Subbab 4.7.3 atau sebelum uraian per metrik.

**Pemadatan teks:** alihkan penjelasan pasangan objek dari baris 191 dan 193 ke gambar. Pertahankan aturan cakupan rentang utuh, penggabungan potongan, penghitungan bukti alternatif, pemisahan konteks akhir, kasus yang tidak dapat dinilai, konfigurasi penilai, serta pelaporan per pertanyaan. Aturan tersebut menentukan validitas penilaian dan tetap perlu dijelaskan dalam teks.

**Ketelitian:** visual ini menjelaskan rancangan pengukuran. Gambar tidak memuat nilai skor, persentase, atau peringkat strategi yang belum dihasilkan. Diagram batas pengujian API pada Bab V menjelaskan lingkup eksekusi tes, sedangkan gambar ini menjelaskan objek penilaian kualitas RAG.

**Usulan judul:** “Hubungan objek dan metrik pada evaluasi konteks, jawaban, dan sitasi.”

## Dua pilihan tambahan

### V5. Matriks kemampuan kanal

**Lokasi:** Subbab 4.3.1, `Project/b4-rancangan.tex:34`–`:39`; Tabel 4.9 pada halaman cetak 44–45.

Tabel saat ini memadukan kemampuan kanal, batas ukuran, pembatasan permintaan, dan pembatalan dalam kolom paragraf. Matriks dengan baris kanal HTTP, SSE, *WebSocket*, dan Telegram serta kolom masukan teks, keluaran bertahap, pembatalan, dan penggunaan sesi akan lebih mudah dipindai. Gunakan “didukung”, “tidak tersedia”, atau tanda dengan legenda. Batas panjang pesan dan berkas dapat dipisahkan menjadi tabel kecil yang tetap menyebutkan layanan tempat batas berlaku.

Pilihan ini dapat menggantikan sebagian penyajian Tabel 4.9. Pertahankan keterangan tentang permintaan pembatalan melalui HTTP terpisah, cakupan pembatasan permintaan, status 422, dan pemisahan layanan unggah sumber. Penyederhanaan tabel harus mempertahankan batas yang berbeda pada tiap kanal.

### V6. Matriks bukti untuk pertanyaan dua aspek

**Lokasi:** Subbab 4.6.3, `Project/b4-rancangan.tex:111` dan `:117`; terkait U-04 pada baris 155.

Gunakan pertanyaan durasi dan biaya cuti yang sudah ada. Buat tiga baris keadaan: bukti kedua aspek tersedia, bukti satu aspek tersedia, dan bukti keduanya tidak tersedia. Kolom menunjukkan dukungan durasi, dukungan biaya, serta perilaku jawaban yang diharapkan. Ini menjelaskan makna bukti parsial secara cepat dan mengurangi pengulangan contoh antara skenario UC-01, rancangan jawaban, dan kasus penerimaan U-04.

Matriks cukup menyatakan ada atau tidaknya dukungan dan tindakan yang diharapkan. Jika memakai kalimat jawaban atau ketentuan akademik tertentu, sumbernya harus diverifikasi terlebih dahulu. Gambar 5.4 sudah menyediakan contoh jawaban beserta metadata sitasi dari *fixture*; matriks Bab IV berfokus pada kecukupan bukti untuk tiap aspek.

## Perbaikan visual yang sudah ada

1. **Perbesar keterbacaan dua *sequence diagram*.** Lokasi: `Project/b4-bab4.tex:233` dan `:239`, Gambar 4.2–4.3, halaman cetak 42–43. Label di dalam kedua PNG jauh lebih kecil daripada teks utama dan keterangan gambar. Gambar perlu digambar ulang sebagai vektor dengan label singkat dan ukuran huruf yang terbaca pada lebar halaman. Jika perlu, pisahkan alur awal dan pertanyaan lanjutan menjadi panel. Mengganti PNG dengan vektor tetap memerlukan penataan ukuran huruf.
2. **Dekatkan diagram dengan pembahasan masing-masing.** Lokasi: `Project/b4-bab4.tex:229`–`:243`. Pada PDF saat ini, judul Subbab 4.3 sudah muncul sebelum Gambar 4.3 di halaman berikutnya. Penataan *float* dan paragraf pengantar dapat diperbaiki supaya dua diagram interaksi selesai dibaca sebelum masuk ke arsitektur.
3. **Pertahankan tabel kebutuhan dan penerimaan yang berfungsi sebagai rujukan.** Lokasi: `Project/b4-bab4.tex:52`, `:83`, `Project/b4-rancangan.tex:141`, dan `:165`. Pemadatan kalimat serta kolom dapat membantu tabel yang terbelah ke halaman berikutnya. Penambahan satu diagram untuk setiap baris kebutuhan akan memperbanyak pengulangan.

## Urutan pengerjaan yang disarankan

1. Buat V2 dan V3 untuk memberi peta proses pada dua bagian paling padat.
2. Tambahkan V1 dan V4 untuk memperjelas hubungan data dan objek evaluasi.
3. Padatkan paragraf yang fungsinya telah diambil alih visual dan perbaiki dua *sequence diagram*.
4. Terapkan V5 atau V6 jika perbandingan kanal dan bukti parsial masih sulit dipindai.

Empat diagram utama dan perbaikan dua gambar lama sudah memberi perubahan yang berarti. Diagram tambahan tentang *overlap*, tiga strategi pencarian, sitasi teknis, dan garis waktu *streaming* dapat dirujuk pada Bab V yang sudah memuatnya.

## Catatan berlokasi

Kategori di bawah menunjukkan prioritas penyajian; kategori ini bukan kesimpulan tentang kesalahan substansi penelitian.

| Berkas | Baris | Petikan | Temuan | Saran | Kategori |
| --- | --- | --- | --- | --- | --- |
| `Project/b4-bab4.tex` | 233 | `4-05-04-1.png` | Label diagram kecil pada halaman cetak 42 | Gambar ulang sebagai vektor dengan label lebih besar | minor |
| `Project/b4-bab4.tex` | 239 | `4-05-04-2.png` | Label diagram kecil; gambar muncul setelah awal Subbab 4.3 | Perbesar label dan rapikan penempatan | minor |
| `Project/b4-rancangan.tex` | 34 | “HTTP percakapan” | Kemampuan kanal bercampur dengan uraian aturan | Pertimbangkan matriks kemampuan dan tabel batas | note |
| `Project/b4-rancangan.tex` | 47 | “Model data menghubungkan berkas sumber ... dan sitasi” | Hubungan data masih tersirat dalam tabel atribut | Tambahkan V1 | note |
| `Project/b4-rancangan.tex` | 79 | “Pengolahan dokumen publik dimulai ...” | Tahapan dan cabang kegagalan dijelaskan dalam enam paragraf | Tambahkan V2 dan padatkan urutan kerja | note |
| `Project/b4-rancangan.tex` | 95 | “Pertanyaan lanjutan ditafsirkan berdasarkan rujukan ...” | Kondisi percakapan dan alur bukti tersebar pada tiga subbab | Tambahkan V3 | note |
| `Project/b4-rancangan.tex` | 111 | “bukti durasi tidak dianggap cukup untuk menyimpulkan biaya” | Contoh kecukupan tiap aspek dapat dibandingkan langsung | Pertimbangkan V6 | note |
| `Project/b4-rancangan.tex` | 191 | “Pertama, konteks dinilai ... Kedua ... Ketiga ...” | Pasangan objek evaluasi memerlukan peta | Tambahkan V4 | note |

## Batas penilaian

Review ini menilai penyajian Bab IV, keterbacaan gambar, dan peluang pemadatan teks. Review ini tidak menilai ulang hasil eksperimen, melakukan audit pustaka, atau menjalankan evaluasi RAG. Pedoman pelaporan uji klinis dan studi epidemiologi tidak berlaku untuk fokus perancangan perangkat lunak ini. Skor ilmiah untuk pertanyaan penelitian, kontribusi pustaka, kesesuaian metode, analisis hasil, dan reproduktibilitas tidak diberikan karena tidak dinilai secara menyeluruh dalam review penyajian ini.

Kompilasi ulang berhasil dengan `ok: true`. Seluruh halaman Bab IV dirender dan diperiksa melalui lembar pratinjau; halaman 55, 59, 61, dan 67 juga diperiksa dalam ukuran lebih besar. Semua nomor halaman dan gambar merujuk PDF yang diperiksa pada tanggal di atas dan dapat berubah setelah revisi. Tidak ada perubahan pada sumber bab atau gambar naskah dalam pekerjaan ini.
