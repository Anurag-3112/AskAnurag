
# Generative AI Experience — Anurag Kumar

## 1. Overview

Anurag Kumar has practical exposure to Generative AI and AI application development through his flagship project, AskAnurag.

AskAnurag is a Retrieval-Augmented Generation (RAG) personal AI portfolio assistant designed to represent Anurag Kumar professionally.

The system uses a structured knowledge base containing information about his education, technical skills, projects, professional experience, achievements, and technical background.

Users can ask natural-language questions about Anurag, and the system retrieves relevant information from the knowledge base before generating an answer using a Large Language Model.

The primary objective is to provide accurate, context-grounded answers instead of allowing an AI model to invent personal information.

AskAnurag explores practical applications of:

- Generative AI.
- Large Language Models (LLMs).
- Retrieval-Augmented Generation (RAG).
- Text embeddings.
- Semantic search.
- Vector databases.
- Context retrieval.
- Grounded question answering.
- AI application architecture.
- Retrieval evaluation.

This project represents Anurag's practical exposure to Generative AI through software application development.

Generative AI is an additional technical area of interest rather than his primary professional specialization.

---

## 2. Project Information

### Project Name

AskAnurag — RAG Personal AI Portfolio Copilot

### Project Type

Generative AI Application / Retrieval-Augmented Generation System.

### Primary Objective

Build an AI-powered personal portfolio assistant that can answer questions about Anurag Kumar using his own structured knowledge base.

### Problem Statement

Traditional portfolios and resumes present information in static formats.

Recruiters, interviewers, and other users may have different questions about a candidate's education, experience, technical skills, and projects.

A static portfolio requires users to manually search through different sections to find relevant information.

AskAnurag addresses this problem by providing a conversational interface where users can ask questions naturally.

Instead of relying entirely on the language model's pretrained knowledge, the system retrieves relevant information from Anurag's personal knowledge base and uses that information to construct responses.

### Main Goals

1. Represent Anurag's professional background conversationally.
2. Retrieve relevant information from structured knowledge documents.
3. Generate responses grounded in retrieved information.
4. Provide source attribution for retrieved knowledge.
5. Avoid hallucinating personal achievements or experience.
6. Improve response quality through systematic evaluation.
7. Support recruiter-oriented and technical conversations.

---

## 3. Overall System Architecture

The established high-level architecture consists of:

- React with Vite for the frontend.
- FastAPI for the Python AI service.
- FastEmbed for text embeddings.
- Qdrant for vector storage and semantic retrieval.
- Gemini for answer generation.
- Markdown and PDF documents as knowledge sources.

### High-Level Architecture

User
  |
  v
React + Vite Frontend
  |
  v
FastAPI Backend
  |
  v
RAG Pipeline
  |
  +--------------------------+
  |                          |
  v                          v
Question Embedding       Knowledge Retrieval
  |                          |
  v                          v
FastEmbed                 Qdrant
                             |
                             v
                     Relevant Knowledge Chunks
                             |
                             v
                     Context Construction
                             |
                             v
                       Gemini LLM
                             |
                             v
                      Generated Answer
                             |
                             v
                    Source Attribution
                             |
                             v
                      Frontend Response

### Architecture Explanation

The frontend accepts natural-language questions and communicates with the Python backend.

FastAPI exposes the application endpoints and connects the frontend to the RAG pipeline.

The RAG pipeline converts the user's question into an embedding, searches Qdrant for relevant knowledge, constructs a context from retrieved documents, and sends the question and context to Gemini.

Gemini generates an answer using the provided information.

The backend returns the answer and information about the retrieved sources.

The frontend displays the response to the user.

The React/Vite frontend belongs to the overall project architecture. The inspected ai-service archive primarily contains the Python backend implementation.

---

## 4. Technology Stack

### Backend

**Python**

The primary language used to implement the AI service.

**FastAPI**

Used to expose HTTP APIs and connect the frontend with the RAG pipeline.

The inspected implementation includes:

- FastAPI application initialization.
- CORS configuration.
- Health endpoint.
- Chat endpoint.
- About endpoint.
- Request and response schemas.

**Uvicorn**

Used as the ASGI server for running the FastAPI application.

### Frontend

**React.js**

Used for the conversational portfolio interface.

**Vite**

Used as the frontend development and build tooling.

### Large Language Model

**Google Gemini**

Gemini is responsible for generating natural-language answers using retrieved knowledge.

The inspected implementation uses the Google Gen AI SDK through:

`google-genai`

The generator currently invokes the model identified in the source code as:

`gemini-3.6-flash`

The model identifier should be treated as the configured identifier in the inspected code, not as a claim about the latest available Gemini model.

### Embedding Model

**FastEmbed**

FastEmbed is used to generate text embeddings.

Configured embedding model:

`BAAI/bge-small-en-v1.5`

The model produces 384-dimensional embeddings.

These embeddings represent text as numerical vectors so semantically related questions and document chunks can be compared.

### Vector Database

**Qdrant**

Qdrant stores document embeddings and their associated metadata.

The configured collection name is:

`anurag_knowledge`

The inspected vector-store implementation uses cosine similarity for vector search.

The established local Docker configuration uses:

- HTTP API: Port 6333.
- gRPC: Port 6334.

### Document Processing

- Markdown parsing.
- PyPDF for PDF text extraction.
- Python-based document chunking.
- Metadata extraction.
- Semantic embedding generation.

### Additional Technologies

- Pydantic for API schemas.
- python-dotenv for environment configuration.
- Docker for containerized services.
- Redis as a planned caching component.

---

## 5. Knowledge Base Architecture

The knowledge base is the primary source of personal information used by AskAnurag.

It contains structured Markdown documents organized by topic.

### Existing Directory Structure

knowledge/
|
+-- about/
|   +-- about.md
|
+-- profile/
|   +-- about.md
|   +-- education.md
|   +-- genai.md
|   +-- skills.md
|
+-- projects/
|   +-- readybuy.md
|   +-- medicare.md
|   +-- studywithme.md
|
+-- interview/
|   +-- backend.md
|   +-- behavioural.md
|   +-- projects.md
|
+-- skills/
|   +-- skills.md
|
+-- resume/
|
+-- writing-samples/

### Knowledge Categories

**Personal Information**

Contains general information about Anurag and his background.

**Profile Information**

Contains education, technical skills, professional identity, and Generative AI experience.

**Project Information**

Contains detailed technical documentation about ReadyBuy, Medicare, and StudyWithMe.

**Interview Preparation**

Contains backend engineering, project explanations, and behavioral interview information.

**Technical Skills**

Contains detailed technical knowledge and engineering concepts.

**Resume**

Contains resume information used as an additional knowledge source.

### Knowledge Base Design Principle

The knowledge base should contain distinct documents with clear retrieval purposes.

Personal profile documents should not unnecessarily duplicate detailed project implementation documents.

For example:

- `profile/about.md` explains Anurag's professional identity.
- `profile/skills.md` describes his technical skills.
- `projects/readybuy.md` explains ReadyBuy's implementation.
- `interview/backend.md` contains backend engineering interview knowledge.

This separation helps retrieval identify the appropriate source for different questions.

The existing knowledge base should be preserved and improved rather than regenerated unnecessarily.

---

## 6. Document Ingestion Pipeline

The ingestion pipeline reads Markdown documents and prepares them for storage in Qdrant.

The inspected implementation is located in:

`app/ingestion/index_knowledge.py`

### Step 1: Discover Markdown Files

The ingestion script searches the knowledge directory recursively for Markdown files.

It identifies the available `.md` documents.

### Step 2: Infer Document Type

The ingestion implementation derives document categories from directory names.

Examples include:

- projects
- profile
- about
- interview
- skills
- resume

Project documents also receive a project name in their metadata.

### Step 3: Parse Markdown Documents

The Markdown parser reads each document and identifies its headings.

The implementation uses heading-based parsing to divide documents into independent sections.

For example:

# ReadyBuy

## Architecture

## Redis

## RabbitMQ

These headings help organize the resulting document chunks.

### Step 4: Generate Metadata

Each chunk receives metadata such as:

- source
- document_type
- document_title
- section
- parent_section
- owner
- chunk_index
- project, where applicable

The owner field identifies Anurag Kumar.

### Step 5: Construct Embedding Text

The ingestion pipeline creates richer embedding text using document information and section metadata.

For example, instead of embedding only:

"Redis is used for caching."

The embedding input includes contextual information such as:

"Project: ReadyBuy
Section: Redis
Redis is used for caching."

This provides additional context to the embedding model.

### Step 6: Generate Embeddings

FastEmbed converts the enriched document chunks into numerical vectors using the configured BGE model.

### Step 7: Store Vectors in Qdrant

The generated vectors and document metadata are stored in the Qdrant collection.

The vector-store implementation uses deterministic UUID generation based on:

- source
- section
- chunk_index

This provides stable point identifiers for repeated indexing of chunks with the same identity.

The ingestion implementation uses Qdrant upsert operations.

---

## 7. Retrieval-Augmented Generation Pipeline

RAG is the central architecture of AskAnurag.

Instead of asking Gemini to answer questions using only its pretrained knowledge, the application first retrieves relevant information from Anurag's knowledge base.

### End-to-End Workflow

User Question
     |
     v
Question Embedding
     |
     v
Qdrant Semantic Search
     |
     v
Similarity Filtering
     |
     v
Relevant Document Chunks
     |
     v
Context Construction
     |
     v
Gemini Prompt
     |
     v
Generated Answer
     |
     v
Sources and Response

### Step 1: User Question

A user asks a natural-language question.

Example:

"Tell me about your backend development experience."

### Step 2: Query Embedding

FastEmbed converts the question into a 384-dimensional vector.

The question vector represents its semantic meaning.

### Step 3: Semantic Search

Qdrant compares the question embedding against the stored document embeddings.

The vector database returns the nearest matching document chunks using cosine similarity.

### Step 4: Similarity Filtering

The Retriever filters the retrieved results using a configured similarity threshold.

The current configuration includes:

- Retrieval limit: 3.
- Similarity threshold: 0.45.

These values are configurable through environment settings.

### Step 5: Context Construction

The RAG pipeline extracts text from the retrieved document chunks.

It combines the chunks into a single context string separated by delimiters.

The associated metadata is also retained for source attribution.

### Step 6: Gemini Generation

The generator passes the question and retrieved context to Gemini.

The system prompt instructs the model to:

- Represent Anurag professionally.
- Answer using only the provided context.
- Avoid inventing skills, projects, experience, or achievements.
- Acknowledge insufficient information.
- Maintain concise and professional responses.

### Step 7: Response and Sources

The pipeline returns:

- Generated answer.
- Retrieved source information.
- Document metadata.
- Similarity scores.

Developer mode can also return diagnostic information and latency measurements.

---

## 8. Gemini Integration and Grounded Answer Generation

Gemini is the language generation component of AskAnurag.

Its responsibility is to convert retrieved knowledge into a natural-language response.

The inspected implementation is located in:

`app/rag/generator.py`

### Current Generation Approach

The generator receives two inputs:

1. User question.
2. Retrieved knowledge context.

It constructs a prompt containing instructions, context, and the user's question.

The model then generates an answer.

### Grounding Rules

The existing prompt includes the following principles:

- Answer using only the provided context.
- Speak in first person as Anurag.
- Do not invent experience.
- Do not invent projects.
- Do not invent skills or achievements.
- Acknowledge when the context is insufficient.
- Keep answers professional and concise.

### Why Grounding Matters

AskAnurag represents a real person's professional background.

Incorrect claims about education, employment, project ownership, or technical expertise could misrepresent Anurag to recruiters.

Therefore, factual grounding is more important than producing an impressive-sounding answer.

### Current Improvement Area

The existing generation prompt is intentionally simple.

The current development objective is to improve:

- Answer completeness.
- Conversational behavior.
- Response structure.
- Context utilization.
- Handling of broad questions.
- Handling of multi-part questions.
- Consistency across different question types.

These improvements should be evaluated rather than assumed to be successful.

---

## 9. Source Attribution and Developer Diagnostics

AskAnurag returns source information associated with retrieved knowledge chunks.

Source metadata includes:

- Source filename.
- Document category.
- Project name, where available.
- Document title.
- Section.
- Parent section.
- Chunk index.
- Similarity score.
- Text excerpt.

This helps identify which knowledge documents influenced a generated response.

### Developer Mode

The inspected RAG pipeline also supports developer-mode diagnostics.

It can expose:

- Original query.
- Embedding model.
- Vector database.
- Retrieval limit.
- Retrieved chunks.
- Section information.
- Similarity scores.
- Retrieval latency.
- Generation latency.
- Total response latency.

These diagnostics are useful for identifying retrieval and generation problems.

---

## 10. Current Project Implementation Status

The following status describes the inspected implementation and the latest observed application behavior.

### A. Implemented Components

**1. Python AI Service**

A Python-based AI service has been implemented.

**2. FastAPI Backend**

The backend includes:

- Application initialization.
- CORS configuration.
- Health endpoint.
- Chat endpoint.
- About endpoint.
- Request and response schemas.

**3. Gemini Integration**

The generator connects to Gemini through the Google Gen AI SDK.

**4. Embedding Generation**

FastEmbed generates embeddings using the configured BGE model.

**5. Qdrant Integration**

The vector store supports:

- Collection creation.
- Vector insertion.
- Deterministic point IDs.
- Upsert operations.
- Cosine similarity search.
- Collection deletion.

**6. Markdown Ingestion**

The application includes Markdown parsing, heading-based chunking, metadata generation, and embedding preparation.

**7. PDF Extraction**

The existing ingestion utilities include PDF text extraction using PyPDF.

**8. Semantic Retrieval**

The Retriever generates question embeddings and queries Qdrant.

**9. RAG Context Construction**

The RAG pipeline combines retrieved chunks and passes the resulting context to Gemini.

**10. Source Attribution**

The application returns metadata for retrieved sources.

**11. Evaluation Infrastructure**

The project contains a retrieval evaluation dataset and an evaluation script.

---

### B. Components Present but Not Fully Integrated

**Hybrid Retrieval**

The codebase contains:

- KeywordRetriever using BM25.
- HybridRetriever.
- Reciprocal Rank Fusion (RRF).

The hybrid retriever combines semantic and keyword retrieval rankings.

However, the inspected end-to-end RAGPipeline directly initializes the semantic Retriever.

Therefore, hybrid retrieval exists as code but is not yet integrated into the active chat pipeline in the inspected version.

**Query Rewriting**

A query rewriting module exists in the codebase.

Its integration into the active end-to-end pipeline has not been established by the inspected implementation.

These components require integration and testing before being described as active production features.

---

### C. Current Debugging and Improvement Work

The current application successfully starts using:

`python -m app.chat`

The observed runtime confirms that:

- The Python application starts.
- The Gemini generation request executes.
- The Qdrant connection is established sufficiently for retrieval.
- The application returns an answer and source information.

However, the following issue was observed.

#### Issue: Broad Personal Questions Return Incomplete Answers

Question:

"Tell me about yourself."

Observed response:

The assistant stated that detailed background information had not been provided in its context.

However, retrieval returned:

`readybuy.md`

with three displayed results having the same similarity score of approximately 0.624.

This indicates that the system did not provide sufficiently relevant and diverse context for the broad personal question.

The exact root cause has not yet been established.

Potential investigation areas include:

- Knowledge ingestion completeness.
- Chunk metadata.
- Duplicate vector identities.
- Similarity ranking.
- Retrieval diversity.
- Retrieval limit.
- Context construction.
- Prompt behavior.

The current priority is to investigate the retrieval pipeline before making unnecessary changes to the knowledge base.

#### Current Python Environment Warnings

The observed runtime also reports:

- Python 3.9 end-of-life warning.
- LibreSSL compatibility warning from urllib3.
- Qdrant client/server version compatibility warning.

These warnings have not prevented the observed chat request from executing.

Environment modernization and dependency compatibility are separate maintenance tasks.

---

## 11. Retrieval Evaluation

AskAnurag includes a retrieval evaluation infrastructure.

The inspected project contains:

- `evaluation/dataset.json`
- `evaluation/evaluate_retrieval.py`
- `test_retrieval.py`

### Evaluation Objective

The goal is to determine whether the retriever returns the correct knowledge documents for different questions.

Instead of relying on subjective judgment, retrieval quality should be measured against expected sources.

### Existing Evaluation Metrics

**Hit Rate@1**

Measures whether the expected source appears in the first retrieved result.

**Hit Rate@3**

Measures whether the expected source appears among the first three retrieved results.

**Mean Reciprocal Rank (MRR)**

Measures how highly the first relevant result is ranked.

**Refusal Accuracy**

Measures whether the system correctly refuses questions that cannot be answered from the knowledge base.

### Existing Retrieval Experiment

The evaluation script includes an experiment comparing:

1. Semantic retrieval.
2. Hybrid retrieval.

The script also compares their retrieval metrics.

The existence of the evaluation code does not mean the experiment has already demonstrated an improvement.

No final benchmark result should be claimed until the evaluation is executed and its results are recorded.

### Planned Evaluation Expansion

The next evaluation milestone is to develop a stronger dataset of approximately 50 questions.

The dataset should cover:

- Personal introduction.
- Education.
- Technical skills.
- Professional experience.
- ReadyBuy.
- Medicare.
- StudyWithMe.
- Backend engineering.
- Distributed systems.
- Generative AI.
- Unsupported questions.

It should include broad questions, specific questions, multi-part questions, and questions requiring refusal.

### Answer Quality Evaluation

Retrieval metrics alone are insufficient.

We also need to evaluate:

- Factual accuracy.
- Completeness.
- Relevance.
- Context utilization.
- Hallucination resistance.
- Source consistency.
- Conversational quality.

The goal is to measure both retrieval quality and final answer quality.

---

## 12. Current Development Roadmap

The following roadmap distinguishes current implementation work from planned improvements.

### Phase 1: Existing System Audit

Status: Initial implementation exists; detailed audit and improvements are ongoing.

Objectives:

- Review the existing knowledge base.
- Inspect the ingestion implementation.
- Review the embedding model.
- Understand Qdrant storage and retrieval.
- Review the Gemini system prompt.
- Trace the complete RAG request lifecycle.

### Phase 2: Retrieval Pipeline Improvement

Status: Current priority.

Objectives:

1. Investigate duplicate-looking retrieval results.
2. Verify knowledge ingestion completeness.
3. Inspect document and chunk metadata.
4. Improve retrieval relevance.
5. Improve retrieval diversity.
6. Investigate broad personal questions.
7. Verify context construction.
8. Evaluate semantic versus hybrid retrieval.

The existing knowledge base should be preserved.

### Phase 3: Gemini Response Improvement

Status: Planned improvement.

Objectives:

- Improve system prompt structure.
- Improve response organization.
- Improve conversational behavior.
- Handle broad questions.
- Handle multiple related questions.
- Improve answer completeness.
- Preserve factual grounding.
- Improve refusal behavior.

### Phase 4: Evaluation Framework

Status: Evaluation infrastructure exists; stronger evaluation is planned.

Objectives:

- Expand the dataset to approximately 50 questions.
- Measure Hit@1.
- Measure Hit@3.
- Measure MRR.
- Measure refusal accuracy.
- Evaluate generated answer quality.
- Compare the original and improved pipeline.

### Phase 5: Application Enhancements

Status: Planned.

Potential enhancements include:

- Redis integration for caching.
- Docker Compose for service orchestration.
- Server-Sent Events (SSE) for streaming responses.
- Improved application configuration.
- Better operational logging.
- Error handling and reliability improvements.

### Phase 6: Voice Capabilities

Status: Planned.

Potential capabilities:

- Text-to-speech.
- English voice output.
- Hindi voice output.
- Marathi voice output.

These capabilities are not yet established as implemented in the inspected backend.

### Phase 7: Deployment and Documentation

Status: Planned.

Objectives:

- Deployment configuration.
- Environment configuration.
- Production-oriented setup.
- Complete project README.
- Architecture documentation.
- Setup instructions.
- API documentation.
- Evaluation results.

---

## 13. Engineering Decisions and Trade-Offs

### Why RAG Instead of Only Using an LLM?

A standalone language model may generate information that is not accurate or specific to Anurag.

RAG provides relevant personal information at generation time.

This improves grounding and makes it easier to update the assistant's knowledge without retraining the language model.

### Why Qdrant?

Qdrant provides vector storage and similarity search for embedding-based retrieval.

It allows the application to search knowledge based on semantic similarity rather than relying exclusively on exact keyword matching.

### Why FastEmbed?

FastEmbed provides a practical way to generate document and query embeddings within the Python application.

It uses the selected BGE embedding model.

### Why Metadata-Aware Chunking?

Storing section information and source metadata helps identify where retrieved information originated.

It also makes debugging retrieval results easier.

### Why Separate Ingestion and Retrieval?

Knowledge ingestion and question answering have different responsibilities.

Ingestion prepares and indexes knowledge.

Retrieval finds relevant information when users ask questions.

Generation converts that information into natural-language answers.

Keeping these responsibilities separate makes the system easier to understand, debug, and improve.

### Why Evaluate the System?

A RAG application may generate fluent answers even when retrieval is incorrect.

Evaluation helps identify whether the right information was retrieved and whether the generated response accurately represents that information.

---

## 14. Anurag's Role and Technical Learning

Through AskAnurag, Anurag is exploring how Generative AI capabilities can be integrated into conventional software applications.

His work involves:

- Designing the RAG architecture.
- Organizing personal knowledge documents.
- Implementing document ingestion.
- Generating embeddings.
- Integrating Qdrant.
- Implementing semantic retrieval.
- Integrating Gemini.
- Constructing generation context.
- Returning source metadata.
- Investigating retrieval problems.
- Building evaluation infrastructure.

The project combines backend engineering with practical AI application development.

It provides experience in connecting external AI services, vector databases, document processing, and API-based application architecture.

---

## 15. How AskAnurag Should Represent This Experience

When discussing Anurag's Generative AI experience, AskAnurag should follow these guidelines:

1. Describe AskAnurag as a RAG-based personal portfolio assistant.
2. Explain that it retrieves information from a structured personal knowledge base.
3. Mention FastAPI as the Python backend framework.
4. Mention FastEmbed and BGE as the embedding technology.
5. Mention Qdrant as the vector database.
6. Mention Gemini as the language generation model.
7. Explain semantic search and context-grounded generation.
8. Distinguish the implemented semantic retriever from the hybrid retrieval code that has not yet been integrated into the active pipeline.
9. Distinguish current debugging work from completed features.
10. Do not claim that the application is fully production-ready.
11. Do not claim that streaming or voice functionality is implemented.
12. Do not invent deployment status, performance benchmarks, or user statistics.
13. Do not claim that retrieval evaluation has demonstrated improvement until actual results are available.
14. Represent Generative AI as practical exposure and application development experience.
15. Do not describe Anurag as an AI researcher.

---

## 16. Interview Explanation

When asked about AskAnurag in an interview, Anurag can explain it as follows:

"I developed AskAnurag, a personal AI portfolio assistant based on Retrieval-Augmented Generation.

The idea was to build a conversational system that could answer questions about my education, technical skills, projects, and experience using my own knowledge base.

I used FastAPI for the Python backend, FastEmbed with the BGE-small embedding model to generate embeddings, Qdrant for vector storage and semantic retrieval, and Gemini for generating responses.

The workflow starts when a user submits a question. The system converts the question into an embedding, searches Qdrant for relevant knowledge chunks, constructs a context from the retrieved information, and passes that context along with the question to Gemini.

The system also returns source information so that we can understand which documents were retrieved.

One of the challenges I am currently working on is improving retrieval quality, particularly for broad questions where the system needs to retrieve information from multiple knowledge documents instead of relying on one project document.

I am also developing a stronger evaluation approach to measure retrieval relevance and answer quality rather than judging the system only by how fluent its responses sound."

This explanation should be adapted to reflect the latest actual implementation status.

---

## 17. Related Knowledge Documents

For additional information, retrieve:

- `about/about.md` — Personal background.
- `profile/about.md` — Professional identity.
- `profile/education.md` — Academic background.
- `profile/skills.md` — Technical skills.
- `skills/skills.md` — Detailed technical explanations.
- `projects/readybuy.md` — Backend engineering and distributed systems experience.
- `projects/medicare.md` — Full-stack healthcare application.
- `projects/studywithme.md` — Academic resource platform.
- `interview/backend.md` — Backend engineering interview preparation.
- `interview/projects.md` — Project interview explanations.
