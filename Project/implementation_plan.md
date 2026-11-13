# Implementation Plan: Implement QC Recommendations (.agent/QC.md)

This implementation addresses the dimensions marked **🟡 Needs Improvement** in [.agent/QC.md](file:///c:/Users/kusum/Downloads/ZED/ThesisProject/PASsistant/.agent/QC.md), specifically:
1. **Citation Attribution & Grounding** (Score 6/10 $\rightarrow$ Fix phantom/orphan citations in footer).
2. **User Experience & Presentation** (Score 7/10 $\rightarrow$ Sanitize technical UUID / chunk IDs from citation labels).
3. **Penyederhanaan Kolom Bobot SKS** (Minor Opportunity $\rightarrow$ Add prompt guideline to preserve Teori, Praktikum, and Total SKS breakdown).
4. **Retrieval & Context Precision** (Score 6/10 $\rightarrow$ Boost/prioritize Curriculum documents when query asks about courses / semester curriculum).

---

## Proposed Changes

### 1. Citation Processing & Sanitization
#### [MODIFY] [response_generation.py](file:///c:/Users/kusum/Downloads/ZED/ThesisProject/PASsistant/src/services/response_generation.py)
- **Filter Phantom / Orphan Citations**: In `_append_citation_footer()`, parse citation IDs present in `content` using `re.findall(r"\[(\d+)\]", content)`. Only format and display citations that are actually cited in the text. If no citation markers are found in the content or if citations is empty, don't append orphan citations (or fall back gracefully if no numbers match). Also sync `citations` list in `generate()` to return the active citations so frontend expanders match the text footer.
- **Sanitize Citation Labels**: In `_format_citation_label()` and `_section_label()`:
  - Do not expose internal UUIDs and `:chunk:\d+` patterns in user-facing labels.
  - If a section label is simply a chunk ID or UUID (matches UUID regex or contains `:chunk:`), omit it from the visible citation label.
  - Format page numbers neatly as `(p. {page})` or `(hlm. {page})` if requested.
  - Only retain meaningful structural sections (e.g. `BAB II > Pasal 3` or `3.1 Profil Lulusan`).

---

### 2. Prompting Optimization
#### [MODIFY] [response.py](file:///c:/Users/kusum/Downloads/ZED/ThesisProject/PASsistant/src/utils/nodes/prompts/response.py)
- In `COURSE LISTING RULES`, add the guideline recommended in QC.md:
  > "Jika tabel kurikulum memisahkan bobot SKS Teori dan Praktikum, pertahankan pemisahan kolom tersebut (Teori, Praktikum, Total SKS) agar mahasiswa mengetahui adanya beban laboratorium."

---

### 3. Retrieval & Ranking Prioritization
#### [MODIFY] [retrieval.py](file:///c:/Users/kusum/Downloads/ZED/ThesisProject/PASsistant/src/utils/nodes/retrieval.py)
- In `_resolve_document_type()`:
  - When the query is asking about semester curriculum, course offerings, or curriculum structure (e.g., query contains `semester`, `mata kuliah`, `kurikulum`, `sks semester`), and does not look like student-record GPA lookup, resolve document type filter to `DocumentType.CURRICULUM` if appropriate or prioritize curriculum candidates.
- In `_merge_results()` or result post-ranking:
  - Add curriculum query detection helper (`_is_curriculum_query(query)`).
  - When query asks about courses / semester / curriculum, apply a relevance boost to chunks from `DocumentType.CURRICULUM` or filenames/titles containing `Kurikulum` so they rank at Rank #1 over general faculty handbooks.

#### [MODIFY] [search.py](file:///c:/Users/kusum/Downloads/ZED/ThesisProject/PASsistant/src/utils/vector_store/search.py)
- In `_build_reranker_document()`: Include document title / breadcrumb or type context when available so cross-encoders understand curriculum context.
- When query asks about semester / course curriculum, ensure curriculum documents receive appropriate ranking priority.

---

## Verification Plan

### Automated Verification
- Run custom unit test scripts validating:
  1. `_append_citation_footer()` only includes citations cited in the text body `[x]`.
  2. `_format_citation_label()` does not display raw UUIDs or `:chunk:` IDs.
  3. `COURSE LISTING RULES` contains the SKS theory/practicum rule.
  4. Retrieval ranking prioritizes curriculum documents for semester course queries.
- Run `uv run --extra dev pytest` on test suites.

### Manual Verification
- Test with simulated query: `"Mata kuliah apa saja yang ada di Semester 3?"` and verify:
  - Output table includes Teori, Praktikum, Total SKS when available.
  - Footnote / Sources footer only includes active citations.
  - Citation label is sanitized (e.g. `Kurikulum Teknik Informatika Unpas 2021.pdf (p. 94)` without raw UUIDs or `:chunk:172`).
