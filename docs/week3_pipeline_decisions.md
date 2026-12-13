# Pipeline Decisions, Stage Contracts & Traceability — IdeaMate
Version: 1.0  
Date: 2026-11-21  
Author: Ho Yu Xiang  
Repository: `ai-engineering-ideamate`

---

## 1. Traceability to Topic 2 Requirements

The design of the V1 Data Pipeline directly implements and enforces the data needs identified in Topic 2:

* **FR4 (Document-Grounded Retrieval & Verifiable Citations):** Requires reproducible chunking with unambiguous source references and SHA-256 provenance hashes so that every extracted rule or rubric item can be traced back to the exact competition document.
* **NFR2 (Correctness / Groundedness $\ge 85\%$):** Dictates that raw PDF layout noise, page-break artifacts, and malformed whitespace are sanitized before chunking, preventing broken retrieval snippets.
* **NFR5 (Maintainability / Re-indexing $< 5$ min):** Requires an automated, repeatable batch script that can ingest updated hackathon PDFs and produce structured JSONL without code modifications.
* **RAI4 (Transparency & Grounding):** Mandates that each chunk maintains explicit metadata (source path, chunk index, processing recipe) to guarantee 100% source attribution during LLM prompt assembly.

---

## 2. Part B Comparison & Engineering Trade-Off

To determine the optimal document preparation strategy, two text segmentation configurations were tested on the official competition problem statements:

| Dimension | Configuration A: Fixed-Size Chunking (`fixed-char-500`) | Configuration B: Paragraph-Aware Chunking (`paragraph-aware-char-500`) |
| :--- | :--- | :--- |
| **Method** | Slices text into rigid 500-character windows regardless of sentence or paragraph boundaries. | Splits on double newlines (`\n\s*\n`), accumulating complete paragraphs up to 500 characters. |
| **Chunk Count** | 14 chunks | 12 chunks |
| **Semantic Boundary Preservation** | **Poor:** Fractures sentences mid-thought and splits track problem statements across chunks. | **High:** Retains complete problem statements, background paragraphs, and challenge requirements within single chunks. |
| **Observed Evidence** | Chunk 0 was cut abruptly in the middle of a sentence: `"juggling a..."`. | Chunk 0 preserved the entire header, track name, and introductory problem context. |
| **Accepted Trade-Off** | Uniform token count across all chunks, but severely degrades downstream RAG retrieval quality. | Slightly variable chunk character lengths, but guarantees semantic coherence and clean clause citations. |

**Selected Decision:** **Configuration B (`paragraph-aware-char-500`)** was selected. For hackathon rubric and problem statement retrieval, preserving semantic boundaries is essential to ensure that judges' scoring criteria and challenge constraints are not split across retrieval fragments.

---

## 3. Architectural Rationale: ETL vs. ELT & Processing Mode

### A. ETL vs. ELT Architectural Decision
* **Selected Architecture:** **ETL (Extract, Transform, Load)**
* **Rationale:** In LLM document retrieval systems, raw PDF text contains rendering artifacts (e.g., column-break spaces, excessive newlines, header duplications). If raw text is loaded directly into a vector database or search index (ELT), retrieval returns noisy snippets that consume unnecessary context tokens and confuse the feasibility auditor. Transforming and normalizing text *before* storage (ETL) guarantees that downstream components receive clean, validated JSONL records.

### B. Batch vs. Streaming Rationale
* **Selected Processing Mode:** **Batch Processing**
* **Rationale:** Hackathon rulebooks, challenge briefs, and judging rubrics are static documents published prior to the competition. They do not arrive as high-velocity streaming events. A deterministic batch execution pipeline provides reproducible SHA-256 checksums, executes in under 2 seconds, and satisfies **NFR5 (re-indexing under 5 minutes)** whenever organizers issue amended briefs.

---

## 4. Stage Contracts & Failure Handling Matrix

Every stage of the V1 Data Pipeline enforces an explicit stage contract:

| Stage | Input / Pre-condition | Contract / Evidence Expected | Failure Mode | Failure Response |
| :--- | :--- | :--- | :--- | :--- |
| **1. Ingest** | Valid relative path under `data/raw/`. | Source file exists, is readable, and has positive byte size. | `FileNotFoundError` or permission denied. | Pipeline aborts immediately; logs missing file path to console. |
| **2. Inspect** | Ingested PDF / TXT document. | Document contains extractable text characters ($> 0$). | Scanned PDF with zero extractable text (image-only). | Raises `ValueError("No extractable text found. Scanned PDFs may require OCR.")`. |
| **3. Prepare** | Extracted and whitespace-cleaned text string. | Paragraph-aware splitting generates $\ge 1$ non-empty chunk; all chunk lengths $\le 500$ chars. | Regex parsing failure or empty chunk generation. | Raises `ValueError("No text chunks produced")`; aborts pipeline before disk write. |
| **4. Validate** | Exported `prepared_text.jsonl` on disk. | File exists, byte size $> 0$, exported line count exactly equals in-memory chunk count. | Truncated write or disk I/O error. | Assertion failure triggers; pipeline marks run as FAILED and halts. |
| **5. Record Lineage** | Source path, output path, and transformation metadata. | SHA-256 hashes generated for source and output; JSON manifest successfully serialized. | Missing output file or manifest write error. | Raises validation error; prevents pipeline run registration. |
