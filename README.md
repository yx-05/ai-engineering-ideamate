# IdeaMate — Your Hackathon Scoping & Rubric Copilot

> A document-grounded AI engineering copilot that evaluates hackathon ideas against challenge problem statements and judging rubrics, identifies competitive differentiation opportunities, stress-tests 24–48h technical feasibility, and prioritises an achievable MVP.

## 1. Problem Evidence

### Problem: Difficulty transitioning from ideation to a feasible, deliverable prototype during time-constrained hackathons.

Hackathon teams must rapidly transform an open-ended problem statement into a working prototype within a limited period, commonly 24–48 hours. This requires teams to understand the problem, identify relevant constraints, select an appropriate technical approach, allocate resources and prioritise implementation tasks. Insufficient problem exploration or unrealistic scope decisions may result in solutions that are technically ambitious but incomplete, poorly aligned with the challenge requirements or difficult to demonstrate.

### Evidence 1: Reduced emphasis on early-stage problem definition.

Flus and Hurst (2021), in *Experiences of Design at Hackathons: Initial Findings from an Interview Study*, investigated the design processes of 10 hackathon participants from different disciplines and experience levels. Their findings revealed that hackathon participants placed less emphasis on the early stages of the design process, particularly problem definition, while giving greater attention to the final pitching stage. The authors associated these differences with the limited duration of hackathons and highlighted the effects of time constraints on design iteration. This suggests that compressed development timelines can discourage thorough problem exploration before teams commit to technical solutions.

### Evidence 2: The importance of iterative prototyping and informed design decisions.

Goudswaard et al. (2024), in *What, How and When Should I Prototype? An Empirical Study of Design Team Prototyping Practices at the IDEA Challenge Hackathon*, analysed 203 prototypes produced by four independent teams during a four-day hackathon. Their study investigated how teams used prototypes to explore design possibilities, develop solutions and support decision-making. The findings demonstrate the importance of prototyping as an iterative activity throughout the design process, rather than treating it solely as a final implementation stage. This highlights the need for teams to make informed decisions about what to prototype and when, particularly when working with limited time and resources.

### Problem Implication

These studies motivate the need for structured support during the transition from problem understanding to implementation planning. In particular, teams could benefit from assistance in verifying challenge requirements, evaluating technical feasibility and prioritising a realistically deliverable minimum viable product (MVP).

---

## 2. Existing Approaches

### 2.1 General-purpose Large Language Models (LLMs)

General-purpose LLMs, including ChatGPT, Claude and Gemini, can interpret natural-language problem statements, summarise documents, generate project ideas and provide technical recommendations.

However, existing research identifies limitations relevant to their application in hackathon planning:

* **Sycophancy and confirmation bias:** Sharma et al. (2024) demonstrated that reinforcement learning from human feedback can encourage language models to produce responses that align with users' stated beliefs rather than consistently prioritising truthful responses. In a hackathon planning context, this raises the concern that an LLM may reinforce a team's preferred architecture instead of critically examining its feasibility.
* **Long-context information retrieval:** Liu et al. (2024) demonstrated that language models may perform worse when relevant information appears in the middle of long input contexts. This creates a potential reliability concern when analysing extensive hackathon handbooks containing detailed eligibility requirements, prohibited technologies, sponsor API conditions and judging criteria.
* **LLM-based evaluation limitations:** Zheng et al. (2023) investigated position, verbosity and self-enhancement biases in LLM-as-a-Judge systems. Although LLM-based evaluation can approximate human preferences, these biases highlight the importance of structured evaluation criteria and validation against human assessments when scoring proposed projects.

These findings motivate the use of evidence-grounded document retrieval, adversarial feasibility assessment and structured evaluation rather than relying exclusively on unconstrained conversational prompting.

### 2.2 Project Inspiration Platforms

* **Devpost and GitHub Topics:** Platforms such as Devpost and GitHub provide repositories of previously developed hackathon projects, enabling participants to explore existing implementations, technical approaches and project ideas. However, these resources primarily provide reference projects rather than an integrated planning workflow that evaluates a team's proposed solution against a newly supplied challenge handbook, technical constraints, available resources and judging rubric.
* **HackSpot:** HackSpot is an AI-powered hackathon ideation platform that generates project ideas based on a hackathon theme, technology stack and available development time. Its advertised features include ranked ideas, scoped MVPs, judging-oriented recommendations and sponsor integration. Its existence demonstrates that time-aware project ideation and MVP scoping are already being addressed by specialised tools. Therefore, the proposed project should not claim these capabilities as independently novel. Instead, its differentiation should be investigated in the depth of document-grounded constraint verification, evidence traceability and systematic feasibility auditing.
* **Idea Forge:** Idea Forge is an open-source agentic hackathon ideation and validation system. Its documented architecture includes independent idea generation and iterative research-and-critique workflows. It evaluates ideas using dimensions such as innovation, feasibility, impact, demonstration potential, technical depth and market fit. This demonstrates that agent-based idea generation and critique-driven refinement are existing approaches. However, its documented workflow does not establish the same level of integration between official challenge-document evidence, traceable requirement verification and implementation-level scope contracts proposed in this project.

### 2.3 Multi-Agent Debate Systems

Liang et al. (2024) proposed a Multi-Agent Debate framework in which multiple LLM agents exchange arguments and a judge manages the debate to encourage divergent thinking and improve reasoning.

Their research demonstrates the potential of multi-agent interaction for exploring alternative perspectives. However, general-purpose debate is not equivalent to a specialised hackathon feasibility assessment. The proposed system focuses on applying structured agent collaboration to challenge-document verification, technical feasibility analysis and rubric-aligned project planning.

---

## 3. Project / Engineering Gap

Although existing LLMs and agentic systems support document analysis, idea generation and iterative critique, there remains an engineering opportunity to integrate these capabilities into a systematic, evidence-grounded workflow for hackathon project planning.

The proposed project investigates four related engineering challenges:

1. **Unverified feasibility assessment:** General-purpose LLMs can generate technically sophisticated project proposals, but their recommendations may align with users' assumptions rather than rigorously examining implementation constraints. A dedicated adversarial assessment process is needed to challenge proposed architectures, identify dependencies, evaluate integration risks and determine whether essential functionality can realistically be completed within the available time.
2. **Insufficient traceability between challenge requirements and project decisions:** Long-context LLM research demonstrates that relevant information can be overlooked depending on its position within lengthy inputs. A document-grounded retrieval approach could extract challenge requirements and link each extracted constraint to its original source passage. This would allow project recommendations and feasibility assessments to be checked against the official documentation rather than relying solely on generated summaries.
3. **Lack of systematic rubric-aligned evaluation:** LLM-based evaluation can exhibit biases, including position and verbosity effects. A structured rubric assessment mechanism is therefore needed to evaluate proposed projects against explicit judging criteria. Rather than producing an isolated overall score, the system should identify which criteria are satisfied, partially addressed or missing, together with supporting evidence and potential areas for improvement.
4. **Unstructured implementation planning and scope management:** Conversational LLMs can generate extensive feature lists and ambitious architectural recommendations. However, these outputs do not necessarily translate into an actionable development plan. The proposed system introduces structured project-planning contracts, using validated JSON schemas to distinguish demo-critical Must-Have features from optional extensions and an explicit Cut List. These contracts can provide a machine-readable basis for implementation prioritisation and scope monitoring.

## Project Objectives
- **O1 – Idea Evaluation and Feasibility:** To design an automated idea evaluation, scoping and feasibility analysis workflow that assesses candidate hackathon concepts against challenge problem statements, judging criteria and 24–48-hour technical constraints, while identifying competitive weaknesses and high-risk implementation bottlenecks.
- **O2 – Document-Grounded Development:** To develop the proposed solution by integrating document-grounded retrieval (RAG) with structured idea assessment, technical feasibility analysis and MVP prioritisation, using official hackathon rulebooks, challenge briefs and judging criteria.
- **O3 – System Evaluation:** To evaluate the effectiveness of the proposed system in assessing problem statement alignment, rubric competitiveness, technical feasibility, answer groundedness and inference latency against a conventional LLM-based approach.

## Target Users
Student software developers, university hackathon participants, product designers, and early-career engineers participating in competitive technology sprint events.

## Data Sources
- **Source 1 (Hackathon Handbook):** Official Hackathon Event Handbook — `https://drive.google.com/file/d/1QfYvryftsj6xutkkRqge2yYxcMvCvCTa/edit`
- **Source 2 (Problem Statements & Tracks):** Official Hackathon Challenge Problem Statements & Track Briefs — `https://docs.google.com/document/d/1JoVbykR_yntJluzyYIPKjsKjJScGiO1XzyCS853dy1I/edit?tab=t.xjoz9e8ibjry`
- **Source 3 (Judging Rubric & Evaluation Criteria):** Official Hackathon Judging Rubrics & Evaluation Criteria — `https://docs.google.com/document/d/1XBvk2JUH4olXLKbful507FES8F2gD8kaYPCpE5tCmic/edit?tab=t.0`

## Weekly Progress
| Week | Focus | Deliverable | Status |
| :---: | :--- | :--- | :---: |
| W1 | System map + project scope | [`docs/week1_project_scope.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week1_project_scope.md) | [x] |
| W2 | Requirements, evaluation criteria & V1 architecture | [`docs/week2_requirements.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week2_requirements.md), [`docs/week2_architecture_decisions.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week2_architecture_decisions.md), [`docs/week2_architecture_v1.png`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week2_architecture_v1.png), [`docs/week2_evaluation_criteria.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week2_evaluation_criteria.md) | [x] |
| W3 | Data Engineering, Lineage & V1 Pipeline | [`notebooks/week3_pipeline.ipynb`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/notebooks/week3_pipeline.ipynb), [`docs/week3_data_inventory.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week3_data_inventory.md), [`docs/week3_pipeline_decisions.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week3_pipeline_decisions.md), [`docs/week3_pipeline_diagram.png`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week3_pipeline_diagram.png) | [x] |

## Week 1 Deliverables — Project Scoping
- **Project Scope Document:** [`docs/week1_project_scope.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week1_project_scope.md)

## Week 2 Deliverables — Requirements & V1 Architecture
- **Requirements Specification (FR1–6, NFR1–5, RAI1–4):** [`docs/week2_requirements.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week2_requirements.md)
- **Architecture Decisions & Traceability Matrix (ADR-01 to 03):** [`docs/week2_architecture_decisions.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week2_architecture_decisions.md)
- **V1 System Architecture Diagram:** [`docs/week2_architecture_v1.png`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week2_architecture_v1.png) & [`.drawio`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week2_architecture_v1.drawio)
- **Evaluation Criteria & Reflection:** [`docs/week2_evaluation_criteria.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week2_evaluation_criteria.md)

## Week 3 Deliverables — Data Engineering & V1 Pipeline
- **Proposal Report Draft (Section 5 — Data Engineering & Quality):** [`docs/section5_data_engineering_and_quality.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/section5_data_engineering_and_quality.md)
- **Executable Pipeline Notebook:** [`notebooks/week3_pipeline.ipynb`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/notebooks/week3_pipeline.ipynb)
- **Data Inventory & Checkpoint A Evidence:** [`docs/week3_data_inventory.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week3_data_inventory.md)
- **Pipeline Workflow Diagram:** [`docs/week3_pipeline_diagram.png`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week3_pipeline_diagram.png) & [`.drawio`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week3_pipeline_diagram.drawio)
- **Pipeline Decisions, Stage Contracts & Trade-offs:** [`docs/week3_pipeline_decisions.md`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/docs/week3_pipeline_decisions.md)
- **Part B Prepared Data & Lineage Manifest:** [`data/processed/prepared_text.jsonl`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/data/processed/prepared_text.jsonl) & [`data/week3_manifest.json`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/data/week3_manifest.json)
- **Part C Executed Pipeline Output & Manifest:** [`data/pipeline_v1/documents/prepared_text.jsonl`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/data/pipeline_v1/documents/prepared_text.jsonl) & [`data/pipeline_v1/documents/pipeline_manifest.json`](file:///Users/Admin/Documents/GitHub/ai-engineering-ideamate/data/pipeline_v1/documents/pipeline_manifest.json)
