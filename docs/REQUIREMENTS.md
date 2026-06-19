# REQUIREMENTS.md

## Document Overview
This document defines the **functional**, **non‑functional**, **constraints**, and **assumptions** for the **Toolsmith** project – an AI‑powered ideation platform that assists indie hackers and creators in generating, refining, and validating software‑tool ideas. All requirements are written to be **clear, testable, and shippable** within the scope of the existing Axentx ecosystem and data assets.

---

## 1. Functional Requirements (FR)

| ID | Description | Acceptance Criteria |
|----|-------------|----------------------|
| **FR‑1** | **User Authentication & Profile** | - Users can sign‑up / log‑in via email/password or OAuth (Google, GitHub). <br> - Auth tokens are JWT‑signed and expire after 24 h. <br> - Profile stores user preferences (e.g., target market, tech stack). |
| **FR‑2** | **Idea Generation** | - User submits a prompt (e.g., “AI tool for remote teams”). <br> - System returns **3‑5** distinct tool concepts within **2 seconds**. <br> - Each concept includes: title, short description, target persona, primary value proposition, and suggested tech stack. |
| **FR‑3** | **Idea Expansion** | - For any generated concept, user can request an **expanded brief** (feature list, MVP scope, revenue model). <br> - Output is ≤ 500 words and delivered within **3 seconds**. |
| **FR‑4** | **Market Validation** | - System queries the internal **query‑resp** dataset to produce: <br> 1. Estimated market size (TAM) range. <br> 2. Top 3 competitor products. <br> 3. Willingness‑to‑pay signal (high/medium/low). <br> - Validation score (0‑100) is displayed; a score ≥ 70 is considered “validated”. |
| **FR‑5** | **Idea Export** | - Users can export a concept as **Markdown**, **PDF**, or **JSON**. <br> - Export includes generation timestamp, user ID (hashed), and validation score. |
| **FR‑6** | **Feedback Loop** | - After export, users may rate the usefulness (1‑5 stars) and optionally provide free‑form feedback. <br> - Ratings are stored and fed back into the model fine‑tuning pipeline. |
| **FR‑7** | **Admin Dashboard** | - Internal admins can view usage metrics (requests per day, average latency, validation scores). <br> - Admins can trigger model re‑training using newly collected feedback data. |
| **FR‑8** | **API Access** | - Expose a **RESTful** endpoint `/api/v1/idea` that mirrors FR‑2‑FR‑4 functionality for third‑party integration. <br> - API requires an API key and respects rate limits (100 req/min per key). |
| **FR‑9** | **Data Privacy Controls** | - Users can request deletion of their personal data (GDPR “right to be forgotten”). <br> - Upon request, all user‑linked records are permanently removed within 24 h. |
| **FR‑10** | **Analytics & Logging** | - All requests and responses are logged to a centralized logging service (e.g., Elastic Stack). <br> - Logs contain request ID, timestamp, latency, and anonymized user hash. |

---

## 2. Non‑Functional Requirements (NFR)

| ID | Category | Requirement | Rationale / Metric |
|----|----------|-------------|--------------------|
| **NFR‑1** | **Performance** | 95 % of idea‑generation responses must be delivered ≤ 2 seconds; 99 % ≤ 3 seconds. | Guarantees interactive UX. |
| **NFR‑2** | **Scalability** | System must handle **10 k concurrent users** with auto‑scaling on AWS ECS/Fargate. | Supports growth spikes from marketing campaigns. |
| **NFR‑3** | **Reliability** | Achieve **99.9 % uptime** (max 43 min downtime/month). | SLA for paying users. |
| **NFR‑4** | **Security** | - All traffic TLS 1.2+. <br> - Secrets stored in AWS Secrets Manager. <br> - OWASP Top 10 mitigations applied. | Protects user data and IP. |
| **NFR‑5** | **Data Governance** | Use only licensed datasets listed in the company knowledge base (auto, instr‑resp, messages, query‑resp). No external data ingestion without legal review. | Compliance with licensing. |
| **NFR‑6** | **Observability** | Export Prometheus metrics for request latency, error rates, and model inference time. | Enables proactive monitoring. |
| **NFR‑7** | **Maintainability** | Codebase must have ≥ 80 % unit test coverage and adhere to the Axentx Python style guide. | Reduces technical debt. |
| **NFR‑8** | **Extensibility** | Architecture must allow swapping the inference engine (default: **vLLM**) with alternative models (e.g., SGLang) via a configuration flag. | Future‑proofing. |
| **NFR‑9** | **Compliance** | Store personal data in EU‑region S3 buckets when user locale is EU, otherwise US‑region. | GDPR/CCPA compliance. |
| **NFR‑10** | **Cost Efficiency** | Average inference cost per request must stay below **$0.005** (using current model pricing). | Keeps product financially viable. |

---

## 3. Constraints

1. **Model Stack** – Must use the **vLLM** inference engine (verified repo `vllm-project/vllm`) for all generation tasks. Switching to SGLang is optional but must not break existing pipelines.
2. **Data Limits** – Only the four internal datasets (auto, instr‑resp, messages, query‑resp) may be used for training/fine‑tuning. No external web‑scraping is permitted.
3. **Deployment Environment** – All services run on **AWS** (ECS/Fargate, RDS PostgreSQL, S3, CloudWatch). No on‑premise resources.
4. **Versioning** – The product must be released as a **Docker image** tagged with semantic versioning (`vX.Y.Z`). The CI pipeline must push to the Axentx Docker registry.
5. **Licensing** – All third‑party libraries must be compatible with **Apache‑2.0** or **MIT** licenses. No GPL dependencies.
6. **Rate Limiting** – Public API must enforce a hard limit of **100 requests per minute per API key**; exceeding returns HTTP 429.
7. **User Interface** – Front‑end is a **React** SPA served via AWS CloudFront; no server‑side rendering is allowed.

---

## 4. Assumptions

| ID | Assumption |
|----|------------|
| **A‑1** | Users have a stable internet connection; latency constraints are measured from the edge (CloudFront) to the inference service. |
| **A‑2** | The underlying language model (e.g., Llama‑2‑70B) is already fine‑tuned on the internal datasets and available in the vLLM model store. |
| **A‑3** | The validation scoring algorithm can be approximated using similarity search over the **query‑resp** dataset and does not require real‑time market research. |
| **A‑4** | The product will launch initially in English only; multilingual support is out of scope for the first release. |
| **A‑5** | The “indie hacker” persona has a typical budget ≤ $50/month for SaaS tools, influencing pricing and feature prioritization. |
| **A‑6** | All required AWS resources (VPC, IAM roles, Secrets Manager entries) are provisioned by the infrastructure team prior to development start. |
| **A‑7** | Feedback collected via FR‑6 will be aggregated nightly and used to trigger a weekly fine‑tuning job; the pipeline for this already exists in the Axentx ML Ops framework. |
| **A‑8** | The export feature will rely on open‑source libraries (e.g., `markdown-it`, `pdfkit`) that are already approved for use within Axentx. |

---

## 5. Acceptance Test Matrix (Sample)

| Requirement | Test ID | Procedure | Expected Result |
|-------------|---------|-----------|-----------------|
| FR‑2 | T‑FR2‑01 | Submit prompt “AI tool for personal finance”. | Receive 3‑5 distinct concepts within 2 s. |
| NFR‑1 | T‑NFR1‑01 | Run load test with 5 k concurrent requests. | 95 % ≤ 2 s, 99 % ≤ 3 s. |
| NFR‑4 | T‑NFR4‑01 | Attempt HTTP request over plain HTTP. | Connection rejected; TLS enforced. |
| FR‑9 | T‑FR9‑01 | Issue GDPR delete request via UI. | All user data removed within 24 h; subsequent login fails. |
| FR‑8 | T‑FR8‑01 | Call `/api/v1/idea` with invalid API key. | HTTP 401 Unauthorized. |

*Additional test cases will be defined during the QA phase.*

---

*Prepared by: Senior Product/Engineering Lead – Toolsmith*  
*Date: 2026‑06‑19*
