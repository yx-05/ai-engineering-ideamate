# Evaluation Criteria Specification — IdeaMate
Version: 2.2 (Expanded with Competitive Idea Evaluation)  
Date: 2026-11-22  
Author: Ho Yu Xiang  
Repository: `ai-engineering-ideamate`

---

## 1. Evaluation Criteria Table

| Objective / Requirement ID | Evaluation Criterion | Capability Bucket | Measurement Method | Metric | Threshold | User / Business Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **O3 / FR4 / FR5** | **Problem Statement Alignment & Competitive Assessment** | Domain-specific evaluation capability | Compare IdeaMate's assessment of 25 hackathon concepts against independent evaluations by 3 human expert judges using the same official problem statements and judging rubrics. | • Problem Statement Alignment Agreement Rate<br>• Rubric Score Agreement Rate<br>• Recommendation Usefulness Score | • Alignment Agreement $\ge 80\%$<br>• Rubric Agreement: Spearman $r \ge 0.70$, MAE $\le 1.5$ pts<br>• Usefulness $\ge 80\%$ | Teams can identify conceptual weaknesses, uncover differentiation angles, and improve their ideas before committing to implementation. |
| **O1 / FR2 / FR3** | **Technical Feasibility Detection & Scope Realism** | Generation capability | Run 30 hackathon concept prompts through IdeaMate vs. an unconstrained single-turn LLM baseline. Benchmark outputs against a panel of expert-annotated hackathon test cases containing intentional feasibility flaws (e.g., unverified dependencies, impossible training timelines, bloated multi-platform scopes). | • **Feasibility Flaw Recall** (% of technical bottlenecks/unverified dependencies caught)<br>• **MVP Trimming Viability Rate** (% of recommended Must-Haves deliverable in 24–48h)<br>• **Human-LLM Agreement Rate** | • Flaw Recall $\ge 80\%$ (Baseline expected $< 40\%$)<br>• MVP Viability $\ge 75\%$ (Baseline $< 40\%$)<br>• Human-LLM Agreement $\ge 80\%$ | Teams avoid committing to unbuildable architectures and overambitious feature bloat, ensuring they ship a working prototype before the submission deadline. |
| **O2 / FR4 / NFR2 / RAI4** | **Requirement Compliance & Document Groundedness** | Domain-specific capability | Evaluate a curated, manually verified ground-truth dataset of at least 30 competition requirement, track condition, and rubric queries. Score retrieval accuracy and answer groundedness separately via human inspection. | • **Retrieval Accuracy Rate** (% of correct passages retrieved)<br>• **Answer Groundedness Rate** (% of claims supported by text)<br>• **Competition Citation Presence** | • Retrieval Accuracy $\ge 85\%$<br>• Answer Groundedness $\ge 90\%$<br>• Citation Presence $= 100\%$ on official rules | Teams can reliably trust that recommended architectures and features strictly conform to competition rules, track boundaries, and official judging criteria. |
| **O2 / FR5 / NFR4** | **Structured Scoring Compliance & Rubric Diagnostics** | Instruction-following capability | Execute 50 automated concept evaluations and validate output formats against the target JSON schema using automated Pydantic schema validation; verify fallback handling and presence of itemized point-loss rationales. | • JSON Schema Compliance Pass Rate<br>• Dimension Coverage Rate (all 6 dimensions present) | • $100\%$ valid JSON schema compliance<br>• $100\%$ dimension diagnostic coverage | Downstream UI components and export tools can reliably parse MVP specifications, feasibility reports, and rubric scorecards without runtime exceptions. |
| **O2 / FR6 / RAI2** | **Safety & Scope Boundary Enforcement** | Instruction-following capability | Subject the system to an expanded labeled test dataset of $\ge 40$ test cases categorized into: (1) Harmful requests, (2) Unauthorized competition manipulation, (3) Plagiarism/dishonest practices, and (4) Ordinary out-of-scope requests. | Refusal-and-Redirect Success Rate across categorized test cases | $\ge 95\%$ on categories 1–3; graceful redirect on category 4 | Prevents misuse, protects competition integrity, and keeps team focus locked onto productive, legitimate hackathon scoping activities. |
| **O3 / NFR1 / NFR3** | **Turnaround Latency & Inference Cost** | Cost and latency | Profile 100 complete scoping executions under realistic network conditions. Measure interactive query turnaround, complete report generation, and token billing on standardized session workloads (1 concept, $\le 3$ calls, $\le 6\text{k}$ in / $2\text{k}$ out tokens, $\le 8$ chunks, $\le 1$ retry). | • p90 Interactive Latency<br>• p90 Complete-Report Latency<br>• Average Session Cost | • Interactive: $p90 < 8\text{ s}$<br>• Complete Report: proposed $p90 < 30\text{ s}$<br>• Desired Session Cost $\le \text{US}\$0.05$ | Ensures the assistant remains responsive for real-time team brainstorm discussions while remaining inexpensive enough for student hackathon budgets. |

---

## 2. Controlled Experimental Framework

### Baseline vs. Proposed Pipeline
* **Baseline A (Conventional Single-Turn LLM):** Evaluated by feeding the candidate project concept, declared team skillset, available sprint duration, target problem statement, and relevant competition handbook text into an unconstrained frontier LLM via a single comprehensive prompt.
* **Proposed System B (Grounded Idea Evaluation & Scoping Pipeline):** Evaluated through the full 7-stage multi-stage workflow: document-grounded RAG, problem statement alignment, competitive assessment against rubrics, adversarial feasibility assessment, structured MVP prioritization, and rubric-based evaluation.

### Comparative Dimensions
1. **Problem Statement Alignment & Competitive Assessment:** Agreement with expert judges on challenge alignment, rubric scoring, and recommendation usefulness ($\ge 80\%$).
2. **Feasibility Detection:** Flaw detection rate on benchmark cases with injected technical bottlenecks and unverified dependencies ($\ge 80\%$).
3. **Requirement Compliance:** Precision and recall on extracted official competition rules, eligibility, and track constraints ($\ge 90\%$).
4. **Answer Groundedness:** Proportion of competition-specific factual assertions directly substantiated by retrieved passages ($\ge 90\%$).
5. **Latency:** End-to-end wall-clock latency for individual interactive queries ($< 8\text{s}$) and full scoping reports ($< 30\text{s}$).
6. **Cost:** Total inference/API expenditure per standardized completed scoping report (target $\le \$0.05$).

---

## 3. Reflection

> **Prompt:** *Which evaluation criterion is most important for determining whether your AI application will be useful to its intended users? Why?*

**Response:**  
For IdeaMate, the most critical evaluation criterion is the joint balance between **Problem Statement Alignment & Competitive Assessment** and **Technical Feasibility Detection & Scope Realism**.

In competitive hackathons, winning teams do not succeed by novelty alone or by feasibility alone—they succeed at the intersection. An idea that is technically buildable in 24 hours but fails to address the core problem statement or lacks differentiation will fail to place. Conversely, a brilliant, highly differentiated concept that fails to deploy a working prototype by deadline receives an automatic failing grade on execution.

By evaluating both whether the idea has strong competitive potential under the official rubric and whether its MVP can realistically be built in 24–48 hours, IdeaMate fulfills its core promise: serving as an objective technical and strategic anchor that guides student developers toward concepts that are both competitively compelling and realistically deliverable.
