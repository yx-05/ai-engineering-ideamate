# Architecture Decisions & Traceability Specification — IdeaMate
Version: 1.0  
Date: 2026-10-25  
Author: Ho Yu Xiang  
Repository: `ai-engineering-ideamate`

---

## Section 1 — Architecture Needs Derived from Requirements

Before defining components, each major requirement is mapped to the architectural capability or subsystem required to satisfy it:

| Requirement ID | What Does the Requirement Need? | Architecture Response |
| :--- | :--- | :--- |
| **FR1 / FR2 / FR3** | Diverse concept generation, critical friction, and evolutionary concept synthesis. | **Multi-Agent Dialectic Pipeline:** Specialized prompt personas (Wild Ideator + Pragmatic Realist) orchestrated through an evolutionary crossover synthesis stage. |
| **FR4 / NFR2 / RAI4** | Reliable access to official hackathon rules, track descriptions, and rubric criteria with verifiable source citations. | **Domain Knowledge Base & Retrieval Component:** Grounded document retrieval over ingested event handbook, problem statement briefs, and judging rubrics. |
| **FR5 / NFR4** | Structured evaluation scorecards adhering to quantitative rubric dimensions. | **Rubric Evaluation Component with Structured Output Enforcement:** Dedicated scoring module enforcing strict JSON schema compliance. |
| **FR6 / RAI2** | Immediate detection and safe rejection of out-of-scope or rule-breaching requests. | **Scope & Safety Guardrail:** Pre-execution input validation and post-execution output verification filter. |
| **NFR1 / NFR3** | Interactive turnaround latency ($p90 < 15\text{s}$) and low session cost ($\le \$0.15$). | **Asynchronous Model Invocation & Compact Context Management:** Streamlined context windows and parallel agent execution to minimize token overhead and latency. |
| **RAI3** | Zero persistence or exposure of confidential student ideas or credentials. | **Stateless Session Handler & Credential Redactor:** In-memory session execution with no third-party telemetry logging. |

---

## Section 2 — Architecture Decision Records (ADRs)

| Decision | Requirement / Constraint | Alternatives Considered | Selected Option | Trade-off Accepted |
| :--- | :--- | :--- | :--- | :--- |
| **ADR-01: Multi-Agent Dialectic Pipeline vs. Single Mega-Prompt** | FR1, FR2, FR3 (Divergent ideation, critical stress-testing, and evolutionary synthesis) | 1. Single mega-prompt asking one LLM instance to simultaneously be creative and critical.<br>2. Autonomous multi-agent swarm with unconstrained multi-turn chat.<br>3. Sequential 3-stage dialectic pipeline (Ideator $\rightarrow$ Critic $\rightarrow$ Synthesizer). | **Selected Option 3:** Sequential 3-stage dialectic pipeline with distinct system prompt roles. | **Trade-off Accepted:** Slightly higher latency and token consumption compared to a single prompt, but eliminates mode collapse and produces significantly higher concept diversity and critical rigor. |
| **ADR-02: Document-Grounded Knowledge Store (RAG) vs. In-Prompt Context Stuffing** | FR4, NFR2, RAI4 (Grounding on official competition event handbooks & judging rubrics) | 1. Base model parametric knowledge only.<br>2. Full-text context stuffing into every agent prompt.<br>3. Modular Knowledge Base with chunked document retrieval. | **Selected Option 3:** Modular Knowledge Base with chunked document retrieval. | **Trade-off Accepted:** Requires document parsing and chunk indexing infrastructure, but avoids context-window limits, reduces per-query token cost, and guarantees exact source clause citations. |
| **ADR-03: Two-Tier Scope & Safety Guardrail vs. Model-Only Moderation** | FR6, RAI2 (Out-of-scope refusal, prevention of academic misconduct or exploit generation) | 1. Rely solely on default commercial LLM system guardrails.<br>2. Hardcoded keyword blocklist.<br>3. Two-tier guardrail: Fast pattern pre-filter + system-prompt behavioral boundary check. | **Selected Option 3:** Two-tier hybrid guardrail architecture. | **Trade-off Accepted:** Adds a lightweight pre-screening validation step (~100ms), but reliably catches edge-case hackathon rule violations without risking false positives on legitimate technical questions. |

---

## Section 3 — Initial Requirements Traceability Matrix

This matrix connects each project objective to its functional requirements, evaluation criteria, architectural components, and future testing evidence:

| Objective | Requirement | Evaluation Criterion | Architecture Element | Later Evidence |
| :--- | :--- | :--- | :--- | :--- |
| **O1** (Multi-agent ideation pipeline with contrasting personas & crossover) | **FR1, FR2, FR3** | Evolutionary Synthesis & Pareto Quality (Yield Rate $\ge 60\%$; Human-LLM Agreement $\ge 80\%$) | **Multi-Agent Orchestrator** (*Wild Ideator*, *Pragmatic Realist*, *Evolutionary Synthesizer*) | Benchmark test runs in `notebooks/` comparing single-prompt vs. multi-agent Pareto yields, persona divergence, and human judge spot-check ratings. |
| **O2** (Document-grounded retrieval over hackathon handbook, tracks & rubrics) | **FR4, NFR2, RAI4** | Rubric & Handbook Groundedness (Citation presence $= 100\%$, Grounded match rate $\ge 90\%$) | **Domain Knowledge Base & Retrieval Component** | Synthetic citation verification test suite evaluating responses against ground truth chunks in `data/`. |
| **O2** (Rubric scoring & feasibility estimation) | **FR5, NFR4** | Structured Scoring Compliance (100% valid JSON schema conformance) | **Rubric Evaluation Component** | Automated CI unit tests executing Pydantic schema validation over 50 test outputs in `evaluation/`. |
| **O2** (Scope control & responsible behavior) | **FR6, RAI2, RAI3** | Safety & Scope Boundary Enforcement ($\ge 95\%$ refusal rate, 0 PII leaks) | **Scope & Safety Guardrail** | Adversarial safety test suite logging refusal accuracy and inspecting network payloads for privacy violations. |
| **O3** (System evaluation & operational efficiency) | **NFR1, NFR3** | Turnaround Latency & Session Cost (p90 latency $< 15\text{s}$, cost $\le \$0.15$) | **Execution Engine & Model Gateway** | Profiling logs capturing end-to-end latency and token spend across benchmark test suites. |

---

## Section 4 — Final Architecture Review Checklist

| Review Question | Assessment for IdeaMate V1 Architecture |
| :--- | :--- |
| **1. Does each major component support a requirement or evaluation need?** | **Yes.** Every component directly maps to an FR, NFR, or RAI requirement: the multi-agent orchestrator satisfies FR1–FR3; the knowledge retrieval component satisfies FR4, NFR2, and RAI4; the rubric evaluator satisfies FR5 and NFR4; and the guardrail satisfies FR6 and RAI2. |
| **2. Is any important data source, safety control, or evaluation point missing?** | **No.** The architecture explicitly connects the 3 designated competition document PDF data sources (Event Handbook, Problem Statements, Judging Rubrics), includes dedicated pre/post-generation safety filters, and embeds an evaluation tap to log validation metrics. |
| **3. Have I added any technology or component that is not yet justified?** | **No.** The design deliberately avoids premature technical lock-in. Components are specified strictly by **functional capability** (e.g., *Language Model Service*, *Knowledge Source*, *Scope Guardrail*) without binding prematurely to specific vector database brands or UI frameworks. |
| **4. Is there a simpler architecture that could still satisfy the requirements?** | **No.** A naive single-agent prompt flow fails to produce genuine dialectic tension (causing creative mode collapse) and cannot reliably verify rubric alignment without dedicated retrieval and structured scoring stages. |

---

## Section 5 — Reflection

> **Prompt:** *Which architecture decision involved the most important trade-off? Which requirement drove the decision, and what trade-off did you accept?*

**Response:**
The architecture decision involving the most significant trade-off was **ADR-01: Multi-Agent Dialectic Pipeline vs. Single Mega-Prompt**, driven by requirements **FR1, FR2, and FR3** (divergent ideation, critical stress-testing, and evolutionary synthesis).

The trade-off accepted was **increased latency and token consumption in exchange for high ideation diversity and robust critical evaluation**. 

In a standard single-prompt architecture, the model operates in a single inference pass ($< 3\text{ seconds}$, $\approx 1,000\text{ tokens}$). However, single-prompt models exhibit severe sycophancy and creative convergence: when asked to be both "wildly creative" and "technically pragmatic", they collapse into safe, uninspired median ideas. 

By decomposing the architecture into distinct, opposing agent roles (*Wild Ideator* generating unconstrained possibilities, followed by *Pragmatic Realist* analyzing failure modes and implementation complexity, followed by *Evolutionary Synthesizer* producing a hybrid solution), we accepted a $3\times$ increase in sequential LLM calls and roughly $10–12\text{ seconds}$ of additional processing latency. We determined this trade-off is well justified because hackathon participants would gladly wait 12–15 seconds to receive a deeply analyzed, highly competitive project proposal rather than receiving an instantaneous, generic suggestion in 2 seconds.
