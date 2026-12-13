# Review Bab V (Subbab 5.1–5.8) — PASsistant

Ditinjau pada 2 Desember 2026. Dokumen utama: `Project/laporan.tex` (fokus tinjauan: `Project/b5-bab5.tex` baris 1–350, `Project/figures/*-bab5.tex`, `Project/a8-lampiran.tex`, dan `Project/tables/bab5-hasil-uji-modul.tex`). Basis kode acuan: `C:\Users\kusum\Downloads\ZED\ThesisProject\Passistant_EXP110126`. Status kompilasi: **clean** (Tectonic `ok: true`, `errors: []`, tanpa rujukan/sitasi `??`, hanya peringatan standar substitusi ukuran font dan `inputenc`).

> **Asumsi cakupan tinjauan.** Naskah merupakan draf tugas akhir milik penulis sendiri. Tinjauan dibatasi pada Subbab 5.1 sampai 5.8 (beserta gambar dan Lampiran A yang dirujuknya) dengan verifikasi silang terhadap basis kode aktual dan artefak pengujian pada `research/testing/`. Subbab 5.9 dan 5.10 tidak dinilai substansi hasilnya karena sengaja masih berstatus *placeholder* `[ISI]` dan berada di luar cakupan permintaan.

## Summary

Bab V (Subbab 5.1–5.8) memaparkan lingkungan implementasi, pemetaan modul, implementasi pengelolaan dokumen, alur percakapan LangGraph, *retrieval*, *response generation* dan sitasi, antarmuka layanan, serta hasil *unit test* dan *API test* lokal PASsistant versi `0.1.0` berdasarkan rancangan Bab IV. Secara penulisan dan disiplin ilmiah, bagian ini sangat baik dalam menjaga batas klaim—tidak mencampuradukkan uji lokal berbasis *test double* dengan evaluasi RAG nyata, serta melaporkan cacat integrasi penomoran halaman (`N-01b`) secara terbuka. Namun, audit terhadap basis kode aktual di `Passistant_EXP110126` menemukan **pergeseran versi (*codebase drift*) yang signifikan**: naskah dan `research/testing/` merekam *snapshot* 29 November 2026 pukul ~00:47 (282 uji lulus pada 47 berkas), sedangkan basis kode telah diubah secara luas tanpa *commit* pada 29 November 21:04–30 November 00:02 (kini 314 uji lulus pada 48 berkas). Akibatnya, sejumlah klaim arsitektural inti pada Subbab 5.4, 5.5, 5.6, 5.7, dan 5.8—termasuk diagram alur LangGraph (Gambar 5.2), perilaku penghapusan *checkpoint* sesi, mekanisme hidrasi Qdrant pada *graph expansion*, strategi *joint reranking*, serta sifat *streaming*—**bertentangan langsung** dengan kode yang ada saat ini.

## Strengths

- **Disiplin batas klaim yang kuat dan jujur** (`Project/b5-bab5.tex:97, 141, 236, 244, 253, 298-300, 337, 345-349`): Naskah secara konsisten membedakan verifikasi logika lokal berbasis *test double* dari evaluasi keluaran model nyata/RAGAS, menegaskan angka kasus uji perangkat lunak bukan jumlah pertanyaan evaluasi RAG, dan tidak mengklaim durasi pytest sebagai latensi layanan.
- **Pelaporan terbuka terhadap cacat integrasi `N-01b`** (`Project/b5-bab5.tex:345-347`, `Project/a8-lampiran.tex:131, 189`): Ketidakselarasan konvensi nomor halaman 1-berbasis pada `DocumentIndexingService._pages_for_span` (`src/services/indexing.py:241`) dan penambahan `+1` pada `CitationBuilder._display_page` (`src/services/response_generation.py:232`) terkonfirmasi masih nyata di kode sumber dan dilaporkan secara transparan sebagai status `P` (belum terpenuhi).
- **Akurasi spesifikasi lingkungan dan paket** (`Project/b5-bab5.tex:17-95`): Versi Python (`3.12.13`), `uv 0.7.9`, versi aplikasi `0.1.0` (`src/__version__.py:9`), serta seluruh 15 versi paket pada Tabel 5.2 cocok 100% dengan `.venv` basis kode, disertai pembedaan jelas antara paket klien Python dan *server* eksternal.
- **Keterlacakan kebutuhan Bab IV → Bab V → Lampiran A** (`Project/b5-bab5.tex:343`, `Project/a8-lampiran.tex:55-177`): Pemecahan kasus penerimaan `U-01`–`U-06` dan `N-01`–`N-06` ke sub-pemeriksaan berstatus `T`/`B`/`P` sangat terstruktur; seluruh 31 nama fungsi uji yang dirujuk di Lampiran A terverifikasi ada dalam basis kode.
- **Kualitas kompilasi bersih** (`Project/laporan.tex`): Dokumen terkompilasi bersih dengan Tectonic tanpa galat atau rujukan putus; kode listing `ChatInput` (`Project/b5-bab5.tex:261-267`) dan contoh *fixture* sitasi Gambar 5.4 (`tests/unit/services/test_citations.py:178-209`) cocok dengan kode sumber.

## Major comments

### M1. Pergeseran *snapshot* kode (*codebase drift*) membuat angka uji, hash lingkungan, dan rincian modul di Subbab 5.1 & 5.8 tidak lagi sinkron dengan basis kode

- **Location.** `Project/b5-bab5.tex:12, 43, 298, 311, 329-333, 337` (Subbab 5.1, 5.8.1, 5.8.2), `Project/a8-lampiran.tex:14, 26, 167`, `Project/tables/bab5-hasil-uji-modul.tex:1-113`.
- **Observation.** Naskah mengacu pada `PASsistant 0.1.0` per 29 November 2026 dengan *"282 test case ... terdiri atas 200 unit test dan 82 API test"* (47 berkas, durasi 35,58 detik) dan merujuk `hash` sumber/pengujian pada `research/testing/bab5-environment.json` (rekaman 29 Nov 2026 ~00:49). Namun, di basis kode aktual `Passistant_EXP110126`, lebih dari 45 berkas di `src/` dan `tests/` telah dimodifikasi (dan belum di-*commit* di atas `09a3c65`) pada 29 Nov 21:04–30 Nov 00:02. Perintah pytest yang sama (`python -m pytest tests/unit tests/api --ignore=tests/unit/eval -q -p no:cacheprovider`) kini mengumpulkan dan meluluskan **314 kasus uji** (**220 unit test** dan **94 API test** pada **48 berkas**, termasuk berkas baru `tests/unit/graph/test_joint_retrieval.py` dan perubahan jumlah kasus pada 14 berkas uji seperti `tests/api/chat/test_chat_stream_api.py` dari 2 menjadi 11 kasus, `tests/unit/services/test_reindex.py` dari 10 menjadi 15 kasus).
- **Why it matters.** Klaim keterulangan pengujian (`KNF-04` / `N-05a`) menjadi tidak terpenuhi apabila penguji memverifikasi repositori yang diserahkan: hash pohon `src/` dan `tests/`, jumlah uji per berkas pada Tabel A-4, serta perilaku beberapa subsistem pada Bab 5.4–5.7 tidak cocok dengan basis kode aktual.
- **Requested action.** Bekukan revisi basis kode dalam satu *commit*/*tag* Git yang bersih (atau bedakan versi/revisi secara eksplisit), jalankan ulang rangkaian pytest untuk memperbarui seluruh artefak `research/testing/`, lalu selaraskan Tabel 5.4, Subbab 5.8, dan Lampiran A (Tabel A-4) dengan revisi yang sama.

### M2. Diagram dan keterangan alur LangGraph pada Gambar 5.2 (Subbab 5.4.1) bertentangan dengan `src/graphs/workflow.py`

- **Location.** `Project/b5-bab5.tex:188, 193` (Subbab 5.4.1) dan `Project/figures/graf-percakapan-bab5.tex:11-18` (Gambar 5.2).
- **Observation.** Keterangan Gambar 5.2 menyatakan *"Draf dari `fallback_response` diteruskan ke `generate_response`, sedangkan `handle_error` mengakhiri proses tanpa mengulang alur"*, dan `graf-percakapan-bab5.tex:15` menggambar panah `fallback_response` → `generate_response`. Selain itu, garis `generate_response` → `handle_error` (`graf-percakapan-bab5.tex:16`) diberi syarat *"ada error dan `retry_count < 3`"*, sedangkan transisi galat dari `router_node` dan `retrieve` tidak digambarkan. Pada kode aktual (`src/graphs/workflow.py`):
  1. Baris 164: `workflow.add_edge("fallback_response", END)` — simpul `fallback_response` langsung berakhir di `END` dan **tidak pernah** masuk ke `generate_response` (ditegaskan pula oleh `tests/unit/graphs/test_fallback_response.py:29-52` dengan `response.run.assert_not_called()`).
  2. Baris 76–85: `check_errors` hanya memeriksa `if state.error: return "handle_error"` — **tidak ada syarat `retry_count < 3`**.
  3. Baris 53–54 (`route_by_intent`) dan 69–70 (`check_retrieval_results`): baik `router_node` maupun `retrieve` memiliki transisi kondisional ke `handle_error` ketika `state.error` terisi.
- **Why it matters.** Gambar 5.2 merupakan representasi arsitektur eksekusi utama Subbab 5.4; kesalahan pada jalur `fallback_response` dan penanganan galat memengaruhi pemahaman implementasi `KF-04` dan `KNF-02`.
- **Requested action.** Perbarui `Project/figures/graf-percakapan-bab5.tex` dan keterangan/teks pada `Project/b5-bab5.tex:188, 193` agar `fallback_response` mengarah langsung ke `END`, hapus label `retry_count < 3`, dan tambahkan panah `state.error` dari `router_node` dan `retrieve` menuju `handle_error`.

### M3. Uraian *graph expansion* di Subbab 5.5.2 menyatakan kebalikan dari mekanisme hidrasi Qdrant aktual

- **Location.** `Project/b5-bab5.tex:226` (Subbab 5.5.2; terkait juga `Project/b5-bab5.tex:131, 176`).
- **Observation.** Baris 226 menyatakan: *"Teks diambil dari salinan pada Neo4j yang disinkronkan dengan Qdrant. ... Konsistensi kedua penyimpanan masih perlu diperiksa karena proses ini tidak mengambil ulang setiap chunk dari Qdrant untuk memastikan keberadaannya."* Pada basis kode aktual:
  1. `GraphExpander.expand()` (`src/graph/expand.py:134-143`) hanya mengusulkan kandidat `chunk_id` (beserta `origin="graph"`, `graph_entities`, `graph_shared`) dan **tidak** mengembalikan teks potongan dari Neo4j ke alur *retrieval*.
  2. `RetrievalNode.run()` (`src/utils/nodes/retrieval.py:200-220`) **secara eksplisit mengambil ulang** setiap kandidat graf dari Qdrant melalui `await self.vector_tools.fetch_chunks(list(graph_candidates))` (`src/utils/vector_store/search.py:160-183`), sehingga potongan yang sudah dihapus dari Qdrant otomatis tersaring.
  3. *Graph expansion* hanya aktif apabila `RETRIEVAL_STRATEGY == "reranker"` (`src/graph/expand.py:154-156`, `src/utils/nodes/retrieval.py:200`), prasyarat yang tidak disebutkan dalam naskah.
- **Why it matters.** Naskah menyatakan risiko dan sumber teks yang berkebalikan dengan implementasi terkini, sekaligus menyembunyikan prasyarat bahwa GraphRAG hanya berjalan pada mode `reranker` (*joint ranking*).
- **Requested action.** Revisi `Project/b5-bab5.tex:226` agar menjelaskan bahwa Neo4j menyimpan salinan *chunk* untuk sinkronisasi/ekstraksi entitas (`src/graph/store.py:96-102`), tetapi saat *retrieval* `GraphExpander` hanya mengusulkan `chunk_id` yang kemudian dihidrasi ulang dari Qdrant lewat `fetch_chunks` (dengan *fallback* ke *seed* Qdrant jika hidrasi gagal), serta jelaskan prasyarat `RETRIEVAL_STRATEGY=reranker`. (Selaraskan pula `Project/b4-rancangan.tex:161` jika revisi kode terkini dijadikan acuan akhir.)

### M4. Klaim bahwa pengeluaran *agent* tidak menghapus *checkpoint* sesi (Subbab 5.4.2) bertentangan dengan `src/api/sessions.py`

- **Location.** `Project/b5-bab5.tex:201` (Subbab 5.4.2).
- **Observation.** Baris 201 menyatakan: *"Batas 100 sesi hanya mengatur registri objek agent. ... Mengeluarkan agent dari registri tidak otomatis menghapus checkpoint milik sesi tersebut."* Pada basis kode aktual, `src/api/sessions.py:7-11` mengonfigurasi `InMemorySessionManager(..., on_evict=compiled_app.checkpointer.delete_thread)` dan `src/services/session_registry.py:46-48` memanggil `self._on_evict(thread_id)` saat sesi paling lama tidak digunakan dikeluarkan (sambil melindungi sesi yang sedang berjalan melalui parameter `protected=self._running_threads()` di `src/api/services.py:239, 417`).
- **Why it matters.** Klaim ini keliru menggambarkan perilaku memori dan keberlanjutan riwayat sesi (`KF-03`): setelah sesi tereviksi dari batas 100 sesi, riwayat *checkpoint*-nya ikut terhapus.
- **Requested action.** Perbarui `Project/b5-bab5.tex:197, 201` untuk menjelaskan bahwa eviksi LRU pada `session_manager` memicu `on_evict=compiled_app.checkpointer.delete_thread` untuk menghapus *checkpoint* sesi terkait, sementara sesi yang sedang aktif mengeksekusi permintaan dilindungi dari eviksi hingga selesai.

### M5. Uraian *streaming*, `OutputGuard`, dan titik waktu $t_1$ (Subbab 5.6.2 & 5.7.2) menimbulkan kesan *token streaming* bertahap, padahal teks dikirim sekaligus setelah generasi selesai

- **Location.** `Project/b5-bab5.tex:253` (Subbab 5.6.2), `Project/b5-bab5.tex:275, 281, 286` (Subbab 5.7.2), dan `Project/figures/streaming-bab5.tex:11-22` (Gambar 5.5).
- **Observation.** Baris 253 menulis *"Pada streaming, pemeriksaan dilakukan terhadap bagian teks sebelum diteruskan ke pengguna"*, sementara baris 286 dan Gambar 5.5 membedakan $t_1$ (*teks pertama internal*) dari $t_2$ (*status akhir*) tanpa menjelaskan bagaimana teks dialirkan. Pada kode aktual:
  1. `PASsistantAgent.stream_chat()` (`src/agent.py:161-181`) memakai `stream_mode="updates"` sehingga hanya menghasilkan pembaruan status per simpul (`kind="status"`) dan keadaan akhir (`kind="final"`), sedangkan `ResponseGenerationService._invoke_response_llm` (`src/services/response_generation.py:407`) memanggil `self._llm.invoke(messages)` secara utuh (bukan *token streaming*).
  2. `ChatRouteService._produce_run_events()` (`src/api/services.py:320-384`) hanya memproses `kind="status"` dan `kind="final"`, menyaring keseluruhan `response_text` dengan `OutputGuard.filter_response` (`services.py:357`), memanggil `telemetry.mark_first_token()` (`services.py:367`), lalu mengirim **satu** *event* `message.delta` tepat sebelum `run.completed` (`services.py:368-374`).
- **Why it matters.** Pembaca dan penguji dapat salah menafsirkan sistem sebagai *incremental token streaming*, padahal pada pengukuran kinerja nyata (`KNF-05` / Subbab 5.10.4) nilai `ttft_ms` ($t_1 - t_0$) akan hampir identik dengan `total_ms` ($t_2 - t_0$). Selain itu, alasan `OutputGuard` aman terhadap pola PII yang terpotong antar-*chunk* pada `test_api_10_streamed_tokens_are_masked_before_reaching_the_client` (`tests/api/chat/test_chat_stream_api.py:129-152`) adalah karena *token* mentah tidak diteruskan, melainkan jawaban utuh disaring sebelum satu `message.delta` diterbitkan.
- **Requested action.** Jelaskan secara eksplisit pada Subbab 5.6.2, 5.7.2, dan keterangan Gambar 5.5 bahwa *streaming* pada implementasi saat ini mengirimkan pembaruan status antarsimpul (`run.status`) secara bertahap, kemudian menyaring teks jawaban utuh dengan `OutputGuard` dan menerbitkannya melalui satu *event* `message.delta` tepat sebelum `run.completed`, sehingga $t_1$ internal tercatat setelah generasi selesai.

### M6. Uraian strategi *retrieval* dan Gambar 5.3 (Subbab 5.5.1) melewatkan *joint reranking*, pengali kandidat ganda, penyaringan pasca-pemeringkatan, dan anggaran token konteks

- **Location.** `Project/b5-bab5.tex:209, 215, 218-220` (Subbab 5.5.1) dan `Project/figures/strategi-retrieval-bab5.tex:1-28` (Gambar 5.3).
- **Observation.** Baris 209 hanya menyebutkan satu pengali kandidat (*"enam"*, yakni `RERANKER_CANDIDATE_MULTIPLIER = 6`), sedangkan Gambar 5.3 menampilkan mode `Reranker` seolah melakukan `Reranking` per variasi *query* lalu menggabungkannya. Pada kode aktual (`src/utils/nodes/retrieval.py:131-132, 167-244` dan `src/utils/vector_store/search.py:357-362, 388-412, 486-501`):
  1. Pada mode `reranker`, `RetrievalNode` menjalankan ***joint reranking***: memanggil `search_many(..., top_k=k * RETRIEVAL_CANDIDATE_MULTIPLIER, rerank=False)` (nilai *default* `RETRIEVAL_CANDIDATE_MULTIPLIER = 2`), menggabungkan dan mendeduplikasi kandidat antarvariasi (dengan batas `k * 2`), menambahkan kandidat graf terhidrasi bila aktif, lalu memanggil `rank_candidates()` **satu kali** atas kumpulan gabungan tersebut.
  2. Pencarian tahap pertama pada mode `reranker` juga memakai **RRF (semantik + BM25)** apabila vektor BM25 tersedia (`search.py:486-494`), dengan batas tahap pertama memakai `RERANKER_CANDIDATE_MULTIPLIER = 6`.
  3. Kedua strategi `rrf` dan `reranker` menerapkan penyaringan pasca-pemeringkatan (`rrf`: skor $\ge 0{,}5 \times \text{top\_score}$; `reranker`: skor $> 0{,}0$), dan perluasan *neighbor chunk* ($\pm 1$) dibatasi anggaran konteks `RETRIEVAL_CONTEXT_TOKEN_BUDGET = 8192` token (`retrieval.py:228-244`).
- **Why it matters.** Rincian jumlah kandidat, *joint reranking*, dan batas 8.192 token menentukan langsung cakupan bukti, biaya panggilan API *reranker*, serta panjang konteks generator yang akan dianalisis pada evaluasi RAG.
- **Requested action.** Perbarui Subbab 5.5.1 dan Gambar 5.3 agar membedakan tahap pertama (hibrida RRF dengan pengali `6`), penggabungan kandidat antarvariasi (pengali `2`) plus kandidat graf, *joint reranking* satu kali, penyaringan skor akhir, dan pemaketan *neighbor chunk* dalam anggaran `8.192` token.

## Minor comments

### m1. Daftar pola PII pada `OutputGuard` (Subbab 5.6.2) belum mencantumkan penyamaran NIK

- **Location.** `Project/b5-bab5.tex:253`
- **Observation.** Teks hanya menyebut *"menyamarkan NIM, nomor telepon, dan alamat surel"*, sedangkan `src/guardrails/output_guard.py:22-27, 40` juga menyamarkan NIK 16 digit (`\b\d{16}\b` → `[NIK disamarkan]`, diuji di `tests/unit/guardrails/test_output_guard.py:36-38`). Selain itu, `CitationBuilder._snippet` (`src/services/response_generation.py:279`) juga memanggil `OutputGuard.mask_pii` pada cuplikan sitasi (maksimum 240 karakter).
- **Requested action.** Tambahkan NIK pada daftar pola yang disamarkan dan sebutkan bahwa penyamaran PII juga diterapkan pada cuplikan (`snippet`) sitasi.

### m2. Konfigurasi *default* di Subbab 5.1 belum mencantumkan parameter aktif Jev dan *reranker*, serta peran ganda Jev belum dijelaskan

- **Location.** `Project/b5-bab5.tex:97-99, 191, 207`
- **Observation.** Subbab 5.1 mencantumkan model jawaban, *embedding*, dan OCR, tetapi belum menyebutkan `DECISION_MODEL` (`typesafe/jev-1.13`), `JEV_INTENT_ENABLED = True`, `JEV_INTENT_CONFIDENCE_THRESHOLD = 0,65`, `RERANKER_MODEL` (`cohere/rerank-v3.5`, cadangan `jina-reranker-v3`), `RETRIEVAL_CANDIDATE_MULTIPLIER = 2`, dan `RETRIEVAL_CONTEXT_TOKEN_BUDGET = 8192`. Selain itu, baris 191 menyebut *"Jev"* tanpa merujuk kembali definisinya di Bab II (`TypeSafe Jev`, `b2-bab2.tex:147`) dan belum menyebut bahwa Jev juga dipakai pada `JevFollowUpClassifier` (`src/services/followup.py`, dengan primitif *Noul* dan ambang 0,6 / 0,4) untuk deteksi pertanyaan lanjutan.
- **Requested action.** Lengkapi nilai *default* kunci pada Subbab 5.1, sebutkan nama lengkap *TypeSafe Jev* beserta perannya pada *intent* dan *follow-up*, serta pertimbangkan menambahkan entri `TypeSafe Jev` pada `Project/a6-daftaristilah.tex`.

### m3. Pemetaan modul pada Tabel 5.3 belum mencakup `src/config/`, `src/telemetry.py`, `src/agent.py`, dan `src/utils/tools/`

- **Location.** `Project/b5-bab5.tex:108-138`
- **Observation.** Meskipun `src/config/settings.py` dibahas pada Subbab 5.1, `RunTelemetry` (`src/telemetry.py`) pada Subbab 5.7.2, serta `PASsistantAgent` (`src/agent.py`) dan `GLMOCRTool` (`src/utils/tools/ocr.py`) menjadi bagian inti implementasi, keempat lokasi modul tersebut belum tercantum di Tabel 5.3.
- **Requested action.** Tambahkan atau kelompokkan `src/config/`, `src/telemetry.py`, `src/agent.py`, dan `src/utils/tools/` ke dalam Tabel 5.3 agar pemetaan struktur kode menyeluruh.

### m4. Beberapa ketidaktepatan rincian implementasi pengelolaan dokumen pada Subbab 5.3

- **Location.** `Project/b5-bab5.tex:149, 174, 176`
- **Observation.**
  1. Baris 149 tidak menjelaskan bahwa validasi `/upload` menolak seluruh permintaan multi-berkas dengan HTTP 415/413 jika salah satu berkas melanggar format/ukuran (`src/api/routes/documents.py:86-105`), sedangkan isolasi kegagalan per berkas berlaku setelah validasi pada tahap OCR/*indexing* (`src/api/services.py:465-502`).
  2. Baris 174 menulis hasil dokumen pada *batch job* *reindexing* sebagai *"berhasil diproses, dilewati, gagal, atau terkunci"*, padahal pada `src/services/reindex.py:135-141` dan `src/services/reindex_jobs.py:270-275`, dokumen terkunci dicatat berstatus `failed` dengan pesan `error="locked"` (masuk penghitung `failed`, bukan status terpisah).
  3. Baris 176 menulis *"jika opsi penyimpanan berkas tidak diaktifkan"* yang dapat disalahpahami sebagai konfigurasi global, padahal mekanisme aktualnya adalah parameter kueri `keep_files` (nilai *default* `false`) pada `DELETE /documents/by-filename/{filename}` (`src/api/routes/documents.py:164-168`).
- **Requested action.** Pertajam redaksi ketiga kalimat tersebut agar tepat sesuai kode rute dan layanan.

### m5. Penjelasan mekanisme penghapusan daftar sumber LLM dan rujukan fungsi *fixture* pada Subbab 5.6.2

- **Location.** `Project/b5-bab5.tex:242, 244`
- **Observation.** Baris 242 menyebut penghapusan daftar sumber tambahan dari teks LLM tanpa menjelaskan bahwa mekanismenya berbasis pola regex ekor (`Sources|Sumber|Daftar Pustaka|Referensi:`, `src/services/response_generation.py:329-332`) dan bahwa `CitationBuilder` juga membentuk atribut `formatted` bergaya IEEE. Baris 244 merujuk berkas `tests/unit/services/test_citations.py` tanpa menyebutkan nama fungsinya (`test_unit_response_generation_with_llm_returns_numeric_citations`, baris 178–209).
- **Requested action.** Sebutkan nama fungsi *fixture* yang tepat di baris 244 dan jelaskan singkat cakupan regex serta atribut `formatted`.

### m6. Rincian kontrak HTTP, status galat, dan jalur rute pada Subbab 5.7 dapat dipertajam

- **Location.** `Project/b5-bab5.tex:269, 271, 284, 290`
- **Observation.** Kode 5.1 (`ChatInput`) tepat sesuai `src/api/models.py:12-18`, tetapi naskah belum menyebutkan bahwa `/chat` dan `/chat/stream` menerima masukan melalui `multipart/form-data` (`Form()`), serta belum membedakan penolakan validasi skema (HTTP 422, termasuk pesan kosong `min_length=1` dan *field*/berkas tambahan) dari penolakan `InputGuard` (HTTP 400). Jalur eksplisit pembatalan (`POST /chat/{thread_id}/cancel`, HTTP 404/409) dan *WebSocket* (`/ws/{thread_id}`) juga belum disebutkan di teks 5.7 meski sudah ada pada Tabel 4.10. Selain itu, `InputGuard` juga memuat `SCOPE_VIOLATION_PATTERNS` (`src/guardrails/input_guard.py:46-49, 71-74`) yang hanya mencatat log tanpa memblokir permintaan.
- **Requested action.** Tambahkan jalur rute eksplisit, format `Form()`, pembedaan HTTP 400 vs 422, dan catatan bahwa pola pelanggaran cakupan hanya dicatat pada log.

### m7. Nuansa tambahan pada temuan cacat `N-01b` (Subbab 5.8.3 dan Lampiran A.5)

- **Location.** `Project/b5-bab5.tex:347`, `Project/a8-lampiran.tex:131, 189`
- **Observation.** Diagnosis ketidakselarasan `+1` sudah akurat. Namun, terdapat implikasi kedua pada `CitationBuilder._display_page` (`src/services/response_generation.py:228`): metode tersebut hanya membaca `source_locations[0].get("page")` (halaman pertama saja). Untuk *chunk* lintas halaman (`source_locations: [{"page": 1}, {"page": 2}]`), atribut `Citation.page` hanya memuat satu bilangan (yang tergeser `+1`), meskipun seluruh daftar tersimpan pada `Citation.source_locations`. Sementara itu, `N-01` pada Bab IV (`Project/b4-rancangan.tex:256`) mensyaratkan *"seluruh nomor halaman harus cocok dengan sumber"*.
- **Requested action.** Catat aspek halaman tunggal pada `Citation.page` vs daftar `source_locations` untuk *chunk* lintas halaman agar perbaikan `N-01b` sekaligus menyelesaikan kasus lintas halaman.

### m8. Tata letak PDF hasil render: baris tunggal yatim pada Tabel 5.2 dan penempatan *float* Kode 5.1

- **Location.** `Project/b5-bab5.tex:51-65` (PDF hal. 69–70), `Project/b5-bab5.tex:261-275` (PDF hal. 77–78).
- **Observation.** Pada PDF terkompilasi, Tabel 5.2 dimulai di bagian paling bawah halaman `5-1` (PDF hal. 69) dengan hanya satu baris data (`LangGraph 1.1.9`) sebelum berlanjut ke halaman `5-2`. Pada halaman `5-10` (PDF hal. 78), *float* `Kode 5.1` memutus kalimat yang membentang dari halaman `5-9` ke `5-10`, dan baris `\nolinkurl{/chat}` serta `\nolinkurl{/chat/stream}` mengalami peregangan spasi antarhuruf/kata (*loose justification*).
- **Requested action.** Pertimbangkan memindahkan awal Tabel 5.2 ke halaman baru (atau menggunakan `\needspace`), menyesuaikan posisi *float* `Kode 5.1` agar tidak memutus kalimat, serta memeriksa pemenggalan baris di sekitar `\nolinkurl{/chat/stream}`.

## Line notes

| File | Line | Quoted text | Issue | Suggestion | Severity |
| --- | --- | --- | --- | --- | --- |
| `Project/a8-lampiran.tex` | 14 | "yang benar-benar dijalankan pada 29 November 2026" | Rekaman 29 Nov 00:47 (282 uji) tidak sinkron dengan basis kode terkini (314 uji per 30 Nov) | Perbarui rekaman setelah basis kode dibekukan pada satu *commit* | major |
| `Project/a8-lampiran.tex` | 26 | "Rangkaian menghasilkan 282 keputusan lulus: 200 kasus unit dan 82 kasus API." | Basis kode saat ini menghasilkan 314 kasus lulus (220 unit, 94 API) pada perintah yang sama | Jalankan ulang pytest dan perbarui XML, CSV, log, dan ringkasan | major |
| `Project/a8-lampiran.tex` | 131 | "Pengindeks menyimpan nomor berbasis satu, tetapi pembentuk sitasi menambahkan satu lagi" | Akurat, namun belum menyebut `Citation.page` hanya mengambil `source_locations[0]` pada *chunk* lintas halaman | Tambahkan catatan cakupan halaman tunggal vs daftar `source_locations` | minor |
| `Project/b5-bab5.tex` | 12 | "mengacu pada versi 0.1.0 yang ditinjau pada 29 November 2026" | Basis kode memiliki perubahan besar tak ter-*commit* setelah *snapshot* 29 Nov ~00:49 tanpa pembedaan revisi | Cantumkan identitas *commit* Git bersih dan samakan *snapshot* | major |
| `Project/b5-bab5.tex` | 51 | `\begin{longtable}` (Tabel 5.2) | Pada PDF hal. 69, Tabel 5.2 terpotong hanya 1 baris (`LangGraph`) di dasar halaman | Tambahkan `\needspace` atau `\clearpage` sebelum Tabel 5.2 | minor |
| `Project/b5-bab5.tex` | 97 | "Nilai default untuk model jawaban... model embedding... dan model OCR..." | Tidak mencantumkan konfigurasi *default* aktif `DECISION_MODEL` (`typesafe/jev-1.13`), ambang Jev (`0,65`), `RERANKER_MODEL`, `RETRIEVAL_CANDIDATE_MULTIPLIER` (`2`), dan `RETRIEVAL_CONTEXT_TOKEN_BUDGET` (`8192`) | Lengkapi parameter *default* komponen yang dibahas di 5.4–5.5 | minor |
| `Project/b5-bab5.tex` | 108 | "Pemetaan komponen rancangan ke modul aplikasi" (Tabel 5.3) | Tidak memuat `src/config/`, `src/telemetry.py`, `src/agent.py`, dan `src/utils/tools/` | Lengkapi baris/pengelompokan modul yang dirujuk di Bab 5 | minor |
| `Project/b5-bab5.tex` | 149 | "Sebelum dokumen diproses, rute ini memeriksa jenis media dan ukuran berkas." | Belum membedakan penolakan seluruh *batch* saat validasi awal (415/413) dari isolasi gagal per berkas saat OCR/*indexing* | Tambahkan satu kalimat pembeda cakupan validasi vs pemrosesan | minor |
| `Project/b5-bab5.tex` | 174 | "termasuk dokumen yang berhasil diproses, dilewati, gagal, atau terkunci" | Pada `reindex.py:135-141`, dokumen terkunci masuk status `failed` (`error="locked"`), bukan kategori status tersendiri | Ubah menjadi "berhasil, dilewati (tanpa *cache*), atau gagal (termasuk yang terkunci)" | minor |
| `Project/b5-bab5.tex` | 176 | "jika opsi penyimpanan berkas tidak diaktifkan" | Redaksi menyerupai konfigurasi global, padahal berupa parameter kueri `keep_files` (bawaan `false`) | Sebutkan parameter `keep_files` pada rute penghapusan | minor |
| `Project/b5-bab5.tex` | 188 | "Draf dari `fallback_response` diteruskan ke `generate_response`" | Bertentangan dengan `src/graphs/workflow.py:164` (`fallback_response` → `END`) | Perbarui keterangan dan Gambar 5.2 agar `fallback_response` langsung ke `END` | major |
| `Project/b5-bab5.tex` | 191 | "keputusan terstruktur dari Jev" | Tidak merujuk definisi *TypeSafe Jev* dan tidak menyebut perannya pada `JevFollowUpClassifier` | Sebutkan *TypeSafe Jev* serta peran pada *intent* dan *follow-up* | minor |
| `Project/b5-bab5.tex` | 201 | "Mengeluarkan agent dari registri tidak otomatis menghapus checkpoint milik sesi tersebut." | Bertentangan dengan `src/api/sessions.py:10` (`on_evict=compiled_app.checkpointer.delete_thread`) | Revisi untuk menyatakan *checkpoint* ikut dihapus saat eviksi LRU dan sesi aktif dilindungi | major |
| `Project/b5-bab5.tex` | 209 | "Nilai default untuk pengali kandidat pada strategi reranker adalah enam" | Melewatkan *joint reranking* satu kali, pengali `RETRIEVAL_CANDIDATE_MULTIPLIER=2`, tahap pertama RRF pada mode `reranker`, filter skor akhir, dan anggaran `8.192` token | Uraikan alur *joint reranking* dua pengali dan anggaran token secara akurat | major |
| `Project/b5-bab5.tex` | 226 | "Teks diambil dari salinan pada Neo4j... karena proses ini tidak mengambil ulang setiap chunk dari Qdrant" | Bertentangan dengan `src/graph/expand.py:134-143` dan `src/utils/nodes/retrieval.py:200-220` yang mengambil ulang teks dari Qdrant via `fetch_chunks` serta mensyaratkan mode `reranker` | Revisi alur *graph expansion* agar mencerminkan hidrasi Qdrant dan prasyarat `reranker` | major |
| `Project/b5-bab5.tex` | 244 | "menggunakan fixture dari `tests/unit/services/test_citations.py`" | Nama fungsi uji spesifik tidak disebutkan; regex penghapusan daftar sumber & PII *snippet* belum dirinci | Sebutkan `test_unit_response_generation_with_llm_returns_numeric_citations` dan cakupan regex | note |
| `Project/b5-bab5.tex` | 253 | "menyamarkan NIM, nomor telepon, dan alamat surel ... Pada streaming, pemeriksaan dilakukan terhadap bagian teks" | Melewatkan penyamaran NIK 16 digit (`output_guard.py:23`); pada *streaming* penyaringan dilakukan pada teks jawaban utuh sebelum 1 `message.delta`, bukan potongan *token* | Tambahkan NIK dan luruskan bahwa *streaming* menyaring jawaban utuh sebelum satu *event* `message.delta` | major |
| `Project/b5-bab5.tex` | 269 | "permintaan percakapan yang menyertakan berkas menghasilkan HTTP 422" | Belum menjelaskan masukan berbentuk `Form()` serta perbedaan HTTP 422 (validasi skema/kosong) vs HTTP 400 (`InputGuard`) | Tambahkan rincian kontrak `Form()` dan pembedaan status 422 vs 400 | minor |
| `Project/b5-bab5.tex` | 286 | "waktu hingga teks pertama tersedia di dalam proses" | Tidak menjelaskan bahwa `mark_first_token()` dipanggil setelah seluruh generasi selesai (`services.py:367`), sehingga $t_1 \approx t_2$ | Jelaskan batasan *stage-level streaming* agar interpretasi `ttft_ms` akurat | major |
| `Project/b5-bab5.tex` | 311 | "Seluruh 282 test case yang dipilih berhasil dijalankan ... 200 unit test dan 82 API test" | Tidak lagi cocok dengan 314 kasus (220 unit, 94 API) pada basis kode aktual | Sinkronkan seluruh angka Tabel 5.4 dan Lampiran A dengan eksekusi terbaru | major |
| `Project/b5-bab5.tex` | 347 | "Layanan indexing menyimpan nomor berbasis satu, tetapi pembentuk sitasi kembali menambahkan satu" | Akurat; perlu tambahan catatan bahwa `Citation.page` hanya memakai `source_locations[0]` untuk *chunk* lintas halaman | Lengkapi catatan implikasi pada *chunk* lintas halaman | minor |
| `Project/figures/graf-percakapan-bab5.tex` | 15 | `(fallback.east) -- ++(8mm,0) |- (response.south west);` | Salah arah transisi: di kode `fallback_response` menuju `END`, bukan `generate_response` | Arahkan panah `fallback` langsung ke `end` | major |
| `Project/figures/graf-percakapan-bab5.tex` | 16 | `ada error dan retry_count < 3` | Syarat `retry_count < 3` tidak ada di `check_errors`; panah galat dari `router_node` dan `retrieve` juga hilang | Ganti label menjadi `ada error` dan tambahkan panah `state.error` dari `router` dan `retrieve` | major |
| `Project/figures/strategi-retrieval-bab5.tex` | 10 | `Kandidat lebih luas` → `Reranking` → `Chunk utama dan neighbor chunk` | Tidak menggambarkan tahap pertama RRF, penggabungan kandidat sebelum *joint reranking*, dan batas anggaran token | Perbarui cabang `Reranker` agar mencerminkan *joint reranking* dan batas token | major |
| `Project/tables/bab5-hasil-uji-modul.tex` | 1 | Rekap 47 berkas, jumlah 282 | Basis kode saat ini memiliki 48 berkas (tambah `test_joint_retrieval.py`) dan 14 berkas berubah jumlahnya (total 314) | Hasilkan ulang tabel dari laporan JUnit XML terbaru | major |

## Scoring

| Dimension | Score | Basis |
| --- | --- | --- |
| Question and scope | 4 | `Project/b5-bab5.tex:9, 298, 349` menjaga cakupan implementasi dan pengujian lokal secara eksplisit tanpa mengklaim evaluasi RAG nyata. |
| Literature grounding and contribution | not assessable | Subbab 5.1–5.8 berfokus pada implementasi perangkat lunak dan pengujian unit/API (tinjauan pustaka berada di Bab II). |
| Method and design fit | 3 | Struktur pemetaan kebutuhan Bab IV → Lampiran A sangat baik (`a8-lampiran.tex:55-177`), tetapi beberapa deskripsi mekanisme inti (`workflow.py`, `sessions.py`, `expand.py`, `retrieval.py`, `services.py`) menyimpang dari implementasi aktual. |
| Analysis, claims, and uncertainty | 3 | Interpretasi batas pengujian dan pelaporan cacat `N-01b` (`b5-bab5.tex:337, 345-349`) sangat hati-hati, namun sejumlah klaim perilaku kode (5.4–5.7) dan angka 282 uji (5.8) tidak sesuai dengan basis kode saat ini. |
| Transparency, integrity, and reproducibility | 3 | Artefak `research/testing/` dan pencatatan lingkungan sangat rapi (`b5-bab5.tex:17-95`, `a8-lampiran.tex:28-47`), tetapi perubahan tak ter-*commit* pada basis kode setelah 29 Nov 00:49 memutus keterulangan terhadap berkas bukti tersebut. |

Pola skor (4, tidak dinilai, 3, 3, 3) menunjukkan fondasi pelaporan dan kejujuran metodologis yang kuat, tetapi memerlukan sinkronisasi penuh antara naskah Bab 5.1–5.8/Lampiran A dan satu revisi basis kode yang dibekukan agar seluruh klaim teknis dan angka pengujian dapat diverifikasi ulang.

## Reporting guideline

Tidak ada pedoman pelaporan klinis/observasional (CONSORT, STROBE, PRISMA, ARRIVE) yang berlaku karena bagian yang ditinjau adalah bab implementasi dan pengujian perangkat lunak (rekayasa sistem RAG).

## Limits of this review

- **Subbab 5.9 dan 5.10** (`Project/b5-evaluasi.tex`, `Project/b5-pembahasan.tex`) berada di luar cakupan permintaan dan masih berisi penanda `[ISI]`, sehingga evaluasi kualitas RAG, kinerja latensi nyata, dan pembahasan komparatif belum dapat dinilai.
- **Layanan eksternal dan pengujian non-unit** (`tests/integration`, `tests/smoke`, `tests/system`, `tests/regression`, serta `tests/unit/eval`) tidak dijalankan; verifikasi eksekusi hanya mengulang perintah `tests/unit` dan `tests/api` (314 kasus lulus dalam 6,70 detik pada lingkungan lokal saat ini) guna mencocokkan klaim Subbab 5.8.
- **Pemeriksaan visual PDF** dilakukan melalui ekstraksi teks halaman 69–81 dan log kompilasi Tectonic, bukan inspeksi raster setiap halaman gambar TikZ secara piksel demi piksel.
- **Riwayat pra-perubahan 29 Nov 00:49** tidak tersimpan sebagai *commit* Git terpisah (semua perubahan setelah `09a3c65` berada di *working tree* yang sama), sehingga pembandingan kode dilakukan langsung terhadap kondisi basis kode terkini di `Passistant_EXP110126`.
