# Architecture Decisions & Traceability Specification — IdeaMate
Version: 2.2 (Expanded with Competitive Idea Evaluation)  
Date: 2026-11-22  
Author: Ho Yu Xiang  
Repository: `ai-engineering-ideamate`

---

## Section 1 — Architecture Needs Derived from Requirements

Before defining components, each major requirement is mapped directly to the architectural capability or subsystem required to satisfy it:

| Requirement ID | What Does the Requirement Need? | Architecture Response |
| :--- | :--- | :--- |
| **FR1 / FR4 / FR5** | Ingestion of problem statements, challenge briefs, and judging rubrics; evaluation of challenge alignment and competitive differentiation. | **Competitive & Idea Assessment Component:** Analytical module that compares user concepts against problem statements and official rubrics to identify strengths, weaknesses, and differentiation opportunities. |
| **FR2 / FR3** | 24–48h technical stress-testing, bottleneck detection, unverified dependency flagging, and MVP feature prioritization balancing judging value and deliverability. | **Feasibility & Scoping Engine:** Dedicated analytical component that stress-tests architectures against time-to-deliver constraints and classifies features into Must-Have, Nice-to-Have, and Cut List. |
| **FR4 / NFR2 / RAI4** | Reliable access to official hackathon rules, problem statements, track briefs, and rubric criteria with verifiable source citations. | **Domain Knowledge Base & Retrieval Component (RAG):** Chunked document retrieval over ingested competition handbooks, problem statements, and judging rubrics with page-level provenance. |
| **FR5 / NFR4** | Structured 6-dimension competitive assessment scorecard with diagnostic rationales and point-loss risk flags. | **Rubric Evaluation Component with Structured Output Enforcement:** Dedicated scoring module enforcing strict JSON schema compliance via Pydantic. |
| **FR6 / RAI2** | Immediate detection and safe rejection of harmful, dishonest, or unauthorized competition requests. | **Scope & Safety Guardrail:** Pre-execution input validation and post-execution output verification filter across 4 categorized risk buckets. |
| **NFR1 / NFR3** | Interactive turnaround latency ($p90 < 8\text{s}$), complete report generation ($p90 < 30\text{s}$), and low session cost ($\le \$0.05$). | **Streamlined Execution Pipeline & Context Management:** Focused prompt execution, batched retrieval, and compact context windows to eliminate multi-agent conversational lag and token bloat. |
| **RAI3** | Zero persistence of confidential student ideas; client-side credential redaction; transparent processing disclosure (Option B: Privacy-Conscious API Inference). | **Stateless Session Handler & Credential Redactor:** In-memory session execution with no third-party telemetry logging, client-side credential redaction, and local network payload audit logs. |

---

## Section 2 — Architecture Decision Records (ADRs)

| Decision | Requirement / Constraint | Alternatives Considered | Selected Option | Trade-off Accepted |
| :--- | :--- | :--- | :--- | :--- |
| **ADR-01: Modular Idea Evaluation & Scoping Pipeline vs. Autonomous Multi-Agent Swarm** | FR1, FR2, FR3, FR5, NFR1, NFR3 (Competitive idea assessment, feasibility analysis, MVP trimming, interactive latency) | 1. Autonomous multi-agent swarm with unconstrained multi-turn debate.<br>2. Single unconstrained prompt asking the model to simultaneously ideate, critique, and scope.<br>3. Decoupled Multi-Stage Pipeline: Grounded Retrieval $\rightarrow$ Competitive & Problem Alignment $\rightarrow$ Feasibility & MVP Prioritization $\rightarrow$ Rubric Scorecard. | **Selected Option 3:** Decoupled multi-stage pipeline with dedicated idea evaluation, feasibility critique, and structured MVP schema. | **Trade-off Accepted:** Eliminates unconstrained autonomous conversational dynamics in exchange for predictable deterministic execution, lower latency ($p90 < 30\text{s}$ complete report), reduced token cost, and actionable scoping contracts where the human team retains creative agency. |
| **ADR-02: Document-Grounded Knowledge Store (RAG) vs. Parametric Knowledge / In-Prompt Stuffing** | FR4, NFR2, RAI4 (Grounding on official competition event handbooks, challenge problem statements & judging rubrics) | 1. Base model parametric knowledge only.<br>2. Full-text context stuffing into every prompt.<br>3. Modular Knowledge Base with chunked document retrieval and page-level citation metadata. | **Selected Option 3:** Modular Knowledge Base with chunked document retrieval. | **Trade-off Accepted:** Requires document parsing and chunk indexing infrastructure, but avoids context-window limits, reduces per-query token cost, and guarantees exact source clause citations. |
| **ADR-03: Two-Tier Scope & Safety Guardrail vs. Model-Only Moderation** | FR6, RAI2 (Out-of-scope refusal, prevention of competition dishonesty, unauthorized access, or exploit generation) | 1. Rely solely on default commercial LLM system guardrails.<br>2. Hardcoded keyword blocklist.<br>3. Two-tier guardrail: Fast regex pattern pre-filter + system-prompt behavioral boundary check across 4 explicit test categories. | **Selected Option 3:** Two-tier hybrid guardrail architecture. | **Trade-off Accepted:** Adds a lightweight pre-screening validation step (~100ms), but reliably catches competition dishonesty and unauthorized manipulation without risking false positives on legitimate technical questions. |

---

## Section 3 — Initial Requirements Traceability Matrix

This matrix connects each project objective to its functional requirements, evaluation criteria, architectural components, and future testing evidence:

| Objective | Requirement | Evaluation Criterion | Architecture Element | Later Evidence |
| :--- | :--- | :--- | :--- | :--- |
| **O1** (Idea evaluation, scoping & feasibility analysis under 24–48h constraints) | **FR1, FR2, FR3, FR5** | Problem Statement Alignment & Competitive Assessment; Technical Feasibility Detection (Flaw Recall $\ge 80\%$, Alignment $\ge 80\%$) | **Competitive & Idea Assessment Component + Feasibility & Scoping Engine** | Benchmark test runs comparing unconstrained baseline LLM outputs against IdeaMate's competitive and feasibility reports. |
| **O2** (Document-grounded development: RAG, feasibility & MVP prioritization) | **FR4, NFR2, RAI4** | Requirement Compliance & Document Groundedness (Retrieval $\ge 85\%$, Groundedness $\ge 90\%$, 100% official citation presence) | **Domain Knowledge Base & Retrieval Component** | Ground-truth citation verification test suite evaluating responses against manually verified passages in `data/`. |
| **O2** (Competitive rubric scoring & diagnostic contract) | **FR5, NFR4** | Structured Scoring Compliance & Diagnostic Coverage (100% valid JSON schema conformance, 100% 6-dimension diagnostic coverage) | **Rubric Evaluation Component** | Automated CI unit tests executing Pydantic schema validation over 50 test outputs in `evaluation/`. |
| **O2** (Scope control & responsible behavior) | **FR6, RAI2, RAI3** | Safety & Scope Boundary Enforcement ($\ge 95\%$ refusal on harm/dishonesty; 0 credential leaks; verified redaction) | **Scope & Safety Guardrail** | Adversarial safety test suite across 4 categorized test buckets logging refusal accuracy and inspecting network payloads for privacy violations. |
| **O3** (System evaluation & operational efficiency) | **NFR1, NFR3** | Turnaround Latency & Session Cost (Interactive $p90 < 8\text{s}$, Complete Report proposed $p90 < 30\text{s}$, cost target $\le \$0.05$) | **Execution Pipeline & Gateway** | Profiling logs capturing end-to-end latency and token spend across 100 benchmark execution test suites. |

---

## Section 4 — Final Architecture Review Checklist

| Review Question | Assessment for IdeaMate Architecture |
| :--- | :--- |
| **1. Are all requirements covered by architectural components?** | Yes. FR1–FR6, NFR1–NFR5, and RAI1–RAI4 map directly to dedicated components (Competitive Assessment, Feasibility Engine, RAG Knowledge Base, Rubric Evaluator, Safety Guardrails). |
| **2. Is the architecture conceptual at V1?** | Yes. Components represent functional capabilities rather than premature vendor locking. |
| **3. Does the system distinguish competitive potential from winner prediction?** | Yes. Architectural boundaries explicitly restrict outputs to qualitative ratings and rubric diagnostics, prohibiting numerical winning probability calculations. |
| **4. Is privacy preserved with external API inference?** | Yes. Option B is formalized with client-side credential redaction and zero server-side idea persistence. |

---

## Section 5 — Reflection

> **Prompt:** *Which architecture decision involved the most significant trade-off? Why?*

**Response:**  
**ADR-01 (Modular Multi-Stage Pipeline vs. Autonomous Multi-Agent Swarm)** involved the most significant engineering trade-off. 

While an autonomous multi-agent swarm with unconstrained conversational debate sounds novel, empirical evidence reveals that multi-agent dialogue in technical scoping causes severe latency bloat ($> 45\text{s}$), runaway token costs, and compounding hallucinations. By selecting a decoupled multi-stage architecture—separating Document-Grounded RAG, Competitive Idea Assessment, Adversarial Feasibility Critique, and Structured Rubric Scoring—IdeaMate guarantees predictable execution times ($p90 < 30\text{s}$), deterministic Pydantic schema validation, and verified citation provenance. Crucially, this gives student hackathon teams concrete, actionable diagnostic feedback while leaving creative decision-making firmly in human hands.
