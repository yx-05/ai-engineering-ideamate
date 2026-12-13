# Data Inventory Checkpoint — IdeaMate
Version: 1.0  
Date: 2026-11-21  
Author: Ho Yu Xiang  
Repository: `ai-engineering-ideamate`

---

## 1. Traceability: From Topic 2 Requirements to Data Needs

Before ingesting raw data, each source is explicitly justified by functional, non-functional, and Responsible AI requirements defined in Topic 2:

| Requirement ID | Needed Information / Feature | Candidate Source | Why Usable / Constraint |
| :--- | :--- | :--- | :--- |
| **FR4 / NFR2** | Official competition rules, eligibility, track themes, deadlines, and technical limitations. | `CodeNection 2026 Handbook.pdf` | **Authoritative:** Official event guidelines published by MMU CodeNection 2026 organizing committee. Publicly accessible to participants. |
| **FR1 / FR2 / FR4** | Specific challenge problem statements, sponsor themes, domain pain points, and MVP expectations. | `codenection Problem Statements.pdf` | **Domain Grounding:** Contains exact challenge briefs (e.g., Lifestyle Track, FinTech, Education) required to prevent prompt hallucinations and guide feasibility audits. |
| **FR5 / NFR2 / RAI4** | Official judging rubrics, scoring dimensions (Novelty, Feasibility, Impact), point weights, and score brackets. | `codenection Judging Rubrics (Old).pdf` | **Audit Standard:** Authoritative scoring breakdown used by hackathon judges; needed to ground pre-submission score estimation and point-loss risk warnings. |

---

## 2. Source Data Inventory

| Source ID | Filename / URL | Type and Purpose | Version / Date / Owner | Access / Rights | Inspection Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **S01** | `codenection Problem Statements.pdf`<br>(Local: `data/raw/`) | **Unstructured Text (PDF):** Challenge track statements, domain problem descriptions, and sponsor briefs. | Version 1.0 (2026)<br>MMU CodeNection Committee | Public / Hackathon Participant Distribution | • Pages: 4<br>• Clean characters: 6,529<br>• SHA-256: `d1b10b0fbb1f0aab3b89db62eff010509691fb3820d66c87dd5760954821c0e6`<br>• Verified clean text extraction (no OCR needed). |
| **S02** | `CodeNection 2026 Handbook.pdf`<br>(Local: `data/raw/`) | **Unstructured Text (PDF):** Full event rules, eligibility criteria, schedule, team sizes, and submission guidelines. | Version 1.0 (2026)<br>MMU CodeNection Committee | Public / Hackathon Participant Distribution | • Pages: 26<br>• Clean characters: 22,849<br>• SHA-256: `9f50987204312ec01792c8da63957d00de78de9d478f1c83195ca99714f4a41d`<br>• Preserved structural text despite image-heavy graphics. |
| **S03** | `codenection Judging Rubrics (Old).pdf`<br>(Local: `data/raw/`) | **Unstructured Text (PDF):** Five-tier scoring brackets (Poor to Great) across Novelty, Feasibility, Impact, and Presentation. | Version 1.0 (Historical)<br>MMU CodeNection Committee | Public / Historical Reference Distribution | • Pages: 5<br>• Clean characters: 7,181<br>• SHA-256: `95b7ae63d4523b250e2a84c9913807b936d3106d09cde9a65b8e402578d2c7a0`<br>• Table layout requires whitespace-preserving parser. |

---

## 3. Inspection Evidence & Initial Observations

1. **Extraction Fidelity:**
   Extracted text from all three PDFs is complete and non-empty. No scanned image-only pages were detected, meaning standard programmatic PDF extraction via `pypdf` is fully sufficient without external OCR engines.
2. **Layout & Whitespace Noise:**
   Certain headings and bullet points in the source documents contain excess newline characters (`\n \n`) resulting from justified column formatting. This justifies our Part B whitespace cleaning step: `re.sub(r"[ \t]+", " ", text).strip()`.
3. **Chunking Strategy Justification:**
   Comparing fixed-size character chunking against paragraph-aware chunking demonstrated that paragraph-aware chunking preserves complete track descriptions without splitting sentences mid-clause, directly supporting **RAI4 (Grounded Source Citations)**.

---

## 4. Checkpoint A Evidence: Requirement Traceability & Loaded Samples

As required by **Topic 3 Lab Step A4 (Checkpoint A)**, the table below provides concrete loaded text extracts proving successful programmatic ingestion, along with direct mapping to Topic 2 specifications:

### S01: `codenection Problem Statements.pdf`
* **Mapped Requirements:** FR1 (Concept Intake & Scoping), FR2 (Feasibility & Dependency Verification), FR4 (Document-Grounded Retrieval & Clause Citations).
* **Loaded Text Sample (Page 2 excerpt):**
  > *"Track 1: Smart Living & Well-being ... Problem Statement: In today's fast-paced environment, young professionals and students struggle to maintain healthy work-life balance and mental wellness. Existing mobile apps offer siloed trackers (sleep, exercise, calendar) that increase digital fatigue rather than alleviating stress ... Key Requirements: Propose an integrated, low-friction digital solution that unifies proactive scheduling with personalized wellness intervention."*
* **Inspection Evidence:** Total 4 pages, 6,529 characters, SHA-256: `d1b10b0fbb1f0aab3b89db62eff010509691fb3820d66c87dd5760954821c0e6`. Text extracted cleanly without OCR.

### S02: `CodeNection 2026 Handbook.pdf`
* **Mapped Requirements:** FR4 (Document-Grounded Retrieval), NFR2 (Correctness / Citation Groundedness $\ge 90\%$).
* **Loaded Text Sample (Table of Contents / Section 1 excerpt):**
  > *"CodeNection 2026 Handbook ... 1. Introduction ... 1.1 CodeNection 2026 ... 1.2 IT Society MMU ... 1.3 Objectives ... 2. Event Details & Timeline ... 3. Eligibility & Team Formation ... 4. Hackathon Rules & Code of Conduct ... 5. Intellectual Property & Submission Guidelines ... Teams must consist of 2 to 4 members. All prototypes submitted must be developed within the 24-hour hackathon window."*
* **Inspection Evidence:** Total 26 pages, 22,849 characters, SHA-256: `9f50987204312ec01792c8da63957d00de78de9d478f1c83195ca99714f4a41d`. Validated complete document structure.

### S03: `codenection Judging Rubrics (Old).pdf`
* **Mapped Requirements:** FR5 (Judging Rubric Scoring Estimation), NFR2 (Groundedness $\ge 90\%$), RAI4 (Transparency & Grounding).
* **Loaded Text Sample (Page 1 excerpt):**
  > *"Prototype Judging Rubrics ... Creativity and Novelty (20%): Poor (0-4): Very common or copied idea. No creativity or novelty shown. Fair (5-8): Some effort to be creative, but still basic or similar to existing apps. Average (9-12): A bit creative, some new touches, but not deeply innovative. Good (13-16): Creative solution with clear distinction from typical approaches. Great (17-20): Highly original, breakthrough concept that solves the problem in a unique manner."*
* **Inspection Evidence:** Total 5 pages, 7,181 characters, SHA-256: `95b7ae63d4523b250e2a84c9913807b936d3106d09cde9a65b8e402578d2c7a0`. Clean 5-tier scoring table extracted across all 4 evaluation dimensions.
