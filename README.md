# AgentVecta
### Enterprise-Grade Agentic RAG | Intelligent Document Intelligence & AI Agents

<p align="center">
  <b>Transforming documents into an intelligent, searchable knowledge system using Agentic AI and Retrieval-Augmented Generation.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi" />
  <img src="https://img.shields.io/badge/LangGraph-Agentic%20AI-orange" />
  <img src="https://img.shields.io/badge/Qdrant-Vector%20Database-red" />
  <img src="https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit" />
</p>

---

## Overview

**AgentVecta** is an enterprise-oriented Agentic Retrieval-Augmented Generation (RAG) system designed to make information stored in documents accessible through intelligent, context-aware conversations.

Traditional document search systems primarily depend on keyword matching and static retrieval mechanisms. AgentVecta brings together semantic search, vector databases, LLM-powered reasoning, and agentic workflow orchestration to provide a more flexible approach to document-based question answering.

The system is built around a modular architecture consisting of a FastAPI backend, Streamlit interface, LangChain and LangGraph orchestration, Gemini-powered embeddings, Qdrant vector storage, and LLM integrations through Groq and Portkey.

It also incorporates document parsing, retrieval reranking, safety guardrails, observability, and RAG evaluation integrations.

### Core Objectives

- Enable intelligent question answering over uploaded documents.
- Convert unstructured document content into searchable vector representations.
- Retrieve context using semantic similarity rather than relying exclusively on keywords.
- Integrate agentic workflow orchestration using LangGraph.
- Improve retrieval relevance through reranking.
- Support controlled and safety-aware LLM interactions.
- Provide an architecture that can be evaluated, monitored, and extended.

## System Architecture

AgentVecta follows a modular architecture in which the user interface communicates with the backend API, while the backend coordinates document processing, vector retrieval, agent execution, and LLM interactions.

### 1. High-Level Architecture

```mermaid
flowchart TB
    U["User"] --> UI["Streamlit Frontend"]

    UI <-->|"HTTP Requests / Responses"| API["FastAPI Backend"]

    subgraph CORE["AgentVecta Core System"]
        API --> ORCH["LangChain / LangGraph Orchestration"]

        ORCH --> GUARD["NeMo Guardrails"]

        GUARD --> AGENT["Agent Workflow"]

        AGENT --> RET["Retrieval Engine"]
        AGENT --> LLM["LLM Integration"]

        RET --> QDRANT[("Qdrant Vector Database")]
        RET --> RERANK["FlashRank Reranker"]

        LLM --> GROQ["Groq"]
        LLM --> PORTKEY["Portkey Gateway"]
    end

    subgraph INGESTION["Document Ingestion Pipeline"]
        DOC["PDF / DOCX / PPTX / HTML"]
        DOC --> PARSE["Document Parsers"]
        PARSE --> CHUNK["Text Processing and Chunking"]
        CHUNK --> EMBED["Gemini Embeddings"]
        EMBED --> QDRANT
    end

    subgraph MONITORING["Observability and Evaluation"]
        OBS["LangSmith / Langfuse / Logfire"]
        EVAL["RAGAS / DeepEval"]
    end

    ORCH -.-> OBS
    RET -.-> EVAL
    AGENT -.-> OBS

    LLM --> ANSWER["Contextual Answer"]
    ANSWER --> API
    API --> UI
    UI --> U
```

**Architecture explanation:**

| Component | Responsibility |
|---|---|
| Streamlit | User-facing chat and application interface |
| FastAPI | Backend API and request handling |
| LangChain | LLM and retrieval integrations |
| LangGraph | Structured agent workflow orchestration |
| NeMo Guardrails | Safety and interaction controls |
| Gemini | Document embedding generation |
| Qdrant | Vector storage and similarity retrieval |
| FlashRank | Retrieved-document reranking |
| Groq | LLM inference integration |
| Portkey | LLM gateway and routing integration |
| LangSmith / Langfuse | Tracing and observability |
| RAGAS / DeepEval | RAG quality and evaluation |

---

## 2. Document Ingestion Pipeline

The ingestion pipeline transforms uploaded documents into structured, searchable knowledge representations.

Instead of directly passing entire documents to an LLM, the system uses document extraction and vectorization components to prepare information for retrieval.

### Document Ingestion Workflow

```mermaid
flowchart TD
    A["Document Upload"] --> B{"Supported Format?"}

    B -->|"PDF"| C["PyPDF / PDFPlumber"]
    B -->|"DOCX"| D["Python-docx / Unstructured"]
    B -->|"PPTX"| E["Python-pptx / Unstructured"]
    B -->|"HTML"| F["BeautifulSoup"]

    C --> G["Text Extraction"]
    D --> G
    E --> G
    F --> G

    G --> H["Text Cleaning and Normalization"]
    H --> I["Text Chunking"]
    I --> J["Gemini Embedding Model"]
    J --> K["Vector Representations"]
    K --> L[("Qdrant Vector Database")]

    L --> M["Knowledge Base Ready for Retrieval"]
```

### Ingestion Stages

**1. Document Upload**

The user provides documents through the application interface.

Supported document-processing dependencies include:

- PDF: PyPDF and PDFPlumber.
- Word: Python-docx and Unstructured.
- PowerPoint: Python-pptx and Unstructured.
- HTML: BeautifulSoup.

**2. Text Extraction**

Document parsers extract textual content from different file formats.

This abstraction allows documents from multiple sources to enter a common processing pipeline.

**3. Text Processing**

Extracted text is prepared for embedding generation.

Typical preparation operations include:

- Removing unnecessary whitespace.
- Normalizing extracted text.
- Dividing long content into smaller chunks.
- Preserving document-related metadata where supported.

**4. Embedding Generation**

Gemini embedding models convert textual chunks into numerical vector representations.

These vectors represent semantic information and allow conceptually similar content to be retrieved even when the wording of a query differs from the original document.

**5. Vector Storage**

The generated embeddings are stored in Qdrant for subsequent similarity-based retrieval.

---

## 3. Query Processing and Retrieval Pipeline

The retrieval pipeline is responsible for identifying document segments relevant to a user's question.

Unlike conventional keyword search, semantic retrieval compares vector representations to identify contextually related information.

### Query-to-Answer Workflow

```mermaid
flowchart TD
    A["User Query"] --> B["FastAPI Request Handler"]
    B --> C["Input Validation and Guardrails"]

    C --> D["LangGraph Agent Workflow"]

    D --> E["Query Processing"]
    E --> F["Gemini Query Embedding"]

    F --> G["Qdrant Similarity Search"]

    G --> H["Candidate Document Chunks"]

    H --> I["FlashRank Reranking"]

    I --> J["Top Relevant Context"]

    J --> K["LLM Prompt Construction"]

    K --> L["Groq / Portkey LLM Integration"]

    L --> M["Answer Generation"]

    M --> N["Output Guardrails"]

    N --> O["Response to FastAPI"]
    O --> P["Streamlit Chat Interface"]
```

### Retrieval Stages

**1. Query Processing**

The user's question is received through the backend API and prepared for processing.

**2. Query Embedding**

The query is transformed into a vector using the embedding integration.

**3. Semantic Retrieval**

Qdrant compares the query representation with stored document vectors and retrieves relevant candidate chunks.

**4. Reranking with FlashRank**

Initial retrieval results can contain documents that are semantically related but not equally relevant.

FlashRank provides a cross-encoder-based reranking mechanism to reorder retrieved candidates based on their relevance to the query.

**5. Context Construction**

The selected document chunks are organized into contextual information for the language model.

**6. LLM Response Generation**

The retrieved context and original query are provided to the configured LLM integration.

The model generates an answer grounded in the retrieved information.

**7. Response Delivery**

The generated response passes through the configured output-control layer before being returned to the user interface.

---

## 4. Agentic Workflow Architecture

AgentVecta incorporates LangGraph for state-based agent workflow orchestration.

LangGraph supports structured execution flows, conditional transitions, and cyclic workflows, allowing an application to coordinate multiple processing stages rather than relying exclusively on a single linear LLM call.

### Agentic RAG Workflow

```mermaid
flowchart TD
    START(["START"]) --> INPUT["Receive User Query"]

    INPUT --> GUARD["Input Guardrails"]

    GUARD --> VALID{"Input Valid?"}

    VALID -->|"No"| REJECT["Reject / Safe Response"]
    VALID -->|"Yes"| ROUTE["Agent Workflow"]

    ROUTE --> RETRIEVE["Retrieve Context"]
    RETRIEVE --> ASSESS["Assess Retrieved Context"]

    ASSESS --> DECISION{"Sufficient Context?"}

    DECISION -->|"No"| REFINE["Refine Retrieval Query"]
    REFINE --> RETRIEVE

    DECISION -->|"Yes"| GENERATE["LLM Answer Generation"]

    GENERATE --> CHECK["Output Validation"]

    CHECK --> SAFE{"Response Safe?"}

    SAFE -->|"No"| REVISE["Revise / Safe Response"]
    SAFE -->|"Yes"| RESPONSE["Return Answer"]

    REJECT --> END(["END"])
    REVISE --> END
    RESPONSE --> END
```

*This diagram represents the intended agentic RAG workflow. Exact node names, routing conditions, and retry policies should be aligned with the implemented LangGraph graph.*

### Why LangGraph?

LangGraph is particularly useful for applications that require more than simple prompt-response execution.

Its state-based workflow model supports:

- Maintaining state across workflow steps.
- Conditional routing between processing stages.
- Cyclic execution and controlled retries.
- Coordination between retrieval and generation.
- More structured execution of complex AI workflows.

---

## 5. Safety and Guardrails

AgentVecta includes NVIDIA NeMo Guardrails as part of its safety-oriented technology stack.

Guardrails can help control interactions before and after LLM execution.

### Safety Workflow

```mermaid
flowchart TD
    A["User Input"] --> B["Input Guardrails"]

    B --> C{"Allowed Input?"}

    C -->|"No"| D["Safe Rejection"]
    C -->|"Yes"| E["RAG / Agent Workflow"]

    E --> F["LLM Response"]

    F --> G["Output Guardrails"]

    G --> H{"Response Valid?"}

    H -->|"No"| I["Block or Revise"]
    H -->|"Yes"| J["Deliver Response"]

    D --> K(["END"])
    I --> K
    J --> K
```

The guardrail integration is intended to provide an additional control layer around AI interactions. Actual policies and enabled rails depend on the application's configuration.

---

## 6. LLM Integration and Gateway

The project includes integrations with multiple LLM ecosystems.

| Integration | Purpose |
|---|---|
| Groq | LLM inference through LangChain's Groq integration |
| Google Gemini | Embedding generation |
| Portkey | Unified LLM gateway, routing, and fallback capabilities |
| OpenAI-compatible integration | Standardized model interface through LangChain |

Portkey provides an integration point for centralized model routing and gateway-level observability.

The architecture can support different model providers without requiring the entire retrieval pipeline to be redesigned.

---

## 7. Observability and Evaluation

A RAG system should not only generate answers; it should also provide ways to inspect execution and evaluate answer quality.

AgentVecta includes several tools for this purpose.

### Observability Stack

| Tool | Purpose |
|---|---|
| LangSmith | LangChain and LangGraph execution tracing |
| Langfuse | LLM observability, tracing, and feedback |
| Pydantic Logfire | Application instrumentation and monitoring |
| Loguru | Structured application logging |

### RAG Evaluation Stack

| Tool | Purpose |
|---|---|
| RAGAS | Retrieval and generation quality evaluation |
| DeepEval | LLM application evaluation and testing |

### Evaluation Dimensions

The evaluation integrations support assessment of metrics such as:

- **Faithfulness:** Whether generated answers are supported by retrieved context.
- **Answer Relevancy:** Whether the generated answer addresses the original question.
- **Context Precision:** Whether retrieved context is relevant.
- **Context Recall:** Whether the retrieval process captures relevant information.

These are evaluation capabilities provided by the included libraries; actual evaluation scores depend on configured datasets and evaluation runs.

---

## 8. Technology Stack

### Backend & API Development
- Python
- FastAPI
- Uvicorn
- Pydantic
- Requests

### Frontend
- Streamlit

### Agentic AI & LLM Orchestration
- LangChain
- LangGraph
- LangChain Community
- LangChain Groq
- LangChain Google GenAI
- LangChain OpenAI

### Embeddings & Vector Database
- Google Gemini Embeddings
- Sentence Transformers
- Qdrant

### Retrieval & Reranking
- Semantic Vector Search
- FlashRank

### Document Processing
- PyPDF
- PDFPlumber
- Python-docx
- Python-pptx
- Unstructured
- BeautifulSoup

### AI Safety & Gateway
- NVIDIA NeMo Guardrails
- NVIDIA AI Endpoints Integration
- Portkey

### Monitoring & Evaluation
- LangSmith
- Langfuse
- Pydantic Logfire
- Loguru
- RAGAS
- DeepEval

---

## 9. Project Structure

```text
AgentVecta/
│
├── app/
│   └── Backend application and API components
│
├── ui/
│   └── Streamlit frontend components
│
├── requirements.txt
│   └── Python dependencies
│
├── .gitignore
│
└── README.md
```

The backend and UI are separated into dedicated directories to maintain a modular application structure.

---

## 10. Installation and Setup

### Prerequisites

- Python 3.10 or compatible version.
- Git.
- API credentials for the integrations you intend to use.
- Qdrant instance configured for vector storage.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Vaibhav0-07/AgentVecta.git

cd AgentVecta
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip

pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the root directory.

Example configuration template:

```env
# LLM Providers
GROQ_API_KEY=
GOOGLE_API_KEY=
OPENAI_API_KEY=

# Portkey
PORTKEY_API_KEY=

# Vector Database
QDRANT_URL=
QDRANT_API_KEY=

# Observability
LANGCHAIN_API_KEY=
LANGFUSE_SECRET_KEY=
LANGFUSE_PUBLIC_KEY=
```

Only configure credentials required by the integrations enabled in the application. Variable names must match those expected by the actual source code.

### Step 5: Run the Application

The repository separates its backend and frontend into `app/` and `ui/`.

Start the FastAPI server using the actual backend module:

```bash
uvicorn <backend_module>:app --reload
```

Launch the Streamlit interface using its actual entry-point file:

```bash
streamlit run <streamlit_entrypoint.py>
```

The exact module names and startup commands should be confirmed from the application source.

---

## 11. Key Design Considerations

### Modular Architecture

The separation of the API, UI, retrieval components, and LLM integrations makes the system easier to extend and maintain.

### Context-Aware Responses

Retrieval-Augmented Generation allows the LLM to use relevant document information instead of depending exclusively on its pretrained knowledge.

### Retrieval Quality

Combining vector similarity retrieval with a reranking component provides an additional stage for improving the relevance of retrieved context.

### Flexible Model Integration

The inclusion of Groq, Gemini, and Portkey integrations provides flexibility in choosing and connecting model services.

### Evaluation and Observability

Dedicated tracing and evaluation integrations provide a foundation for debugging and measuring RAG application quality.

---

## 12. Future Scope

Potential improvements include:

- Hybrid retrieval combining dense vector search and keyword search.
- Advanced multi-agent collaboration and specialized agent roles.
- Persistent conversational memory.
- Metadata-aware filtering and retrieval.
- Query decomposition and multi-step retrieval.
- Source attribution and document-level citations.
- Advanced document ingestion and OCR.
- Automated RAG benchmarking.
- Production deployment with authentication and role-based access control.
- Scalable background document-processing pipelines.

---

## 13. Contributing

Contributions and suggestions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Commit and push your changes.
5. Open a Pull Request.

---

## Author

**Vaibhav Pandey**

GitHub: [@Vaibhav0-07](https://github.com/Vaibhav0-07)

**Repository:** [AgentVecta](https://github.com/Vaibhav0-07/AgentVecta)

---

## License

Refer to the repository for licensing information.
