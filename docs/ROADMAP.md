# ROADMAP.md – toolsmith

## Vision
Create an AI‑powered ideation platform that enables indie hackers, solo founders, and creators to **quickly generate, flesh‑out, and validate software tool ideas**. The product will surface market signals, suggest viable concepts, and provide a lightweight validation workflow (pain‑point confirmation, willingness‑to‑pay survey, minimal MVP sketch).

---

## Milestones Overview

| Milestone | Target Release | Core Theme | MVP‑Critical Items |
|-----------|----------------|------------|--------------------|
| **MVP**   | **2026‑09‑30** | **Idea Generation + First‑Pass Validation** | ✅ AI‑driven idea generator  <br>✅ Prompt library (industry, problem, tech stack) <br>✅ Simple validation questionnaire (pain, budget) <br>✅ User onboarding flow <br>✅ Basic analytics dashboard (ideas created, conversion) |
| **v1.0**  | 2026‑12‑15 | **Idea Enrichment & Collaboration** | ✅ Idea detail wizard (feature list, personas, revenue model) <br>✅ Export to Lean Canvas / Markdown <br>✅ Team sharing & comment threads <br>✅ Integration with Axentx BRAIN for market‑signal lookup |
| **v2.0**  | 2027‑03‑31 | **Rapid Prototyping & Market Testing** | ✅ One‑click MVP scaffold generator (frontend + backend templates) <br>✅ Automated market‑size estimate (using Axentx data) <br>✅ Embedded A/B survey builder <br>✅ Community marketplace for published ideas |
| **v3.0**  | 2027‑07‑31 | **Monetization & Ecosystem** | ✅ Subscription tiers (free, pro, team) <br>✅ Marketplace for selling validated ideas <br>✅ API access for external tools (e.g., no‑code builders) <br>✅ Advanced analytics & cohort tracking |

---

## Detailed Roadmap

### 📌 MVP – “Idea Generator & First‑Pass Validation”
**Release Goal:** 2026‑09‑30  
**Success Metric:** ≥ 5 k sign‑ups, ≥ 30 % of users complete validation questionnaire.

| Feature | Description | Owner | Status |
|---------|-------------|-------|--------|
| AI Idea Generator | Prompt‑driven LLM (vLLM backend) that produces 3‑5 concise tool concepts per request, based on user‑selected domain & problem area. | ML Engineer | ✅ Ready (model fine‑tuned on `auto` + `instr‑resp` datasets) |
| Prompt Library | Curated templates (e.g., “Automation for X”, “Marketplace for Y”) with tags for quick selection. | Product Lead | ✅ Implemented |
| Validation Flow | 3‑question survey: *Problem severity (1‑5)*, *Current solution cost*, *Willingness to pay (USD/month)*. Stores responses in BRAIN. | Front‑end Lead | ✅ Built (React + Tailwind) |
| User Onboarding | Email sign‑up, intro tour, saved idea history. | UX Designer | ✅ Completed |
| Analytics Dashboard | Simple metrics: ideas generated, validation completions, conversion rate. | Data Engineer | ✅ MVP ready |
| Persistence Layer | Store ideas & responses in PostgreSQL; sync with Axentx vector store for future recommendation loops. | Backend Lead | ✅ Integrated |
| CI/CD & Deployment | GitHub Actions pipeline, Dockerized service, hosted on Axentx Kubernetes cluster. | DevOps | ✅ Automated |

**MVP‑Critical Flag:** All items above are **must‑have** for launch. Any missing component blocks the release.

---

### 🚀 v1.0 – “Idea Enrichment & Collaboration”
**Release Goal:** 2026‑12‑15  
**Success Metric:** ≥ 1 k ideas exported to Lean Canvas; ≥ 200 shared projects.

| Feature | Description | Owner | Dependencies |
|---------|-------------|-------|--------------|
| Idea Detail Wizard | Step‑by‑step UI to add personas, user journeys, feature hierarchy, revenue model. | Front‑end Lead | MVP Idea Generator |
| Export Formats | Generate Lean Canvas PDF, Markdown, and CSV for external tools. | Backend Lead | Wizard data model |
| Team Collaboration | Invite teammates, assign roles, comment threads on each idea. | UX Designer | Auth system |
| Market‑Signal Lookup | Query Axentx BRAIN for related search trends, competitor mentions, and recent funding data. | Data Engineer | BRAIN API |
| Notification System | Email / in‑app alerts for collaborator activity & validation updates. | DevOps | Messaging service |

---

### 🌱 v2.0 – “Rapid Prototyping & Market Testing”
**Release Goal:** 2027‑03‑31  
**Success Metric:** ≥ 500 one‑click MVP scaffolds generated; ≥ 150 A/B surveys launched.

| Feature | Description | Owner |
|---------|-------------|-------|
| MVP Scaffold Generator | Auto‑generate a minimal full‑stack starter (React + FastAPI) with CRUD for core feature set. | Architecture Lead |
| Market‑Size Estimator | Pull aggregated data from Axentx (search volume, ad spend) to produce TAM/SAM estimates. | Data Scientist |
| Embedded Survey Builder | Drag‑and‑drop builder for landing‑page surveys; auto‑collect responses in BRAIN. | Front‑end Lead |
| Idea Publishing Hub | Public feed of validated ideas; up‑vote/down‑vote, follow authors. | Community Manager |
| Performance Monitoring | Real‑time usage stats for generated scaffolds (deploys, hits). | DevOps |

---

### 🌐 v3.0 – “Monetization & Ecosystem”
**Release Goal:** 2027‑07‑31  
**Success Metric:** ≥ 2 k paying users; ≥ 100 ideas sold on marketplace.

| Feature | Description | Owner |
|---------|-------------|-------|
| Subscription Management | Tiered plans (Free, Pro, Team) with Stripe integration. | Backend Lead |
| Marketplace | Marketplace for buying/selling validated ideas; escrow & royalty system. | Product Lead |
| Public API | REST/GraphQL endpoints for external no‑code/low‑code platforms to consume ideas. | Architecture Lead |
| Advanced Analytics | Cohort analysis, funnel tracking, churn prediction using Axentx BRAIN embeddings. | Data Engineer |
| Community Events | Quarterly hackathons, webinars, and mentorship matching. | Community Manager |

---

## Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| LLM hallucination in idea generation | User distrust | Continuous fine‑tuning on curated `auto` + `instr‑resp` pairs; human‑in‑the‑loop review for top‑ranked ideas. |
| Validation fatigue | Low completion rates | Keep questionnaire to ≤ 3 questions; use progressive disclosure. |
| Data privacy (user ideas) | Legal/compliance | Encrypt at rest, GDPR‑compliant consent flow, allow export & deletion. |
| Scaling vector store queries | Performance | Pre‑compute embeddings for common domains; cache top‑k results. |
| Market competition | Adoption | Leverage Axentx’s unique BRAIN data for richer market signals not available elsewhere. |

---

## Success Metrics (KPIs)

| KPI | Target (12 mo) |
|-----|----------------|
| Registered users | 15 k |
| Active weekly users | 4 k |
| Ideas generated | 45 k |
| Validation completion rate | 35 % |
| Paid conversions (Pro tier) | 2 % |
| Revenue (ARR) | $250 k |
| Marketplace transactions | 300 |

---

## Release Cadence & Process

- **Sprint length:** 2 weeks (Scrum)
- **Planning:** First Monday of each sprint (backlog grooming with PM)
- **Demo:** End of sprint (stakeholder review)
- **Retrospective:** Post‑demo, action items tracked in JIRA
- **Release:** Feature flag rollout; full production cut‑over after QA sign‑off (hard‑gate by Reviewer)

---

*Prepared by the Toolsmith Product & Engineering Leadership Team*  
*Version: 1.0 – 2026‑08‑19*
