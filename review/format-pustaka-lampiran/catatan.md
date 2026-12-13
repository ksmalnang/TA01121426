# Penyesuaian daftar pustaka dan lampiran

Tanggal pemeriksaan: 29 November 2026. Pedoman mengikuti instruksi pengguna dalam chat ini.

## Daftar pustaka

- Keluaran memuat 36 sumber yang dirujuk dari 42 entri dalam basis pustaka. Entri yang tidak dicetak: ref-1, ref-32, ref-33, ref-37, ref-42, ref-46.
- Penghapusan `\nocite{*}` memastikan entri yang tidak digunakan tidak dicetak. Kunci internal `ref-*` dipertahankan agar seluruh sitasi tetap tersambung.
- `Project/unpas.bst` mengatur urutan nama akhir penulis pertama, format buku/artikel/prosiding/sumber daring, dan kode acuan yang dipakai bersama oleh sitasi dan daftar pustaka.
- Kode memakai tiga huruf pertama nama akhir dan dua digit tahun terbit. Untuk penulis lembaga, nama lembaga menjadi dasar kode. Nama akhir Es hanya memiliki dua huruf, sehingga menghasilkan `[ES24]` tanpa huruf buatan.
- Akhiran a/b/c membedakan kode dasar yang sama. Ini diterapkan secara otomatis dan konsisten pada sitasi maupun entri, misalnya `[RAG26a]`, `[RAG26b]`, dan `[RAG26c]`.
- Nama semua penulis ditampilkan; delapan entri dilengkapi dari metadata arXiv. Ejaan aksen pada nama Mühling, Schlötterer, Büttcher, Küttler, Rocktäschel, dan Oğuz dipertahankan dalam sintaks LaTeX.
- Dua digit tahun pada preprint mengikuti tahun terbit pertamanya; bulan/tahun revisi terakhir dicatat tersendiri. Contoh: Nogueira 2019 dengan revisi April 2020; Edge 2024 dengan revisi Februari 2025.
- Sumber daring yang dicetak mempunyai URL, bulan/tahun akses, dan bulan/tahun pembaruan. Tanggal akses terakhir diperbarui menjadi November 2026 setelah akses ulang pada pemeriksaan ini.
- Rincian metadata buku mengikuti edisi, penerbit, kota, dan tahun; artikel mengikuti jurnal, jilid, nomor, halaman, dan tahun. Prosiding tetap dikenali sebagai prosiding.

## Asal tanggal pembaruan sumber daring

Bulan/tahun diambil dari `dateModified` halaman, tanggal pembaruan yang tampil, atau riwayat perubahan berkas sumber resmi. Tahun hak cipta dan tanggal akses tidak dipakai sebagai pengganti tahun pembaruan. JSON pendamping menyimpan respons ringkas dan tautan bukti.

| Entri/kode | Bulan dan tahun pembaruan | Dasar pemeriksaan |
|---|---|---|
| ref-13 / DUA26 | Maret 2026 | [Riwayat versi arXiv](https://arxiv.org/abs/2603.10910) |
| ref-14 / BEN26 | Januari 2026 | [Riwayat versi arXiv](https://arxiv.org/abs/2601.14123) |
| ref-18 / NOG19 | April 2020 | [Riwayat versi arXiv](https://arxiv.org/abs/1901.04085) |
| ref-19 / EDG24 | Februari 2025 | [Riwayat versi arXiv](https://arxiv.org/abs/2404.16130) |
| ref-22 / RAG26a | November 2026 | [Riwayat berkas resmi](https://github.com/vibrantlabsai/ragas/commit/49449c27f0cadbfb79cb6a854562185d161dc81c) |
| ref-23 / RAG26c | November 2026 | [Riwayat berkas resmi](https://github.com/vibrantlabsai/ragas/commit/49449c27f0cadbfb79cb6a854562185d161dc81c) |
| ref-24 / RAG26b | November 2026 | [Riwayat berkas resmi](https://github.com/vibrantlabsai/ragas/commit/49449c27f0cadbfb79cb6a854562185d161dc81c) |
| ref-25 / PYT26b | Oktober 2026 | [Tanggal “Last updated” dokumentasi](https://docs.python.org/3.12/tutorial/) |
| ref-26 / AST26 | Juli 2026 | [Metadata `dateModified` halaman resmi](https://docs.astral.sh/uv/concepts/projects/layout/) |
| ref-27 / FAS26 | Oktober 2026 | [Riwayat berkas resmi](https://github.com/fastapi/fastapi/commit/64efa4fe956c8e278960213c120d26255d852193) |
| ref-28 / UVI26 | November 2026 | [Riwayat berkas resmi](https://github.com/Kludex/uvicorn/commit/1b16995ffef17e7914a261f3ed69f8b9e7c57269) |
| ref-29 / PYD26 | November 2026 | [Riwayat berkas resmi](https://github.com/pydantic/pydantic/commit/216a1ec6bda064ad4e482be94b10280893f5075a) |
| ref-30 / LAN26b | November 2026 | [Metadata `dateModified` halaman resmi](https://docs.langchain.com/oss/python/langgraph/overview) |
| ref-31 / LAN26a | Juni 2026 | [Riwayat berkas resmi](https://github.com/langchain-ai/langchain/commit/63cc1f4e7d3dbaaa284d25ddac89cafe35bd8874) |
| ref-34 / QDR26a | November 2026 | [Riwayat berkas resmi](https://github.com/qdrant/landing_page/commit/61874a83f860532e3e52b3834b3e75c219ec68fa) |
| ref-35 / QDR26b | Agustus 2026 | [Riwayat perubahan README model](https://huggingface.co/Qdrant/bm25/commits/main) |
| ref-36 / RED26 | September 2026 | [Metadata `dateModified` halaman resmi](https://redis.io/docs/latest/develop/get-started/) |
| ref-38 / TYP26b | November 2026 | [Metadata `dateModified` halaman resmi](https://docs.typesafe.ai/introduction) |
| ref-39 / TYP26a | November 2026 | [Metadata `dateModified` halaman resmi](https://docs.typesafe.ai/primitives/choice) |
| ref-40 / TYP26c | November 2026 | [Metadata `dateModified` halaman resmi](https://docs.typesafe.ai/primitives/noul) |
| ref-41 / NEO26 | April 2026 | [Riwayat berkas resmi](https://github.com/neo4j/docs-getting-started/commit/15bde5f02e8af38082408b80227598733d75db2a) |
| ref-43 / PYT26a | Oktober 2026 | [Riwayat berkas resmi](https://github.com/pytest-dev/pytest/commit/ed37b231eca058c1680bc6fc39723015f8784fcd) |

## Lampiran

- Lampiran tetap memakai huruf dan judul. Halaman memakai `A-1` sampai `A-13`; penghitung halaman direset pada setiap awal bab lampiran berikutnya.
- Empat tabel lampiran memakai nomor `A-1` sampai `A-4` dan tercantum di daftar tabel dengan halaman masing-masing. Makro gambar juga memakai pola huruf-nomor, serta tetap mengikuti mekanisme daftar gambar otomatis; lampiran saat ini tidak memuat gambar.
- Kode program memakai pola yang sama, misalnya `Kode A-1`.
- Daftar isi menampilkan awalan `LAMPIRAN A`, dan ruang nomor halaman diperlebar agar nomor `A-10` dan seterusnya tidak bertabrakan dengan titik penghubung.

## Verifikasi

- Fixture `verifikasi.aux` memuat 36 kunci sitasi aktual. BibTeX native dijalankan untuk memeriksa gaya pustaka secara langsung.
- `build.json` menyimpan keluaran kompilasi Oleafly; hasil akhir adalah `Project/laporan.pdf`.
- Pemeriksaan akhir mencocokkan seluruh kunci sitasi dengan entri tercetak, memeriksa keunikan dan kesamaan kode, urutan abjad, kelengkapan metadata sumber daring, nomor halaman lampiran, daftar tabel, dan hasil render halaman terkait.
- Perubahan di luar daftar pustaka, konfigurasi daftar isi, dan pembuka lampiran yang sudah ada sebelum pekerjaan ini dipertahankan.

### Hasil pemeriksaan akhir

- Kompilasi Oleafly berhasil dengan `errors: []`; PDF akhir berjumlah 112 halaman.
- BibTeX native selesai tanpa peringatan; 36 kunci yang dicetak tepat sama dengan kunci yang disitasi pada berkas bantu kompilasi. Seluruh kode unik dan semua sumber daring yang dicetak memiliki metadata tanggal lengkap.
- Daftar pustaka berada pada halaman PDF 96–99 (nomor cetak 82–85). Lampiran berada pada halaman PDF 100–112, bernomor A-1 sampai A-13.
- Daftar tabel memuat A-1, A-2, A-3, dan A-4 beserta halaman A-2, A-3, A-6, dan A-11.
- Render final daftar isi, daftar tabel, empat halaman pustaka, pembuka lampiran, dan sampel tabel telah diperiksa secara visual. Tidak ada entri pustaka yang terpotong antarhalaman.
- Pemeriksaan ejaan aksen nama penulis pada teks PDF lulus. Tanda aksen juga diperiksa pada render final.
- Log tidak memiliki sitasi atau rujukan yang tidak terdefinisi. Indeks mentah `project_map` menghasilkan beberapa kandidat palsu (termasuk label dalam opsi `lstlisting`); hasil ini dicocokkan dengan berkas bantu dan log kompilasi.
- Dua peringatan kotak terlalu lebar pada Bab III serta peringatan paket bawaan sudah ada sebelumnya dan berada di luar perubahan format ini.
- `validasi.json` menyimpan hasil pemeriksaan; `pratinjau.png` menyimpan ringkasan render akhir.
