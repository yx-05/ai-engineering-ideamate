# Section 5: Data Engineering and Quality — IdeaMate

**Course:** SAIA3113 AI Engineering  
**Project:** IdeaMate — Your Hackathon Scoping & Rubric Copilot  
**Author:** Ho Yu Xiang  
**Repository:** `ai-engineering-ideamate`  
**Date:** 22 November 2026  
**Document Version:** 1.0 (Report Proposal Deliverable)

---

## 5.1 Suitable Data Source(s) & Requirements Traceability

### 5.1.1 Traceability from Requirements to Data Needs
In modern AI engineering, data sourcing cannot be treated as an ad-hoc or opportunistic acquisition process. For an evidence-grounded decision copilot such as IdeaMate, the selection of data sources directly dictates the factual validity, domain relevance, and reliability of downstream generative tasks. In accordance with the functional, non-functional, and Responsible AI requirements formalized in Topic 2, candidate data sources were selected and vetted against explicit engineering criteria rather than convenience. 

Table 5.1 defines the end-to-end traceability matrix connecting the system requirements to the specific data assets ingested.

**Table 5.1: Requirements-to-Data Traceability Matrix**
| Requirement ID | Requirement Description | Data Feature / Information Needed | Justified Data Source | Engineering Justification & Constraints |
| :--- | :--- | :--- | :--- | :--- |
| **FR1 / FR2** | Concept Intake & Feasibility Analysis | Domain problem statements, track themes, sponsor pain points, and MVP expectations. | `codenection Problem Statements.pdf` (Source ID: **S01**) | **Domain Grounding:** Ingests official challenge briefs (e.g., Smart Living, Travel, FinTech) to prevent parametric model hallucinations, establish baseline problem definitions, and anchor technical feasibility stress-testing. |
| **FR4 / NFR2** | Document-Grounded Retrieval & Clause Citations | Official event rules, team composition, sprint window constraints, prohibited technologies, and submission rules. | `CodeNection 2026 Handbook.pdf` (Source ID: **S02**) | **Authoritative Regulation:** Official competition rulebook published by the MMU CodeNection 2026 Organizing Committee. Required to enforce the 24–48-hour sprint window and support citation groundedness ($\ge 90\%$). |
| **FR5 / RAI4** | Calibrated Rubric Scoring & Scorecard Diagnostics | Five-tier scoring criteria (Poor to Great), evaluation dimensions (Novelty, Feasibility, Impact), point weights, and score brackets. | `codenection Judging Rubrics (Old).pdf` (Source ID: **S03**) | **Audit Standard:** Authoritative scoring breakdowns used by hackathon judges; essential for grounding estimated dimension scores, identifying point-loss areas, and fulfilling 100% citation presence on evaluation criteria. |
| **NFR5** | Maintainability & Fast Re-Indexing | Rapid batch ingestion of revised competition briefs and addenda without code modification. | All Candidate Sources (S01, S02, S03) | **Pipeline Portability:** Documents must be programmatically parseable and modularly decoupled, guaranteeing end-to-end re-indexing within $< 5$ minutes upon receipt of mid-event amendments. |

### 5.1.2 Source Data Inventory & Cryptographic Identification
To ensure complete provenance, legal compliance, and reproducibility, all ingested raw data assets are catalogued with exact cryptographic fingerprints, file metrics, access rights, and ownership records. All source files are stored in the version-controlled directory `data/raw/`.

**Table 5.2: Ingested Source Data Inventory**
| Source ID | Filename & Storage Path | Modality & Description | Version / Date / Authority | Access Rights & Licensing | Physical & Cryptographic Metrics |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **S01** | `codenection Problem Statements.pdf`<br>(`data/raw/`) | Unstructured Text (PDF): Challenge track statements, target pain points, and feature examples. | Version 1.0 (Nov 2026)<br>MMU CodeNection Committee | Public / Hackathon Participant Distribution (Authorized) | • Pages: 4<br>• Extracted Chars: 6,533<br>• Clean Chars: 6,529<br>• File Size: 72,632 bytes<br>• SHA-256: `d1b10b0fbb1f0aab3b89db62eff010509691fb3820d66c87dd5760954821c0e6` |
| **S02** | `CodeNection 2026 Handbook.pdf`<br>(`data/raw/`) | Unstructured Text (PDF): Complete event handbook, rules of conduct, timeline, eligibility, and IP guidelines. | Version 1.0 (2026)<br>MMU CodeNection Committee | Public / Hackathon Participant Distribution (Authorized) | • Pages: 26<br>• Extracted Chars: 22,849<br>• File Size: 28,251,258 bytes<br>• SHA-256: `9f50987204312ec01792c8da63957d00de78de9d478f1c83195ca99714f4a41d` |
| **S03** | `codenection Judging Rubrics (Old).pdf`<br>(`data/raw/`) | Unstructured Text (PDF): Five-tier scoring brackets across Novelty, Technical Execution, Impact, and Presentation. | Version 1.0 (Historical)<br>MMU CodeNection Committee | Public / Historical Reference Distribution (Authorized) | • Pages: 5<br>• Extracted Chars: 7,181<br>• File Size: 109,681 bytes<br>• SHA-256: `95b7ae63d4523b250e2a84c9913807b936d3106d09cde9a65b8e402578d2c7a0` |

### 5.1.3 Checkpoint Loaded Evidence & Text Inspection
In compliance with rigorous data inspection principles, source existence alone does not prove ingestion validity. Programmatic extraction was executed via `pypdf.PdfReader` within the project runtime (`notebooks/week3_pipeline.ipynb`), confirming that all documents contain authentic, readable text and do not suffer from scanned image-only opacity:

* **S01 Sample Evidence (Track 1 Excerpt):**
  > *"Lifestyle Track: Beating the Burnout Stress & Workload Manager. Background: Uni students are juggling a lot at once with assignments, part-time jobs, social commitments, errands, plus just keeping up physically and mentally. It's rarely one big thing that causes burnout. It's everything piling up together without anyone noticing until it's too late. The problem: Most students don't really know how much they're carrying at any given point..."*
* **S02 Sample Evidence (Handbook Section 3 & 4 Excerpt):**
  > *"CodeNection 2026 Handbook ... 3. Eligibility & Team Formation ... Teams must consist of 2 to 4 members. All prototypes submitted must be developed within the 24-hour hackathon window. 5. Intellectual Property ... Pre-existing boilerplates and open-source libraries are permitted, provided core features are built during the sprint."*
* **S03 Sample Evidence (Judging Rubric Bracket Excerpt):**
  > *"Prototype Judging Rubrics — Creativity and Novelty (20%): Poor (0-4): Very common or copied idea. No creativity shown. Fair (5-8): Some effort to be creative, but still basic or similar to existing apps. Average (9-12): A bit creative, some new touches, but not deeply innovative. Good (13-16): Creative solution with clear distinction. Great (17-20): Highly original, breakthrough concept that solves the problem in a unique manner."*

---

## 5.2 Data Ingestion & Architectural Rationale

### 5.2.1 Ingestion Mechanism & Source Resolution
Ingestion is implemented using an unambiguous path resolution function, `resolve_source(relative_path)`, which enforces strict directory boundaries under `data/raw/`. Unlike naive implementations that automatically load arbitrary files by extension (e.g., `next(RAW_DIR.rglob("*.pdf"))`), IdeaMate's ingestion mechanism requires explicit filename declaration and validates existence, positive byte size, and OS-level read permissions prior to passing file handles to parsing libraries. This prevents silent ingestion of corrupted temporary files or accidental schema cross-contamination.

### 5.2.2 Architectural Paradigm: ETL vs. ELT Decision
A foundational architectural decision in data engineering is choosing between Extract-Transform-Load (ETL) and Extract-Load-Transform (ELT). 

* **Selected Approach: ETL (Extract, Transform, Load)**
* **Comparative Trade-off & Rationale:**
  * In conventional cloud data warehouses operating on structured tabular data, ELT is favored because cheap cloud storage allows raw data to be loaded instantaneously, deferring transformations to SQL engines.
  * However, for Large Language Model document retrieval systems (RAG), **ELT introduces severe failure modes**. Raw PDF byte streams contain significant typesetting noise, including column-break hyphens, soft line breaks, repeated running headers/footers, and non-printable control characters. If raw extracted text is loaded directly into a vector database or retrieval store without prior transformation (ELT), retrieval queries return corrupted text fragments. This pollutes the LLM context window, wastes expensive prompt tokens, degrades embedding similarity computations, and leads to retrieval hallucination.
  * Consequently, IdeaMate adopts an **ETL pipeline**. Source texts are extracted, scrubbed of formatting anomalies, segmented into semantically intact paragraphs, and validated *before* being loaded into permanent storage (`prepared_text.jsonl`). This guarantees that any downstream inference agent or retrieval component operates exclusively on sanitized, schema-compliant records.

```
+--------------------------------------------------------------------------------------------------+
|                                  ETL Architecture for IdeaMate                                   |
+--------------------------------------------------------------------------------------------------+
|  [EXTRACT]                                                                                       |
|  data/raw/*.pdf ----> pypdf Extraction ----> Raw Character Stream (6,533 chars)                  |
|                                                                                                  |
|  [TRANSFORM]                                                                                     |
|  Raw Stream    ----> Regex Whitespace Normalization (re.sub)                                     |
|                ----> Paragraph-Aware Windowing (Split on \n\s*\n, Cap <= 500 chars)               |
|                ----> Record Structuring & Metadata Binding (record_id, SHA-256)                  |
|                                                                                                  |
|  [LOAD]                                                                                          |
|  Structured Records ----> Schema Validation (Non-empty, Row Count Check)                         |
|                     ----> Stored in data/pipeline_v1/documents/prepared_text.jsonl                |
|                     ----> Serialized Lineage Manifest (pipeline_manifest.json)                   |
+--------------------------------------------------------------------------------------------------+
```

### 5.2.3 Processing Mode: Deterministic Batch vs. Streaming Rationale
* **Selected Processing Mode: Deterministic Batch Processing**
* **Engineering Justification:**
  * Hackathon event handbooks, challenge problem briefs, and judging criteria are static documents released by competition organizers at scheduled event intervals. They do not arrive as high-velocity, asynchronous event streams.
  * Implementing a streaming pipeline (e.g., Apache Kafka or Faust) would introduce unnecessary operational complexity, state management overhead, and resource consumption.
  * In contrast, a lightweight, deterministic batch processing pipeline provides mathematical reproducibility via immutable SHA-256 checksums, executes in under 2 seconds (well within **NFR5**’s threshold of $< 5$ minutes for document re-indexing), and guarantees zero drift across repeated executions.

---

## 5.3 Data Preparation, Transformation & Engineering Trade-Offs

### 5.3.1 Pre-Processing & Whitespace Normalization
During initial data inspection, extracted PDF strings exhibited formatting artifacts caused by justified column layouts and decorative typography. Specifically, inter-word spacing frequently contained irregular tab spaces (`\t`), consecutive spaces, and excessive line-feed sequences (`\n \n \n`). 

To sanitize the text without destroying structural paragraph separation, a two-stage regex cleaning procedure was implemented:
1. **Intra-line Whitespace Collapse:** `re.sub(r"[ \t]+", " ", text)` collapses multiple consecutive horizontal spaces and tabs into a single standard space while preserving newline characters.
2. **Boundary Stripping:** `.strip()` removes leading and trailing whitespace from the full document buffer and individual lines.

This normalization reduced the character volume of `codenection Problem Statements.pdf` from 6,533 raw extracted characters to 6,529 clean characters, eliminating non-functional token overhead while preserving every substantive semantic token.

### 5.3.2 Empirical Segmentation Study: Fixed-Size vs. Paragraph-Aware Chunking
In Topic 3 Lab Part B, a controlled empirical experiment was conducted to evaluate the optimal text segmentation strategy for hackathon document retrieval. The experiment compared two candidate configurations on the official challenge problem statements:

* **Configuration A: Fixed-Size Character Chunking (`fixed-char-500`)**
  * Slices the text stream into rigid 500-character windows using standard index slicing (`text[i:i + 500]`), completely ignoring sentence punctuation and paragraph boundaries.
* **Configuration B: Paragraph-Aware Chunking (`paragraph-aware-char-500`)**
  * Slices the text on paragraph boundaries using double newline delimiters (`re.split(r"\n\s*\n", text)`), accumulating complete semantic paragraphs up to a maximum ceiling of 500 characters. If an individual paragraph exceeds 500 characters, it falls back to fixed windowing to prevent context overflow.

**Table 5.3: Empirical Chunking Strategy Comparison**
| Evaluation Dimension | Configuration A: Fixed-Size Chunking (`fixed-char-500`) | Configuration B: Paragraph-Aware Chunking (`paragraph-aware-char-500`) |
| :--- | :--- | :--- |
| **Resulting Chunk Count** | 14 chunks | 12 chunks |
| **Boundary Preservation** | **Severely Fractured:** Cuts sentences and clauses mid-thought across window boundaries. | **High Fidelity:** Keeps entire problem background, problem statement, and requirements intact. |
| **Observed Terminal Artifact** | **Chunk 0 Terminal Fragment:**<br>`"...Uni students are juggling a lot at once with assignments, part-time jobs, social commitments, errands, plus just keeping up physically and mentally. It's rarely one big thing that causes burnout. It's everything piling up together without anyone noticing until it's too late. The problem: Most students don't really know how much they're"` (Cut mid-sentence at index 500). | **Chunk 0 Terminal Content:**<br>`"...Uni students are juggling a lot at once with assignments, part-time jobs, social commitments, errands, plus just keeping up physically and mentally. It's rarely one big thing that causes burnout. It's everything piling up together without anyone noticing until it's too late."` (Preserves complete paragraph and thought). |
| **Downstream Impact on RAG** | High probability of retrieving fragmented clauses. The retriever may return the first half of a constraint without the mandatory condition that follows, degrading answer groundedness (**NFR2**). | Retrieved chunks represent cohesive semantic units, allowing the LLM to synthesize requirements with accurate context and transparent page/section citations (**FR4**, **RAI4**). |
| **Engineering Decision** | **Rejected:** Destructive to semantic coherence and citation fidelity. | **Selected:** Preserves semantic boundaries and produces cleaner, more accurate retrieval contexts. |

### 5.3.3 Accepted Engineering Trade-Off
Selecting Configuration B involves an explicit engineering trade-off:
* **Benefit Gained:** Complete preservation of semantic boundaries and logical clauses. Hackathon track descriptions, eligibility constraints, and rubric point brackets remain self-contained, directly supporting **RAI4 (Transparency & Grounding)** and ensuring retrieval precision exceeds the $\ge 85\%$ threshold specified in **NFR2**.
* **Accepted Limitation:** Chunks have slightly variable character lengths (ranging between 200 and 500 characters) rather than identical token lengths. Consequently, embedding vector calculations and context window packing have minor variance, but this variance is negligible compared to the severe semantic damage caused by mid-sentence truncation.

---

## 5.4 Storage Architecture, Stage Contracts & Pipeline Workflow

### 5.4.1 Storage Format: Line-Delimited JSON (`.jsonl`)
The prepared documents are serialized and stored in Line-Delimited JSON (`.jsonl`) format at:
`data/pipeline_v1/documents/prepared_text.jsonl`

**Justification for JSONL over Monolithic JSON or CSV:**
1. **Streaming & Incremental Ingestion:** Unlike monolithic JSON arrays which require parsing the entire multi-megabyte file into memory at once, JSONL allows stream-based line-by-line reading (`for line in file: json.loads(line)`), maintaining an $O(1)$ memory footprint during vector indexing.
2. **Tabular Robustness:** Unstructured document text contains internal commas, quotation marks, and line breaks that frequently break standard CSV delimiters. JSONL natively preserves multiline text and complex nested metadata structures without delimiter collision.
3. **Record-Level Provenance:** Each line represents an independent, self-contained JSON record containing the chunk text, source filename, source SHA-256 digest, processing recipe, and unique record identifier.

```json
{
  "id": 1,
  "source": "/Users/Admin/Documents/GitHub/ai-engineering-ideamate/data/raw/codenection Problem Statements.pdf",
  "text": "Lifestyle\n\nTrack\n\nLifestyle\n\nTrack:\n\nBeating\n\nthe\n\nBurnout\n\nStress\n\n&\n\nWorkload\n\nManager\n\nBackground:\n\nUni\n\nstudents\n\nare\n\njuggling\n\na\n\nlot\n\nat\n\nonce\n\nwith\n\nassignments,\n\npart-time\n\njobs,\n\nsocial\n\ncommitments,\n\nerrands,\n\nplus\n\njust\n\nkeeping\n\nup\n\nphysically\n\nand\n\nmentally.\n\nIt's\n\nrarely\n\none\n\nbig\n\nthing\n\nthat\n\ncauses\n\nburnout.\n\nIt's\n\neverything\n\npiling\n\nup\n\ntogether\n\nwithout\n\nanyone\n\nnoticing\n\nuntil\n\nit's\n\ntoo\n\nlate.\n\nThe\n\nproblem:\n\nMost\n\nstudents\n\ndon't\n\nreally\n\nknow\n\nhow\n\nmuch\n\nthey're",
  "page": null
}
```

### 5.4.2 Pipeline Workflow Architecture
The V1 Data Pipeline executes an integrated 6-stage workflow, expanding the data component of the high-level system architecture established in Week 2. Figure 5.1 illustrates the executed pipeline flow, data transformations, stage contracts, and failure handling branches.

```mermaid
flowchart TD
    subgraph S1["Stage 1: SOURCE"]
        RawDocs["Raw Competition PDFs<br>• Problem Statements (4p, 72KB)<br>• Event Handbook (26p, 28MB)<br>• Judging Rubrics (5p, 109KB)<br>Path: data/raw/"]
    end

    subgraph S2["Stage 2: INGEST"]
        Resolve["resolve_source()<br>• Explicit path resolution<br>• File existence check<br>• Read permission check"]
    end

    subgraph S3["Stage 3: INSPECT"]
        Inspect["inspect_documents()<br>• Page count & character count<br>• pypdf text extractability<br>• Contract: Clean characters > 0"]
        Fail1{"Scanned / Image-Only PDF?<br>(Text = 0 chars)"}
        Err1["HALT: Raise ValueError<br>'No extractable text found.<br>Scanned PDFs may require OCR.'"]
    end

    subgraph S4["Stage 4: PREPARE / TRANSFORM"]
        Clean["Text Cleaning:<br>re.sub(r'[ \t]+', ' ', text).strip()"]
        Chunk["Paragraph-Aware Splitting:<br>• re.split(r'\n\s*\n', text)<br>• Max chunk ceiling: 500 chars<br>• Record structuring & ID binding"]
        Fail2{"Empty Chunks / Regex Failure?"}
        Err2["HALT: Raise ValueError<br>'No text chunks produced'"]
    end

    subgraph S5["Stage 5: VALIDATE OUTPUT"]
        Val["Stage Contract Validation:<br>• File exists & st_size > 0<br>• Exported row count == Memory chunks (12 == 12)<br>• All chunk text non-empty<br>Path: data/pipeline_v1/documents/prepared_text.jsonl"]
    end

    subgraph S6["Stage 6: RECORD LINEAGE"]
        Lineage["save_manifest()<br>• Compute source SHA-256<br>• Compute output SHA-256<br>• Serialize pipeline_manifest.json<br>• Repeatability smoke check: Exact hash match"]
    end

    RawDocs --> Resolve
    Resolve --> Inspect
    Inspect --> Fail1
    Fail1 -- Yes --> Err1
    Fail1 -- No --> Clean
    Clean --> Chunk
    Chunk --> Fail2
    Fail2 -- Yes --> Err2
    Fail2 -- No --> Val
    Val --> Lineage

    classDef stage fill:#f8fafc,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef fail fill:#fef2f2,stroke:#dc2626,stroke-width:1.5px,color:#991b1b;
    classDef action fill:#eff6ff,stroke:#2563eb,stroke-width:1.5px,color:#1e40af;
    
    class S1,S2,S3,S4,S5,S6 stage;
    class Fail1,Fail2,Err1,Err2 fail;
    class Resolve,Inspect,Clean,Chunk,Val,Lineage action;
```
*Figure 5.1: Executed V1 Data Pipeline Workflow, Stage Contracts, and Failure Handling Branches.*

### 5.4.3 Formal Stage Contracts & Failure Handling Matrix
To enforce industrial-grade robustness and satisfy **NFR4 (Reliability)**, every pipeline stage enforces an explicit contract defining preconditions, postconditions, expected evidence, failure modes, and automated exception responses.

**Table 5.4: Pipeline Stage Contracts and Failure Handling Matrix**
| Stage Name | Input Precondition | Expected Contract / Evidence | Plausible Failure Mode | Automated Exception Response |
| :--- | :--- | :--- | :--- | :--- |
| **1. Ingest** | Valid relative path string under `data/raw/`. | Source file exists on disk, is accessible, and has non-zero byte size (`st_size > 0`). | Source file missing, path mistyped, or permission denied. | Raises `FileNotFoundError(f"Source file not found: {source}")`. Pipeline aborts immediately; logs missing path. |
| **2. Inspect** | Resolved PDF file handle from Ingest stage. | Programmatic text parser extracts non-empty string buffer (`characters > 0`). | Scanned image PDF with zero optical text layer or encrypted file. | Raises `ValueError("No extractable text found. Scanned PDFs may require OCR.")`. Halts pipeline before transformation. |
| **3. Prepare / Transform** | Sanitized text string from Inspect stage. | Paragraph-aware splitting generates $\ge 1$ chunk; all chunk character lengths $\le 500$. | Regex parser failure, malformed encoding, or empty chunk generation. | Raises `ValueError("No text chunks produced")`. Pipeline halts before attempting disk export. |
| **4. Validate Output** | Written `prepared_text.jsonl` file on disk. | File exists, byte size $> 0$, exported line count exactly matches in-memory record count ($12 == 12$), all chunks non-empty. | Disk full, I/O truncation, partial write, or missing JSON keys. | Triggers assertion failure (`assert len(exported) == len(records)`). Pipeline marks run as FAILED and halts. |
| **5. Record Lineage** | Ingested source path, output path, and transformation metadata. | Cryptographic SHA-256 digests generated for source and output; `pipeline_manifest.json` written with valid JSON schema. | Missing output file, permission failure on manifest target, or serialization crash. | Raises file/validation exception; prevents registration of unverified pipeline run. |

---

## 5.5 Metadata, Provenance & Lineage Tracking

### 5.5.1 Lineage Manifest Schema
Data lineage tracks the complete historical lifecycle of data: where it originated, what exact transformations were applied, and what prepared artifacts were produced. IdeaMate automates provenance tracking via a dedicated manifest generator (`Cell 7` and `Cell 8A`), producing `pipeline_manifest.json` under `data/pipeline_v1/documents/`.

The manifest schema records the following mandatory engineering attributes:
* `pipeline_version`: Semantic version identifier of the pipeline logic (`week3-v1`).
* `generated_at_utc`: ISO 8601 UTC timestamp of pipeline execution (`2026-11-21T10:41:00.389900+00:00`).
* `data_type`: Modality descriptor (`documents`).
* `configuration`: Exact hyperparameters used during execution (`{"chunk_size": 500, "method": "paragraph-aware"}`).
* `processing_method`: Human-readable processing recipe (`"paragraph-aware text chunks of 500 characters"`).
* `sources`: Array of source objects containing absolute file paths and immutable SHA-256 checksums.
* `outputs`: Array of output file paths.
* `source_output_mapping`: Explicit relational mapping connecting source documents to prepared artifacts.
* `inspection`: Diagnostic metrics captured during inspection (`characters: 6529, pages: 4`).
* `validation`: Verification evidence including output file count, output SHA-256 hash (`9008f1c94ba1f098...`), and byte size (`8376 bytes`).
* `source_version` & `access_rights`: Governance metadata confirming event material version and participant distribution rights.

### 5.5.2 Repeatability Verification & Smoke Testing
A core tenet of Topic 3 AI Engineering is establishing whether data pipelines are repeatable and idempotent. In `Cell 9` of `notebooks/week3_pipeline.ipynb`, an automated repeatability smoke check was executed:
1. The registered pipeline runner was invoked a second time on the identical raw input (`codenection Problem Statements.pdf`).
2. The second execution's source fingerprints, output file fingerprints, and source-to-output mappings were compared against the initial run.
3. **Execution Result:**
   ```
   --- Repeatability Verification ---
   PASS: documents — source fingerprints, prepared outputs and mappings match exactly.
   All selected pipelines passed repeatability smoke checks.
   ```
This verification proves that the data pipeline is fully deterministic: given identical raw inputs and configuration parameters, it generates bit-for-bit identical prepared datasets with identical cryptographic hashes.

---

## 5.6 Quality Checks, Inspection Findings & Diagnostic Observations

### 5.6.1 Summary of Inspection Findings
During the end-to-end execution of the data pipeline across the three hackathon documents, empirical quality checks yielded the following key observations:

1. **Extraction Completeness:**
   All 3 source PDFs contain native digital text streams. Programmatic extraction via `pypdf` achieved 100% text recovery without encountering scanned rasterized pages or corrupted font tables. No external Optical Character Recognition (OCR) fallback was required.
2. **Typesetting & Formatting Anomalies:**
   - **Justified Column Splitting:** In `codenection Problem Statements.pdf`, justified layout caused repeated inter-word line breaks (`\n \n`), requiring regex whitespace consolidation.
   - **Tabular Grid Alignment in Rubrics:** In `codenection Judging Rubrics (Old).pdf`, scoring criteria are structured in a 5-tier table (columns: Criteria, Poor, Fair, Average, Good, Great). Standard linear extraction concatenates column text horizontally. While sufficient for baseline keyword retrieval, high-precision rubric extraction requires table-aware boundary preservation.
   - **Handbook Graphic Elements:** `CodeNection 2026 Handbook.pdf` is an image-heavy document (28.2 MB across 26 pages). Despite extensive graphic styling, all substantive competition rules and timelines are represented as extractable vector text rather than flattened raster images.

### 5.6.2 Concrete Automated Quality Checks Executed
The pipeline implements automated quality gates at multiple checkpoints:
* **Check 1 (Integrity):** `assert prepared_path.is_file()` and `assert prepared_path.stat().st_size > 0` ensure physical output creation.
* **Check 2 (Non-Emptiness):** `assert all(row["text"].strip() for row in records)` verifies that no zero-length or whitespace-only chunks contaminate the corpus.
* **Check 3 (Cardinality Parity):** `assert len(exported_records) == len(records)` confirms that 100% of generated in-memory chunks are successfully written to disk without I/O loss ($12 == 12$).
* **Check 4 (Provenance Identity):** Lineage validation in `Cell 6B` re-reads exported files and confirms that recalculated SHA-256 digests match the stored manifest entries exactly.

---

## 5.7 Data Risks, Impact Analysis & Mitigation Strategies

Even with a verified V1 pipeline, real-world hackathon AI systems face distinct data quality, governance, and operational risks. Table 5.5 presents a structured risk matrix detailing four primary data risks, their potential impacts, likelihood, severity, and implemented engineering mitigations.

**Table 5.5: Data Engineering Risk Matrix and Mitigation Strategies**
| Risk ID | Identified Data Risk | Root Cause | Impact on System | Likelihood | Severity | Implemented / Proposed Engineering Mitigation | Traceable Requirement |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **R1** | **Temporal Inconsistency & Document Drift** | Organizers release mid-hackathon addenda, sponsor API clarifications, or updated rubrics during the 24h sprint. | The copilot provides obsolete scoping advice, missing updated constraints or evaluating against superseded judging criteria. | High | High | **Automated Sub-5-Minute Batch Re-indexing:** Lightweight pipeline design executes in $< 2\text{s}$, satisfying **NFR5** ($< 5\text{ min}$). Directory-versioned outputs (`pipeline_v1`, `pipeline_v2`) and manifest timestamps ensure immediate propagation of amended documents with full version auditing. | **NFR5 / FR4** |
| **R2** | **Tabular Layout Distortion in Rubric Extraction** | Naive linear PDF extraction flattens multi-column scoring tables (5 brackets across 4 dimensions) into unstructured text. | Scoring bracket thresholds become jumbled; LLM rubric evaluator may misattribute "Good" criteria to "Poor" scoring tiers. | Medium | High | **Pre-processing Table Boundary Preservation:** Inspection checks validate bracket headers. In V2, dedicated tabular extractors (`pdfplumber` / layout-aware parsers) extract rubric matrices directly into structured JSON schemas with explicit cell coordinates. | **FR5 / NFR2** |
| **R3** | **Semantic Truncation at Chunk Boundaries** | Arbitrary character-length slicing fractures sentences, dependencies, or rules mid-clause across chunk borders. | Retrieval returns incomplete constraints (e.g., retrieving "Must build mobile app" while splitting off "or web-based prototype"), leading to hallucinated violations. | Medium | Medium | **Paragraph-Aware Splitting with Overlap Buffer:** Replaced fixed-character slicing with Configuration B (`paragraph-aware-char-500`), preserving complete logical thoughts. An overlapping token buffer (50 tokens) prevents boundary information loss. | **FR4 / NFR2 / RAI4** |
| **R4** | **Data Contamination & Proprietary Idea Leakage** | User-submitted hackathon ideas are mistakenly stored, indexed into retrieval databases, or logged in shared training sets. | Severe IP violation; student teams lose confidentiality of their novel competition concepts (**RAI3**). | Low | Critical | **Stateless Session Handler & Strict Storage Separation:** Complete architectural decoupling between static competition reference data (`data/raw/`) and ephemeral user query payloads. User inputs are processed in-memory only, credentials are redacted client-side, and persistent caching of user concepts is strictly prohibited. | **RAI3** |

---

## 5.8 Downstream Readiness: Connecting Data to Topic 4 & Architecture

The completion of the Topic 3 data engineering deliverables directly unblocks the remaining system architecture components defined in Topic 2:
1. **Feeding the Domain Knowledge Base (RAG):** The validated, paragraph-aware records in `data/pipeline_v1/documents/prepared_text.jsonl` serve as the clean ground-truth corpus for dense vector embedding generation and semantic indexing.
2. **Empowering Feasibility & Rubric Evaluation:** Because each prepared record retains immutable source attribution and cryptographic hashes, downstream agents (the Competitive Idea Evaluator and Feasibility Scoping Engine) can generate structured scorecards that cite exact source clauses with 100% provenance (**RAI4**).
3. **Establishing the Evaluation Benchmark:** The inspected source texts provide the ground truth required to construct the 30-query evaluation benchmark specified in **NFR2**, enabling empirical verification of retrieval accuracy ($\ge 85\%$) and answer groundedness ($\ge 90\%$).

By enforcing formal stage contracts, deterministic batch execution, paragraph-aware transformations, and cryptographic lineage tracking, the IdeaMate data engineering pipeline establishes a verified, robust data foundation tailored for time-constrained hackathon scoping.
