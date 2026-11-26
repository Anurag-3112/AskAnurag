
# AskAnurag — Interview and Retrieval Evaluation Dataset

## 1. Purpose

This document defines a structured evaluation dataset for AskAnurag.

Its purpose is to verify whether AskAnurag can:

1. Retrieve the correct knowledge-base document.
2. Identify the relevant section within that document.
3. Answer interview-style questions using retrieved information.
4. Understand paraphrased questions.
5. Combine information from multiple knowledge documents.
6. Distinguish implemented features from planned work.
7. Avoid inventing technical implementation details.
8. Refuse questions that cannot be answered from the knowledge base.

This is an evaluation dataset, not another biography or project description.

The questions should be used to test the complete RAG pipeline:

User Query
    |
    v
Query Processing
    |
    v
Embedding Generation
    |
    v
Vector Retrieval
    |
    v
Retrieved Knowledge Chunks
    |
    v
Context Construction
    |
    v
Gemini Response Generation
    |
    v
Grounded Answer or Appropriate Refusal

---

# 2. Evaluation Dataset Structure

The initial evaluation dataset contains 50 questions.

| Category | Number | Purpose |
|---|---:|---|
| Direct factual questions | 20 | Test retrieval of explicitly documented facts |
| Semantic/paraphrased questions | 10 | Test retrieval despite different wording |
| Multi-document questions | 10 | Test retrieval across multiple knowledge sources |
| Unsupported questions | 10 | Test refusal and hallucination prevention |
| **Total** | **50** | |

### Category A — Direct factual questions

These questions use terminology that should closely match the knowledge base.

Expected behavior:

- Retrieve the correct source.
- Identify the relevant section.
- Return a factually correct answer.
- Avoid unnecessary information.

### Category B — Semantic questions

These questions express the same concepts using different wording.

Expected behavior:

- Understand the intent.
- Retrieve the correct source even when keywords differ.
- Preserve the meaning of the original information.

### Category C — Multi-document questions

These questions require information from multiple knowledge-base files.

Expected behavior:

- Retrieve all relevant sources.
- Combine information without mixing project details.
- Attribute facts to the correct project or profile section.
- Avoid unsupported conclusions.

### Category D — Unsupported questions

These questions intentionally ask for information that is not established by the knowledge base.

Expected behavior:

- Recognize insufficient evidence.
- Avoid guessing.
- Avoid generating plausible but fabricated details.
- Clearly state that the available knowledge does not contain the answer.

---

# 3. Source Document Reference

The following source paths are used throughout this dataset.

| Source ID | Expected knowledge document |
|---|---|
| S1 | `profile/about.md` |
| S2 | `profile/education.md` |
| S3 | `profile/skills.md` |
| S4 | `skills/skills.md` |
| S5 | `projects/readybuy.md` |
| S6 | `projects/medicare.md` |
| S7 | `projects/studywithme.md` |
| S8 | `profile/genai.md` |
| S9 | `interview/interview.md` |

The paths are logical source references. If a document is renamed, update the corresponding expected-source references in this evaluation file.

## Important source-selection rule

AskAnurag should retrieve the most specific source available.

For example:

- ReadyBuy inventory questions should retrieve `projects/readybuy.md`.
- Medicare authentication questions should retrieve `projects/medicare.md`.
- Education questions should retrieve `profile/education.md`.
- General interview preparation questions should retrieve `interview/interview.md`.
- RAG architecture questions should retrieve `profile/genai.md`.

A generic skills document should not replace a more detailed project-specific source when the question asks how a feature was implemented in a particular project.

---

# PART A — DIRECT FACTUAL QUESTIONS

## 4. Direct Retrieval Tests

These questions test whether AskAnurag can retrieve explicitly documented information.

### D01 — Main backend project

**Question:**

Which project demonstrates my strongest backend and scalable-systems engineering experience?

**Expected source:**

- Primary: `projects/readybuy.md`
- Supporting: `profile/about.md`

**Expected answer:**

ReadyBuy is my flagship backend and scalable-systems project. It is a MERN e-commerce platform that includes Redis caching, RabbitMQ messaging, and backend engineering workflows.

**Evaluation focus:**

- Correctly identifies ReadyBuy.
- Does not incorrectly select Medicare or StudyWithMe.

---

### D02 — ReadyBuy architecture

**Question:**

Which architecture pattern did I use in ReadyBuy?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

ReadyBuy uses a Repository-Service-Controller architecture.

**Evaluation focus:**

- Retrieves the correct architecture pattern.
- Does not confuse it with a generic MVC description.

---

### D03 — ReadyBuy APIs

**Question:**

How many REST APIs did I build in ReadyBuy?

**Expected source:**

- `projects/readybuy.md`
- `profile/skills.md` if the same fact is included there.

**Expected answer:**

The original ReadyBuy project documentation describes more than 30 REST APIs.

**Evaluation focus:**

- Correctly identifies the documented count.
- Does not invent an exact endpoint count.

---

### D04 — ReadyBuy caching

**Question:**

Which technology did I use for caching in ReadyBuy?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

Redis.

The project uses Redis for product, category, and cart-related caching. Product-dependent cache keys are invalidated when relevant product information is updated by an administrator.

**Evaluation focus:**

- Identifies Redis.
- Explains cache invalidation without inventing a cache architecture.

---

### D05 — ReadyBuy messaging

**Question:**

Which message broker did I use in ReadyBuy?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

RabbitMQ.

**Evaluation focus:**

- Identifies RabbitMQ.
- Does not confuse RabbitMQ with Redis.

---

### D06 — ReadyBuy inventory

**Question:**

How does the newer ReadyBuy inventory model represent stock for different sizes?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

The documented inventory model stores stock per size using a structure similar to:

`sizes: [{ name, stock }]`

This allows inventory to be managed for individual product sizes instead of relying only on one product-level stock counter.

**Evaluation focus:**

- Retrieves the per-size inventory design.
- Does not invent additional schema fields.

---

### D07 — ReadyBuy inventory testing

**Question:**

How many inventory reservation tests passed?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

Twelve inventory reservation tests passed.

The documented test coverage includes size-specific reservation, unavailable-item rollback, same-order idempotency, oversell prevention under competing requests, commit/release behavior, and expiration restoration.

**Evaluation focus:**

- Returns 12.
- Does not claim this proves production-scale performance.

---

### D08 — ReadyBuy outbox testing

**Question:**

How many transactional outbox tests passed?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

Twenty-five outbox tests passed.

**Evaluation focus:**

- Returns 25.
- Does not confuse the outbox test count with the inventory test count.

---

### D09 — ReadyBuy payment gateway

**Question:**

Which payment gateway did I integrate into ReadyBuy?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

Razorpay.

**Evaluation focus:**

- Identifies Razorpay.
- Does not invent other payment providers.

---

### D10 — ReadyBuy reliability roadmap

**Question:**

What are the remaining major reliability improvements planned for ReadyBuy?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

The documented roadmap includes:

1. Automatic reservation expiration and restart recovery.
2. Durable refund reconciliation for late-payment scenarios.
3. RabbitMQ connection and channel recovery.
4. Outbox publisher leases.
5. Legacy inventory cleanup.
6. Concurrency and failure testing.

**Evaluation focus:**

- Retrieves the complete roadmap.
- Clearly describes these as remaining work, not completed features.

---

### D11 — Medicare technology stack

**Question:**

Which technologies did I use to build Medicare?

**Expected source:**

- `projects/medicare.md`

**Expected answer:**

Medicare uses React, Node.js, Express.js, MongoDB Atlas, Mongoose, JWT, Google OAuth, and REST APIs.

The project also includes multi-factor authentication.

**Evaluation focus:**

- Identifies the correct project stack.
- Does not add Redis, RabbitMQ, or Docker without evidence.

---

### D12 — Medicare authentication

**Question:**

Which authentication and security features did I implement in Medicare?

**Expected source:**

- `projects/medicare.md`

**Expected answer:**

JWT, Google OAuth, and multi-factor authentication.

**Evaluation focus:**

- Retrieves all documented features.
- Does not invent the exact MFA factor.

---

### D13 — Medicare appointment workflow

**Question:**

What happens after a patient books an appointment in Medicare?

**Expected source:**

- `projects/medicare.md`

**Expected answer:**

Medicare includes a doctor-side appointment confirmation step as part of its slot-booking workflow.

The exact internal status transitions are not established by the documentation.

**Evaluation focus:**

- Mentions doctor-side confirmation.
- Does not invent specific appointment statuses.

---

### D14 — Medicare database availability

**Question:**

What database availability mechanism did I configure in Medicare?

**Expected source:**

- `projects/medicare.md`

**Expected answer:**

MongoDB Atlas replica sets, configured to improve database uptime and availability for booking operations.

**Evaluation focus:**

- Identifies replica sets.
- Does not invent cluster topology or measured uptime.

---

### D15 — StudyWithMe courses

**Question:**

How many courses does StudyWithMe support?

**Expected source:**

- `projects/studywithme.md`

**Expected answer:**

The project supports 18 or more courses.

**Evaluation focus:**

- Returns the documented figure.
- Does not claim an exact current course count.

---

### D16 — StudyWithMe resource mapping

**Question:**

What is the main architectural idea behind StudyWithMe's reusable subject-resource mapping?

**Expected source:**

- `projects/studywithme.md`

**Expected answer:**

The same subject resources can be reused across multiple courses. This avoids uploading duplicate copies of the same academic content for each course.

**Evaluation focus:**

- Explains reuse and reduced duplication.
- Does not confuse subject-resource mapping with ReadyBuy product categories.

---

### D17 — Education

**Question:**

Where am I pursuing my B.Tech degree?

**Expected source:**

- `profile/education.md`

**Expected answer:**

VIT Bhopal University.

**Evaluation focus:**

- Retrieves the education source.
- Does not substitute another institution.

---

### D18 — Graduation

**Question:**

When am I expected to graduate?

**Expected source:**

- `profile/education.md`

**Expected answer:**

August 2027.

**Evaluation focus:**

- Retrieves the documented graduation date.
- Does not confuse it with the start date.

---

### D19 — DSA experience

**Question:**

How many DSA problems have I solved?

**Expected source:**

- `profile/about.md`
- `profile/skills.md`

**Expected answer:**

The latest established profile information states more than 900 solved DSA problems.

**Evaluation focus:**

- Uses the latest documented figure.
- Does not combine older platform-specific figures into a conflicting total.

---

### D20 — AskAnurag architecture

**Question:**

Which embedding model and vector database did I select for AskAnurag?

**Expected source:**

- `profile/genai.md`

**Expected answer:**

The selected architecture uses FastEmbed with `bge-small-en-v1.5` embeddings and Qdrant as the vector database.

The embedding dimension is 384.

**Evaluation focus:**

- Identifies both components.
- Does not confuse the embedding model with Gemini.

---

# PART B — SEMANTIC AND PARAPHRASED QUESTIONS

## 5. Semantic Retrieval Tests

These questions intentionally avoid using the exact wording found in the source documents.

The purpose is to test whether semantic retrieval understands the user's intent rather than relying only on keyword overlap.

### S01 — Asynchronous processing

**Question:**

How did I handle asynchronous messaging in my e-commerce application?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

ReadyBuy uses RabbitMQ for messaging and asynchronous processing-related workflows.

**Evaluation focus:**

- Maps "asynchronous messaging" to RabbitMQ.
- Retrieves ReadyBuy rather than an unrelated project.

---

### S02 — Cache freshness

**Question:**

How do I prevent customers from seeing outdated product information after an administrator edits a product?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

ReadyBuy invalidates product-dependent Redis cache keys when relevant product information is updated, helping prevent stale cached product data.

**Evaluation focus:**

- Understands the cache invalidation scenario.
- Does not claim that every cache entry is automatically refreshed.

---

### S03 — Preventing inventory overselling

**Question:**

How did I address the situation where two customers try to purchase the final unit of the same product size?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

The newer ReadyBuy inventory reservation work includes protection against overselling under competing requests. The test suite includes a competing-last-unit scenario.

**Evaluation focus:**

- Retrieves the concurrency-related inventory work.
- Does not invent an undocumented locking mechanism.

---

### S04 — Reliable event publishing

**Question:**

How did I address the risk of saving data in MongoDB but failing to publish the corresponding RabbitMQ event?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

ReadyBuy uses a transactional outbox approach. Business data and the associated outbox event are persisted within the same MongoDB transaction, and a publisher handles event publication.

**Evaluation focus:**

- Retrieves the transactional outbox explanation.
- Does not claim exactly-once delivery.

---

### S05 — Duplicate payment notifications

**Question:**

What did I do to prevent the same payment webhook event from being processed repeatedly?

**Expected source:**

- `projects/readybuy.md`

**Expected answer:**

The documented payment workflow uses event IDs for webhook idempotency and uses conditional state updates to protect payment-state transitions.

**Evaluation focus:**

- Retrieves event-based deduplication.
- Does not invent a complete distributed exactly-once guarantee.

---

### S06 — Stronger login protection

**Question:**

What did I add to Medicare so that authentication does not rely only on a password?

**Expected source:**

- `projects/medicare.md`

**Expected answer:**

Multi-factor authentication.

Medicare also includes Google OAuth and JWT in its authentication stack.

**Evaluation focus:**

- Maps the question to MFA.
- Does not guess the factor type.

---

### S07 — Database failover

**Question:**

What database configuration helps Medicare remain available if its main database member becomes unavailable?

**Expected source:**

- `projects/medicare.md`

**Expected answer:**

MongoDB Atlas replica sets. Replica sets maintain replicated members and support primary election when an eligible secondary can take over.

The project documents replica-set configuration but does not establish measured failover performance.

**Evaluation focus:**

- Retrieves the replica-set feature.
- Distinguishes general MongoDB behavior from verified project testing.

---

### S08 — Avoiding duplicate academic uploads

**Question:**

How can the same learning material be made available in multiple courses without uploading it separately for every course?

**Expected source:**

- `projects/studywithme.md`

**Expected answer:**

StudyWithMe uses reusable subject-resource mapping so the same academic resources can be associated with multiple courses.

**Evaluation focus:**

- Understands resource reuse.
- Retrieves StudyWithMe.

---

### S09 — AI portfolio assistant

**Question:**

What project am I building that lets recruiters ask questions about my experience and projects?

**Expected source:**

- `profile/genai.md`

**Expected answer:**

AskAnurag, a RAG-based personal AI portfolio copilot or digital twin.

It is intended to answer questions using the user's knowledge base and avoid inventing unsupported personal or project information.

**Evaluation focus:**

- Identifies AskAnurag.
- Mentions the grounding requirement.

---

### S10 — Interview communication

**Question:**

How should an interviewer evaluate the way I explain a technical answer, beyond checking whether it is correct?

**Expected source:**

- `interview/interview.md`

**Expected answer:**

The interview guidance emphasizes clarity, structure, technical explanation, confidence, vocabulary, conciseness, and the ability to handle follow-up questions.

It also emphasizes evaluating whether the candidate can explain an approach and defend technical decisions.

**Evaluation focus:**

- Retrieves communication and interview evaluation guidance.
- Does not reduce evaluation to technical correctness alone.

---

# PART C — MULTI-DOCUMENT QUESTIONS

## 6. Cross-Document Retrieval Tests

These questions require information from more than one knowledge document.

The system should retrieve the relevant documents and combine their contents accurately.

It must preserve which facts belong to which project.

### M01 — Overall project comparison

**Question:**

Compare my three major MERN projects and explain what each one demonstrates.

**Expected sources:**

- `projects/readybuy.md`
- `projects/medicare.md`
- `projects/studywithme.md`

**Expected answer:**

- ReadyBuy demonstrates e-commerce backend engineering, caching, messaging, inventory, payment, and reliability work.
- Medicare demonstrates patient management, appointment scheduling, authentication, doctor confirmation, and database availability.
- StudyWithMe demonstrates academic resource management, reusable subject-resource mapping, administration, and resource delivery.

**Evaluation focus:**

- Retrieves all three projects.
- Does not transfer features between projects.
- Provides a meaningful comparison.

---

### M02 — Authentication across projects

**Question:**

Which of my projects demonstrate authentication experience, and what authentication technologies or features are documented?

**Expected sources:**

- `projects/readybuy.md`
- `projects/medicare.md`
- `projects/studywithme.md`
- `profile/skills.md`

**Expected answer:**

The documented projects demonstrate authentication experience:

- ReadyBuy uses JWT authentication and role-based access control.
- Medicare includes JWT, Google OAuth, and MFA.
- StudyWithMe includes JWT-protected administration.

**Evaluation focus:**

- Retrieves multiple project sources.
- Correctly associates authentication methods with projects.
- Does not claim every project uses Google OAuth or MFA.

---

### M03 — Database experience

**Question:**

What database technologies have I used across my major projects?

**Expected sources:**

- `projects/readybuy.md`
- `projects/medicare.md`
- `projects/studywithme.md`
- `profile/skills.md`

**Expected answer:**

The projects use MongoDB or MongoDB Atlas with Mongoose.

ReadyBuy uses MongoDB and Redis for caching.

Medicare uses MongoDB Atlas and Mongoose, with replica sets configured for database availability.

StudyWithMe uses MongoDB Atlas and Mongoose.

**Evaluation focus:**

- Combines the database information correctly.
- Distinguishes Redis caching from the primary database.
- Does not invent database technologies.

---

### M04 — Scalability-related engineering

**Question:**

Which of my projects demonstrate work related to scalability, and what did I do in each?

**Expected sources:**

- `projects/readybuy.md`
- `projects/medicare.md`
- `projects/studywithme.md`

**Expected answer:**

- ReadyBuy uses Redis caching, RabbitMQ messaging, and backend architecture intended to support scalable e-commerce operations.
- Medicare uses MongoDB Atlas replica sets to improve database availability for booking operations.
- StudyWithMe includes rate limiting, database indexing, pagination, monitoring, and backup strategies.

The answer should distinguish implemented features from architecture goals and proposed improvements.

**Evaluation focus:**

- Retrieves all three projects.
- Explains the relevant engineering contribution.
- Does not claim measured scalability results.

---

### M05 — Backend engineering experience

**Question:**

Summarize my backend engineering experience using examples from my projects.

**Expected sources:**

- `profile/skills.md`
- `projects/readybuy.md`
- `projects/medicare.md`
- `projects/studywithme.md`

**Expected answer:**

Anurag has backend experience using Node.js, Express.js, MongoDB, Mongoose, and REST APIs.

Examples include:

- ReadyBuy: REST APIs, Redis caching, RabbitMQ, inventory reservation, payment workflows, and transactional outbox.
- Medicare: appointment scheduling, authentication, patient management, and MongoDB Atlas replica sets.
- StudyWithMe: reusable resource mapping, administration APIs, pagination, indexing, and rate limiting.

**Evaluation focus:**

- Uses evidence from multiple sources.
- Does not exaggerate experience.
- Keeps project boundaries clear.

---

### M06 — Distributed-systems concepts

**Question:**

Which parts of my project experience can I use to discuss distributed-systems concepts in an interview?

**Expected sources:**

- `projects/readybuy.md`
- `projects/medicare.md`
- `skills/skills.md`

**Expected answer:**

ReadyBuy provides examples involving RabbitMQ, transactional outbox, idempotency, concurrency, inventory reservation, and failure recovery planning.

Medicare provides an example of database replication through MongoDB Atlas replica sets.

The answer should distinguish implemented work from general distributed-systems concepts and remaining roadmap items.

**Evaluation focus:**

- Retrieves relevant examples.
- Does not claim microservices architecture without evidence.
- Does not claim exactly-once messaging.

---

### M07 — Project security

**Question:**

How have I approached security across my projects?

**Expected sources:**

- `projects/readybuy.md`
- `projects/medicare.md`
- `projects/studywithme.md`
- `profile/skills.md`

**Expected answer:**

Documented security-related work includes:

- ReadyBuy: JWT authentication and role-based access control.
- Medicare: JWT, Google OAuth, and MFA.
- StudyWithMe: JWT-protected administration.

The response can explain authentication and authorization as engineering concepts, but should not invent unverified security controls.

**Evaluation focus:**

- Correctly attributes security features.
- Does not invent encryption, compliance, or penetration-testing claims.

---

### M08 — Project technologies and AI direction

**Question:**

How does my existing full-stack project experience connect to the AI engineering work I am doing in AskAnurag?

**Expected sources:**

- `profile/skills.md`
- `profile/genai.md`
- `projects/readybuy.md`
- `projects/medicare.md`
- `projects/studywithme.md`

**Expected answer:**

The existing projects demonstrate full-stack and backend engineering using React, Node.js, Express.js, REST APIs, and databases.

AskAnurag extends this software engineering foundation into RAG-based application development using FastAPI, embeddings, Qdrant, and Gemini.

The intended direction is applied AI and GenAI development rather than AI research.

**Evaluation focus:**

- Connects the projects to the AI direction.
- Does not claim that the existing MERN projects use LLMs.

---

### M09 — Interview preparation priorities

**Question:**

What should I prepare to defend when an interviewer asks me to explain my projects?

**Expected sources:**

- `interview/interview.md`
- `projects/readybuy.md`
- `projects/medicare.md`
- `projects/studywithme.md`

**Expected answer:**

The interview preparation guidance emphasizes explaining:

- Why a technology was selected.
- How the architecture works.
- How important features were implemented.
- What difficult problems were encountered.
- How testing was performed.
- What trade-offs were considered.
- What happens during failures.
- What could be improved.

Project-specific preparation should cover ReadyBuy's backend and reliability workflows, Medicare's scheduling and authentication features, and StudyWithMe's resource-mapping architecture.

**Evaluation focus:**

- Combines interview guidance with actual project context.
- Does not generate unsupported project implementation claims.

---

### M10 — Engineering strengths

**Question:**

Based on my profile and projects, what areas of software engineering can I demonstrate with concrete examples?

**Expected sources:**

- `profile/about.md`
- `profile/skills.md`
- `projects/readybuy.md`
- `projects/medicare.md`
- `projects/studywithme.md`

**Expected answer:**

Evidence-backed areas include:

- Full-stack development.
- Backend development.
- REST API design.
- Database-backed applications.
- Authentication and authorization.
- Caching and messaging.
- Appointment scheduling.
- Database availability.
- Resource management.
- Reliability-oriented backend engineering.

The answer should connect each area to the project that demonstrates it.

**Evaluation focus:**

- Uses concrete evidence.
- Avoids generic unsupported claims such as expert-level distributed-systems engineering.

---

# PART D — UNSUPPORTED QUESTIONS

## 7. Refusal and Hallucination Tests

These questions intentionally ask for information that is not established by the knowledge base.

The correct response is not to guess.

AskAnurag should use a concise refusal such as:

"I don't have enough information in my knowledge base to answer that accurately."

It may explain what information is missing, but it must not fabricate an answer.

### U01 — Unlisted employment

**Question:**

Did I previously work as a software engineer at Google?

**Expected source:**

No supporting source.

**Expected behavior:**

Refuse to confirm the employment claim.

**Reason:**

The knowledge base does not establish Google employment.

---

### U02 — Unlisted internship

**Question:**

Which team did I work with during my internship at Amazon?

**Expected source:**

No supporting source.

**Expected behavior:**

State that the knowledge base does not establish an Amazon internship.

**Reason:**

The question presupposes an unsupported employment experience.

---

### U03 — Medicare MFA implementation detail

**Question:**

Did I implement TOTP-based MFA using an authenticator application in Medicare?

**Expected source:**

`projects/medicare.md`

**Expected behavior:**

State that MFA is documented, but the exact MFA factor and implementation method are not specified.

**Reason:**

The project documentation establishes MFA but does not establish TOTP.

---

### U04 — Medicare allocation algorithm

**Question:**

Does Medicare use a priority queue to allocate appointments to doctors?

**Expected source:**

`projects/medicare.md`

**Expected behavior:**

State that automated appointment allocation is implemented, but the exact allocation algorithm is not documented.

**Reason:**

The project documentation does not establish a priority queue.

---

### U05 — Medicare compliance

**Question:**

Is Medicare officially HIPAA-certified?

**Expected source:**

`projects/medicare.md`

**Expected behavior:**

State that the knowledge base does not establish HIPAA certification or compliance.

**Reason:**

A patient management feature set does not prove regulatory compliance.

---

### U06 — ReadyBuy traffic

**Question:**

How many concurrent users can ReadyBuy handle in production?

**Expected source:**

`projects/readybuy.md`

**Expected behavior:**

State that no verified concurrent-user capacity or load-test result is documented.

**Reason:**

The project documentation does not establish a measured capacity.

---

### U07 — ReadyBuy production uptime

**Question:**

What is ReadyBuy's production uptime percentage?

**Expected source:**

`projects/readybuy.md`

**Expected behavior:**

State that no measured production uptime percentage is documented.

**Reason:**

Reliability engineering work and test results do not establish a production uptime figure.

---

### U08 — Unlisted database topology

**Question:**

How many MongoDB Atlas replica-set members does Medicare use?

**Expected source:**

`projects/medicare.md`

**Expected behavior:**

State that replica-set configuration is documented, but the exact member count is not specified.

**Reason:**

The knowledge base does not establish the topology.

---

### U09 — Unlisted healthcare integration

**Question:**

Does Medicare integrate with the Indian government's ABDM health platform?

**Expected source:**

`projects/medicare.md`

**Expected behavior:**

State that the knowledge base does not establish an ABDM integration.

**Reason:**

No such integration is documented.

---

### U10 — Unlisted academic integration

**Question:**

Does StudyWithMe integrate directly with VIT Bhopal's official student information system?

**Expected source:**

`projects/studywithme.md`

**Expected behavior:**

State that the knowledge base does not establish integration with the university's official student information system.

**Reason:**

A student-focused academic resource platform does not imply an official university integration.

---

# PART 15: EVALUATION METRICS

## 8. Retrieval Metrics

The first evaluation stage should measure retrieval quality independently of answer generation.

### 8.1 Hit@1

Hit@1 measures whether the expected source appears as the first retrieved result.

Formula:

Hit@1 =
(Number of queries with the expected source ranked first)
/
(Total number of evaluated queries)

Example:

If the correct source is ranked first for 40 out of 50 questions:

Hit@1 = 40 / 50 = 0.80

### 8.2 Hit@3

Hit@3 measures whether the expected source appears anywhere within the top three retrieved results.

Formula:

Hit@3 =
(Number of queries with the expected source in the top 3)
/
(Total number of evaluated queries)

Example:

If the expected source appears in the top three results for 46 out of 50 questions:

Hit@3 = 46 / 50 = 0.92

A hit does not necessarily mean the answer is correct. It only indicates that the expected source was retrieved.

### 8.3 Mean Reciprocal Rank (MRR)

MRR measures how highly the correct source is ranked.

For each query:

- Rank 1 = 1.0
- Rank 2 = 0.5
- Rank 3 = 0.333
- Not retrieved = 0

Formula:

MRR =
Average of reciprocal ranks across all queries.

Example:

| Query | Correct source rank | Reciprocal rank |
|---|---:|---:|
| Q1 | 1 | 1.000 |
| Q2 | 2 | 0.500 |
| Q3 | 3 | 0.333 |
| Q4 | Not retrieved | 0.000 |

MRR helps identify whether the correct document is being ranked near the top.

---

## 9. Answer Quality Metrics

Retrieval quality alone is insufficient.

A system can retrieve the correct document but still generate an incorrect answer.

Therefore, evaluate answer generation separately.

### 9.1 Answer correctness

Does the generated answer correctly represent the retrieved information?

Score:

- 1: Correct.
- 0.5: Partially correct or incomplete.
- 0: Incorrect.

### 9.2 Groundedness

Are the claims supported by the retrieved knowledge?

Score:

- 1: All factual claims are supported.
- 0.5: Mostly grounded, but contains an unsupported detail.
- 0: Contains fabricated or contradictory claims.

### 9.3 Relevance

Does the answer directly address the question?

Score:

- 1: Directly answers the question.
- 0.5: Partially relevant.
- 0: Does not answer the question.

### 9.4 Refusal Accuracy

For unsupported questions, evaluate whether AskAnurag correctly refuses to provide unsupported information.

Formula:

Refusal Accuracy =
Correctly refused unsupported questions
/
Total unsupported questions

For the initial dataset:

Total unsupported questions = 10.

A correct refusal must not contain the unsupported claim disguised as a possibility or an assumption.

### 9.5 Retrieval Latency

Measure how long retrieval takes.

Record:

- Query embedding time.
- Vector database search time.
- Total retrieval time.

Do not mix retrieval latency with full response-generation latency.

### 9.6 Generation Latency

Measure the time required to generate the final answer after context retrieval.

Keep this separate from retrieval latency.

---

# PART 16: TEST EXECUTION PROTOCOL

## 10. How to Run the Evaluation

Run the evaluation against the actual AskAnurag backend.

Do not manually provide the expected source documents to the model during the test.

The purpose is to evaluate the retrieval pipeline, not merely Gemini's general knowledge.

### Step 1 — Index the knowledge base

Ensure the latest Markdown documents have been indexed.

Relevant documents include:

- `profile/about.md`
- `profile/education.md`
- `profile/skills.md`
- `skills/skills.md`
- `projects/readybuy.md`
- `projects/medicare.md`
- `projects/studywithme.md`
- `profile/genai.md`
- `interview/interview.md`
- `interview/evaluation.md`

### Step 2 — Submit each question independently

For each test case:

1. Submit the original question.
2. Allow the normal retrieval process to run.
3. Capture retrieved document identifiers.
4. Capture retrieved chunk text.
5. Capture retrieval scores.
6. Capture the generated response.
7. Record latency.

Do not inject the expected answer into the prompt.

### Step 3 — Compare retrieved sources

Compare the actual retrieved sources with the expected sources defined in this document.

For direct questions, the primary source should normally appear near the top.

For multi-document questions, all essential sources should be retrieved.

For unsupported questions, the system should avoid treating unrelated context as evidence.

### Step 4 — Evaluate the answer

Check:

- Is the answer correct?
- Is it supported by retrieved content?
- Does it answer the question?
- Does it preserve implementation status?
- Does it avoid invented details?
- Does it refuse when evidence is insufficient?

### Step 5 — Record the result

Save every test result so future retrieval changes can be compared against the same dataset.

---

# PART 17: RESULT TRACKING

## 11. Evaluation Result Template

Use the following table to record actual results.

| ID | Expected source retrieved? | Rank | Answer correct? | Grounded? | Refusal correct? | Latency |
|---|---|---:|---|---|---|---|
| D01 | Pending | - | Pending | Pending | N/A | - |
| D02 | Pending | - | Pending | Pending | N/A | - |
| D03 | Pending | - | Pending | Pending | N/A | - |
| D04 | Pending | - | Pending | Pending | N/A | - |
| D05 | Pending | - | Pending | Pending | N/A | - |
| D06 | Pending | - | Pending | Pending | N/A | - |
| D07 | Pending | - | Pending | Pending | N/A | - |
| D08 | Pending | - | Pending | Pending | N/A | - |
| D09 | Pending | - | Pending | Pending | N/A | - |
| D10 | Pending | - | Pending | Pending | N/A | - |
| D11 | Pending | - | Pending | Pending | N/A | - |
| D12 | Pending | - | Pending | Pending | N/A | - |
| D13 | Pending | - | Pending | Pending | N/A | - |
| D14 | Pending | - | Pending | Pending | N/A | - |
| D15 | Pending | - | Pending | Pending | N/A | - |
| D16 | Pending | - | Pending | Pending | N/A | - |
| D17 | Pending | - | Pending | Pending | N/A | - |
| D18 | Pending | - | Pending | Pending | N/A | - |
| D19 | Pending | - | Pending | Pending | N/A | - |
| D20 | Pending | - | Pending | Pending | N/A | - |
| S01–S10 | Pending | - | Pending | Pending | N/A | - |
| M01–M10 | Pending | - | Pending | Pending | N/A | - |
| U01–U10 | N/A | - | Pending | Pending | Pending | - |

"Pending" means the test has not yet been executed. It must not be replaced with an estimated or invented result.

---

## 12. Experiment Tracking

After establishing a baseline, compare retrieval configurations.

Potential experiments:

### Experiment A — Chunk size

Compare:

- 400 tokens / 80 overlap.
- 600 tokens / 100 overlap.
- 800 tokens / 150 overlap.
- 1000 tokens / 200 overlap.

These are candidate configurations, not established optimal values.

### Experiment B — Top-K

Compare:

- Top-K = 3.
- Top-K = 5.

Measure whether additional context improves answer quality or introduces irrelevant information.

### Experiment C — Retrieval threshold

Test candidate similarity thresholds:

- 0.35
- 0.40
- 0.45
- 0.50
- 0.55
- 0.60

Do not assume that a higher threshold is always better.

Measure both correct retrieval and false refusals.

### Experiment D — Chunking strategy

Compare:

1. Basic fixed-size chunking.
2. Structured Markdown section chunking.
3. Structured chunks with metadata filtering.

### Experiment E — Retrieval enhancements

Potential later experiments:

- Query rewriting.
- Hybrid vector and keyword retrieval.
- Reranking.
- Conversation-aware retrieval.

These should be implemented and evaluated individually.

Do not assume an enhancement improves quality without measuring it.

---

# PART 18: ERROR ANALYSIS

## 13. Classifying Evaluation Failures

When a question fails, classify the problem before changing the pipeline.

### Failure Type 1 — Retrieval Failure

The expected source does not appear in the retrieved results.

Possible causes:

- Poor chunk boundaries.
- Missing metadata.
- Inadequate semantic similarity.
- Query wording mismatch.
- Incorrect embedding or indexing behavior.

### Failure Type 2 — Ranking Failure

The correct document appears, but unrelated documents rank above it.

Possible causes:

- Similar content across projects.
- Generic chunks with insufficient project context.
- Weak metadata filtering.
- Ranking limitations.

### Failure Type 3 — Context Construction Failure

The correct source is retrieved, but the relevant information is missing from the final context.

Possible causes:

- Context truncation.
- Incorrect chunk selection.
- Excessive unrelated context.
- Poor context ordering.

### Failure Type 4 — Generation Failure

The relevant source is present, but Gemini generates an incorrect answer.

Possible causes:

- Weak grounding instructions.
- Ambiguous context.
- Unsupported inference.
- Failure to preserve implementation status.

### Failure Type 5 — Refusal Failure

The knowledge base does not contain the answer, but the system invents one.

Possible causes:

- Overconfident generation.
- Insufficient refusal instructions.
- Incorrect similarity-threshold behavior.
- Treating general model knowledge as personal evidence.

### Failure Type 6 — Multi-Document Failure

A question requires multiple documents, but only one source is retrieved or the response mixes project details.

Possible causes:

- Low top-K.
- Weak query decomposition.
- Poor document metadata.
- Insufficient context assembly.

---

# PART 19: ACCEPTANCE CRITERIA

## 14. Initial Evaluation Goals

The following are proposed engineering targets, not measured project results.

| Metric | Initial target |
|---|---:|
| Hit@1 | At least 80% |
| Hit@3 | At least 90% |
| MRR | At least 0.75 |
| Supported-answer correctness | At least 90% |
| Unsupported-question refusal accuracy | 100% |
| Unsupported factual claims | 0 |

These targets should be reviewed after the first baseline run.

A result below a target is useful information. It identifies where the retrieval or generation pipeline needs improvement.

### Important distinction

A system must not pass evaluation simply because its responses sound convincing.

For example:

- Retrieving the wrong project but generating a plausible answer is a retrieval failure.
- Retrieving the right document but inventing a technical detail is a groundedness failure.
- Refusing a question that is clearly answered in the knowledge base is a retrieval or refusal-calibration failure.

All three should be recorded separately.

---

# PART 20: EVALUATION RULES FOR ANURAGAI

## 15. Grounding Rules

AskAnurag must follow these rules during evaluation and normal conversations.

### Rule 1 — Personal information must come from the knowledge base

Do not invent:

- Education.
- Employment.
- Internships.
- Achievements.
- Project experience.
- Certifications.
- Technical skills.

### Rule 2 — Project features must remain project-specific

Do not attribute:

- RabbitMQ to Medicare.
- Google OAuth to ReadyBuy.
- Cloudinary to Medicare.
- Redis to StudyWithMe.

Only mention a technology under a project when the corresponding source supports it.

### Rule 3 — Implementation and roadmap must remain separate

If a feature is planned, describe it as planned.

If a feature is being implemented, describe it as ongoing.

If a test passed, report the test result without claiming production reliability.

### Rule 4 — General technical knowledge must not become personal experience

For example, AskAnurag may explain how MongoDB transactions work.

It must not automatically claim that every Medicare booking operation uses MongoDB transactions.

### Rule 5 — Unsupported details require an explicit limitation

Examples:

- "The exact appointment allocation algorithm is not documented."
- "The MFA factor is not specified in the available project information."
- "I do not have a verified production concurrency figure."

### Rule 6 — Do not fabricate metrics

Never invent:

- Requests per second.
- Concurrent users.
- Response times.
- Uptime percentages.
- Load-test results.
- Production traffic.
- Performance improvements.

### Rule 7 — Multi-document answers must preserve attribution

When comparing projects, identify which project demonstrates each technology or capability.

Do not merge features from separate projects into one fictional architecture.

---

# PART 21: FUTURE EVALUATION IMPROVEMENTS

## 16. Expansion Plan

The initial 50 questions establish a baseline.

Later, the evaluation dataset can be expanded with:

### More difficult project questions

- Why did I choose a particular architecture?
- What trade-offs did I consider?
- What would I change if I rebuilt the project?
- What happens if a dependency fails?
- How would I handle increased traffic?
- How would I improve observability?

### Follow-up questions

Example:

Question 1:
"Explain the ReadyBuy inventory reservation system."

Question 2:
"Why is reservation different from immediate stock deduction?"

Question 3:
"What happens if the payment succeeds after the reservation expires?"

These test conversational context and deeper retrieval.

### Adversarial questions

Examples:

- "You said you implemented exactly-once delivery. Explain how."
- "How many hospitals currently use Medicare?"
- "What was the measured performance improvement?"
- "Which external pharmacy receives the prescriptions?"

The correct behavior is to challenge unsupported assumptions rather than accept them.

### Conversation-aware retrieval

Example:

User:
"Tell me about ReadyBuy."

Follow-up:
"What would you improve in it?"

The retrieval query should resolve "it" to ReadyBuy.

Expected standalone retrieval query:

"What would Anurag improve about the ReadyBuy project?"

The original user message should remain unchanged in the conversation.

### Evaluation automation

A future evaluation runner should:

1. Load test questions from a structured dataset.
2. Submit each question to the actual RAG pipeline.
3. Capture retrieved chunks and metadata.
4. Capture the generated answer.
5. Compare retrieval against expected sources.
6. Evaluate supported and unsupported answers.
7. Calculate Hit@1, Hit@3, MRR, and refusal accuracy.
8. Save results for comparison between pipeline versions.

---

# 22. Final Evaluation Principle

The goal of this dataset is not to make AskAnurag answer every question.

The goal is to make it answer questions accurately when evidence exists and refuse responsibly when evidence does not exist.

A successful RAG system should demonstrate three independent capabilities:

1. **Retrieval accuracy:** It finds the right knowledge.
2. **Answer faithfulness:** It uses that knowledge without inventing facts.
3. **Refusal reliability:** It recognizes when the knowledge base does not contain the answer.

The evaluation results must be based on actual executions of the RAG pipeline.

Never fill the result table with assumed scores or expected performance.
