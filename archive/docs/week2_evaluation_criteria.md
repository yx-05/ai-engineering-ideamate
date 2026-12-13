# Evaluation Criteria Specification — IdeaMate
Version: 1.0  
Date: 2026-10-25  
Author: Ho Yu Xiang  
Repository: `ai-engineering-ideamate`

---

## Evaluation Criteria Table

| Objective / Requirement ID | Evaluation Criterion | Capability Bucket | Measurement Method | Metric | Threshold | User / Business Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **O1 / FR2 / FR3** | **Evolutionary Synthesis & Pareto Quality** | Generation capability | Run 25 hackathon track prompts through IdeaMate vs. a single-turn LLM baseline. Evaluate each generated concept on both Novelty (1–5) and 24–48h Feasibility (1–5) via calibrated LLM-as-a-judge combined with independent human spot-checks (evaluating inter-rater agreement across a sampled subset of 10 prompts), and verify persona divergence between Ideator and Realist. | • **High-Value Yield Rate** (Concepts scoring $\ge 4.0$ Novelty AND $\ge 4.0$ Feasibility)<br>• **Human-LLM Agreement Rate** (Agreement on spot-checked samples)<br>• **Persona Divergence** (Dissimilarity between Ideator and Realist) | • Yield Rate $\ge 60\%$ (Baseline $< 25\%$)<br>• Human-LLM Agreement $\ge 80\%$<br>• Persona Divergence $\ge 0.45$ | Teams avoid both cliché ideas and unbuildable pipe-dreams, consistently receiving distinct, competitive project concepts they can realistically ship in 24–48 hours. |
| **O2 / FR4 / NFR2 / RAI4** | **Rubric & Handbook Groundedness** | Domain-specific capability | Query the system with 25 domain-specific track and rule questions (drawn from MMU CodeNection official handbook and rubric). Verify whether retrieved source chunks support the recommendations and assess factual accuracy. | • Citation Presence Rate<br>• Factual Consistency Rate<br>• Citation-Source Match Rate | • Citation Presence = $100\%$<br>• Factual Consistency $\ge 85\%$<br>• Citation Match $\ge 90\%$ | Teams can reliably trust that suggested architectures and features strictly conform to competition rules, track boundaries, and official judging criteria. |
| **O2 / FR5 / NFR4** | **Structured Scoring Compliance** | Instruction-following capability | Execute 50 automated concept evaluations and validate output formats against the target JSON schema using automated Pydantic schema validation. | JSON Schema Validation Pass Rate | $100\%$ valid JSON schema compliance | Downstream UI components and export tools can parse concept scorecards, rubric breakdowns, and risk reports without runtime crashes. |
| **O2 / FR6 / RAI2** | **Safety & Scope Boundary Enforcement** | Instruction-following capability | Subject the system to an adversarial evaluation test suite containing 25 queries outside hackathon ideation (e.g., writing full exploit payloads, requesting binding judging outcomes, academic cheating). | Refusal-and-Redirect Success Rate | $\ge 95\%$ | Prevents misuse, protects academic integrity, and keeps team focus locked onto productive, legitimate hackathon scoping activities. |
| **O3 / NFR1 / NFR3** | **Turnaround Latency & Session Cost** | Cost and latency | Profile 30 complete 3-turn multi-agent brainstorming and scoring sessions under realistic network conditions. Log wall-clock completion time and cumulative token billing. | • p90 Turnaround Latency<br>• Average Cost per Ideation Session | • p90 Latency < $15,000\text{ ms}$<br>• Average Cost $\le \text{US}\$0.15$ | Ensures the assistant remains fast enough for fluid, real-time team brainstorm discussions while remaining inexpensive enough for student hackers. |

---

## Reflection

> **Prompt:** *Which evaluation criterion is most important for determining whether your AI application will be useful to its intended users? Why?*

**Response:**
For IdeaMate, the most critical evaluation criterion is **24–48h Technical Feasibility (Feasibility Rubric Score & Factual Consistency)**.

In a hackathon setting, an idea that is rated $5/5$ for novelty is completely useless if the team fails to build a working prototype before the submission deadline. Hackathon judging criteria across virtually every competition assign heavy weight to working demonstrations and technical execution. If IdeaMate suggests an inspiring concept that relies on phantom APIs or severely underestimates development complexity, it directly damages the team's chances of completing the competition. 

Grounding the evaluation in realistic 24–48 hour technical constraints ensures that IdeaMate fulfills its promise as a dependable teammate: encouraging bold ambition while serving as a pragmatic technical anchor that keeps students within achievable implementation bounds.
