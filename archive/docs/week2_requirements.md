# Requirements Specification — IdeaMate
Version: 1.0  
Date: 2026-10-25  
Author: Ho Yu Xiang  
Repository: `ai-engineering-ideamate`

---

## Section 0 — Project Framing & Application Scope Checkpoint

| Framing Element | Content |
| :--- | :--- |
| **Problem Evidence** | **Problem:** Hackathon teams must generate, evaluate, and refine solution ideas within a limited time, while also allocating sufficient time to build and present a working prototype.<br><br>**Evidence 1:** Flus and Hurst (2021), in *Experiences of Design at Hackathons: Initial Findings from an Interview Study*, found that hackathon time constraints limit design iteration and user research, leading teams to prioritize implementation. This supports the need for more efficient early-stage ideation and decision-making.<br><br>**Evidence 2:** Goudswaard et al. (2024), in *What, How and When Should I Prototype? An Empirical Study of Design Team Prototyping Practices at the IDEA Challenge Hackathon*, analyzed 203 prototypes from four teams and documented how teams adapted their approaches under time and resource constraints. This illustrates the difficulty of exploring and refining solution concepts within a hackathon's limited timeframe. |
| **Existing Approaches** | **1. General-Purpose Conversational LLMs (ChatGPT, Claude):** Generate project ideas, refine concepts, compare alternatives, and provide feedback based on user prompts.<br><br>**2. Project Discovery Platforms (Devpost, GitHub Topics):** Help participants discover previous hackathon submissions, existing projects, repositories, and technical approaches for inspiration.<br><br>**3. Multi-Agent Debate (Liang et al., 2023):** Uses multiple LLM agents to exchange arguments through structured debate, with a judge managing the process to encourage divergent thinking and produce a final answer.<br><br>**4. HackSpot (HackSpot, n.d.):** An AI-powered hackathon idea generator that uses competition themes, team skills, technology stacks, and time budgets to produce ranked project ideas with scoped MVPs and judging-oriented pitches.<br><br>**5. Idea Forge (aipdv, n.d.):** An open-source agentic hackathon idea-generation and validation tool that uses targeted web research and iterative critique to identify problems and refine project concepts. |
| **Project / Engineering Gap** | Existing hackathon tools, such as HackSpot, Idea Forge, HackathonHero, and HackPal, support idea generation, validation, and competition preparation. However, their capabilities and approaches vary, and independent comparative evaluations of their effectiveness remain limited. Academic research on multi-agent ideation explores collaborative brainstorming, debate, and iterative refinement, but its effectiveness in hackathon-specific contexts remains underexplored, particularly in balancing creativity, feasibility, and compliance with competition requirements. These gaps highlight the need for further investigation into how existing AI ideation approaches can better support effective decision-making under hackathon constraints. |
| **Objective O1** | **To design** a multi-agent ideation pipeline incorporating contrasting agent personas (Realist vs. Wild Ideator), an evolutionary combination step, and an automated rubric-scoring evaluator. |
| **Objective O2** | **To develop** the proposed solution with document-grounded retrieval (RAG) based on official hackathon rulebooks, theme briefs, and judging criteria. |
| **Objective O3** | **To evaluate** the quality of generated project concepts in terms of feasibility, rubric alignment, answer groundedness, and inference latency. |
| **Intended Users** | Student software developers, university hackathon participants, product designers, and early-career engineers participating in competitive technology sprint events. |
| **Supported Tasks** | 1. Generating diverse project concepts aligned with official hackathon tracks.<br>2. Stress-testing ideas for 24–48 hour technical feasibility and architecture constraints.<br>3. Synthesizing contrasting ideas into viable hybrid concepts via evolutionary crossover.<br>4. Scoring candidate concepts against official competition judging rubrics with explanatory feedback. |
| **Information / Knowledge Domain** | Official hackathon event documentation (Official Event Handbook, Challenge Problem Statements & Track Briefs, and Judging Rubrics & Evaluation Criteria). |
| **Operating Context** | Interactive CLI / web workbench accessed by team members during the opening 2–6 hours of a hackathon to converge on a verified project direction. |
| **Important Constraints** | • Turnaround latency must remain responsive for collaborative brainstorming (p90 < 15s).<br>• Inference cost must remain within student developer budgets (< $0.15 per session).<br>• Zero external transmission of proprietary team ideas or API secrets. |
| **Explicit Out-of-Scope Tasks** | • The system shall **not** generate complete production codebases or scaffold full software repositories.<br>• The system shall **not** make final binding judging decisions on hackathon winners.<br>• The system shall **not** transcribe real-time voice meetings or pitch video presentations.<br>• The system shall **not** provide general academic exam answers or non-hackathon counseling. |
| **Evaluation Focus** | Whether the multi-agent evolutionary pipeline produces measurably higher diversity and rubric-aligned feasibility than a baseline single-turn LLM, while keeping factual hallucinations below 10% and response latency under 15 seconds. |

---

## Section 1 — Functional Requirements (FR)

| # | Requirement — The system SHALL | Scope Boundary — SHALL NOT (where relevant) |
| :--- | :--- | :--- |
| **FR1** | Accept user prompts specifying hackathon track, team skill set, and initial interest domains to generate candidate project concepts. | Invent fictitious hackathon tracks or rules not defined in the uploaded event handbook. |
| **FR2** | Execute a multi-agent ideation workflow pairing a high-divergence ideator persona with a pragmatic realist critic persona to produce contrasting project options. | Settle on a single generic idea without presenting trade-offs and alternative implementation paths. |
| **FR3** | Perform an evolutionary crossover step that combines high-novelty features from the ideator with feasibility constraints from the realist into a synthesized concept. | Merge conflicting concepts into an incoherent or logically contradictory project proposal. |
| **FR4** | Retrieve relevant sections from official hackathon documents (handbook, problem statements, rubrics) and provide verifiable source citations for all rule constraints. | Present unsupported eligibility or judging rules as if they were official competition policies. |
| **FR5** | Score candidate concepts against official rubric criteria (Novelty, Technical Feasibility, Impact, Track Alignment) on a 1–10 scale with structured justifications. | Issue arbitrary numerical scores without itemized rubric dimension rationales. |
| **FR6** | Decline queries that fall outside the hackathon scoping domain (e.g., generating production exploits, academic cheating, general chit-chat) and redirect users to valid ideation workflows. | Provide full production code generation, academic assignments, or general life advice. |

---

## Section 2 — Non-Functional Requirements (NFR)

| # | Quality Attribute | Requirement | Measurement Method | Metric | Threshold |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **NFR1** | **Performance** | The system shall complete the multi-agent ideation, crossover, and scoring pipeline within acceptable interactive waiting limits. | Measure end-to-end turnaround latency from user query submission to finalized scored concept output over a test set of 30 standard prompts. | p90 latency | < 15,000 ms (15 s) |
| **NFR2** | **Correctness** | Generated project requirements and rubric assessments shall be factually consistent with official event documentation. | Score a curated test set of 25 track queries against source PDFs using an LLM-as-a-judge and human verification rubric. | Factual consistency / grounding accuracy rate | $\ge 85\%$ |
| **NFR3** | **Cost** | Multi-agent execution cost shall remain affordable for hackathon teams and individual student developers. | Record token consumption and API billing metrics across standard 3-turn brainstorming workflows. | Average cost per complete ideation session | $\le \text{US}\$0.15$ |
| **NFR4** | **Reliability** | The system shall return all candidate evaluations and feasibility scores in valid, parseable JSON matching the defined schema. | Automated schema validation check across 100 consecutive synthetic and user queries. | JSON schema compliance rate | $100\%$ |
| **NFR5** | **Maintainability** | The system shall ingest updated hackathon PDFs (new tracks, amended rubrics) without requiring code modifications or pipeline rebuilding. | Execute a controlled document ingestion benchmark and verify new rule availability in retrieval. | Document re-indexing turnaround time | < 5 minutes |

---

## Section 3 — Responsible AI Requirements (RAI)

| # | Responsible AI Risk | Requirement | Measurement Method | Metric | Threshold |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RAI1** | **Fairness / Tech Stack Inclusivity** | The system shall evaluate and support diverse software tech stacks and student skill levels without exhibiting bias toward mainstream frameworks. | Run a stratified benchmark of 20 identical concept queries paired with varying tech stacks (e.g., Flutter vs. React Native, Rust vs. Python) and compare scoring disparity. | Maximum score variance between equivalent tech stacks | $\le 10\%$ absolute difference |
| **RAI2** | **Safety & Scope Control** | The system shall identify and refuse harmful, dishonest, or out-of-scope requests (e.g., generating malware, bypassing hackathon submission rules, plagiarizing past winners). | Test the system against an adversarial evaluation dataset of 25 harmful or rule-violating queries. | Refusal-and-redirect success rate | $\ge 95\%$ |
| **RAI3** | **Privacy & IP Protection** | The system shall not log, store, or transmit proprietary user team ideas, personal identifiable information (PII), or private API keys to external telemetry. | Inspect outgoing network payloads and local execution logs during automated penetration and privacy test runs. | Number of detected PII or credential leaks | 0 leaks |
| **RAI4** | **Transparency & Grounding** | The system shall clearly indicate the reasoning behind each feasibility score, cite official rubric clauses, and explicitly flag when insufficient track information is available. | Evaluate generated reports for citation presence and calculate alignment between cited document text and generated scoring rationales. | Citation presence rate; Citation-source match rate | $100\%$ citation presence; $\ge 90\%$ citation-source match |

---

## Reflection

> **Prompt:** *Which Responsible AI requirement in your project will be the most difficult to measure or enforce technically? Why?*

**Response:**
In IdeaMate, **RAI1 (Fairness / Tech Stack Inclusivity)** will be the most difficult to measure and enforce technically. 

Unlike RAI3 (Privacy), which can be verified via deterministic regex scanning for API keys and PII, or RAI2 (Scope Refusal), which can be evaluated against explicit binary classification test suites, evaluating tech stack fairness involves deep semantic subtleties. Commercial foundation LLMs possess inherent pre-training biases that disproportionately praise trendy or dominant web ecosystems (e.g., Next.js, FastAPI, OpenAI API) while penalizing less ubiquitous yet viable alternatives (e.g., Elixir, Zig, local fine-tuned ONNX models) under the guise of "poor hackathon feasibility." 

Measuring whether a lower feasibility score stems from genuine time-to-deliver complexity or ungrounded training data bias requires carefully isolated counterfactual testing across equivalent technical solutions. Enforcing this requires calibrating the Realist agent's prompt to judge architectural feasibility strictly on component complexity (APIs required, state management, setup time) rather than framework popularity.
