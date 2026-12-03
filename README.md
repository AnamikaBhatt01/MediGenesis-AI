# MediGenesis AI 🧬
### An Evidence-Grounded Multi-Agent Framework for Drug Discovery Knowledge Retrieval and Intelligent Reasoning

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Framework-Streamlit-FF4B4B.svg)](https://streamlit.io/)
[![LLM](https://img.shields.io/badge/LLM-Groq-orange.svg)](https://groq.com/)
[![Research](https://img.shields.io/badge/Research-Evidence--Grounded-green.svg)]()
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

MediGenesis AI is an evidence-grounded, multi-agent artificial intelligence framework designed to support drug discovery research through scientific literature retrieval, evidence extraction, knowledge graph construction, retrieval-augmented generation (RAG), and intelligent reasoning.

The framework combines scientific publications with specialized AI agents to organize biomedical knowledge, identify relationships between research entities, prioritize potential therapeutic targets, and generate source-linked research insights.

The current research focus is **Alzheimer's disease**, with an emphasis on understanding disease-associated biological targets, pathways, and potential therapeutic relationships.

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Problem Statement](#-problem-statement)
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Multi-Agent Framework](#-multi-agent-framework)
- [Research Workflow](#-research-workflow)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [Environment Configuration](#-environment-configuration)
- [Running the Application](#-running-the-application)
- [Application Modules](#-application-modules)
- [Research Focus](#-research-focus)
- [Evidence and Validation](#-evidence-and-validation)
- [Limitations](#-limitations)
- [Future Scope](#-future-scope)
- [Contributing](#-contributing)
- [Disclaimer](#-disclaimer)
- [Author](#-author)

---

## 🔬 Overview

Drug discovery research requires the analysis of large volumes of scientific literature, biological evidence, molecular interactions, and disease-related mechanisms.

Researchers often need to search multiple scientific databases, extract relevant findings, connect related biological entities, and interpret evidence from different publications.

MediGenesis AI aims to simplify this process through a modular multi-agent architecture.

Instead of relying on a single language model to answer biomedical questions, the system divides the research workflow into specialized tasks handled by dedicated agents.

The framework integrates:

- Scientific literature retrieval through Europe PMC.
- Automated extraction of relevant biomedical evidence.
- Evidence organization and validation.
- Retrieval-Augmented Generation (RAG).
- Biomedical knowledge graph construction.
- AI-assisted drug and target reasoning.
- Target prioritization based on retrieved research evidence.
- Research reporting and visualization.

**Core objective:** Transform scientific literature into structured, traceable, and interpretable research knowledge that can support early-stage drug discovery exploration.

---

## 🎯 Problem Statement

Traditional drug discovery research faces several information-related challenges:

1. **Information overload:** Scientific databases contain extensive publications that are difficult to analyze manually.
2. **Fragmented knowledge:** Relevant findings are distributed across different research articles.
3. **Evidence extraction:** Identifying useful experimental findings and biomedical relationships requires considerable time.
4. **Knowledge connectivity:** Understanding relationships between genes, proteins, pathways, and diseases is challenging.
5. **Source traceability:** AI-generated research insights must be connected to their supporting scientific sources.
6. **Research prioritization:** Comparing potential therapeutic targets requires organizing and interpreting multiple pieces of evidence.

MediGenesis AI addresses these challenges by integrating literature retrieval, evidence extraction, knowledge representation, and AI-assisted reasoning into a unified research workflow.

---

## ✨ Key Features

### 1. Scientific Literature Retrieval
- Retrieves biomedical publications using Europe PMC.
- Searches research articles using relevant scientific queries.
- Collects available publication metadata and abstracts.
- Captures identifiers such as PMID and DOI when available.
- Provides publication URLs for source verification.

### 2. Automated Evidence Extraction
- Extracts relevant information from retrieved publications.
- Identifies biomedical entities and research findings.
- Organizes evidence into structured records.
- Maintains connections between extracted findings and their source publications.

### 3. Retrieval-Augmented Generation (RAG)
- Uses retrieved scientific literature as the knowledge source.
- Processes research information into searchable chunks.
- Retrieves relevant evidence for research queries.
- Supports context-grounded AI responses.
- Helps reduce unsupported answers by connecting reasoning to retrieved evidence.

### 4. Biomedical Knowledge Graph
- Represents biomedical entities as graph nodes.
- Connects related entities through identified relationships.
- Stores supporting evidence information.
- Helps visualize connections between disease-associated targets and biological concepts.

**Important:** Co-mentions and literature-derived associations are not automatically proof of causal, molecular, or therapeutic relationships.

### 5. AI-Assisted Drug Reasoning
- Analyzes retrieved biomedical evidence.
- Supports exploration of disease-associated targets.
- Identifies potentially relevant biological relationships.
- Helps organize research findings for further investigation.

### 6. Target Prioritization
- Applies an evidence-based scoring approach to organize candidate targets.
- Considers publication and evidence counts.
- Helps researchers identify targets that may deserve further investigation.

The current prioritization score is a research-ranking heuristic, not a validated biological efficacy or drug success prediction model.

### 7. Research Dashboard
- Provides a centralized research interface.
- Displays literature and evidence statistics.
- Presents knowledge graph information.
- Supports navigation across research modules.

### 8. Research Reports
- Organizes research findings into structured outputs.
- Supports evidence-oriented research documentation.
- Helps summarize retrieved literature and reasoning results.

---

## 🏗️ System Architecture

MediGenesis AI follows a modular multi-agent architecture in which individual components perform specialized research tasks.

```mermaid
flowchart TD
    A[User Research Query] --> B[Streamlit Interface]
    B --> C[Literature Retrieval Agent]
    C --> D[Europe PMC API]
    D --> E[Retrieved Publications]
    E --> F[Evidence Extraction Agent]
    F --> G[Evidence Validation Agent]
    G --> H[RAG Knowledge Base]
    G --> I[Knowledge Graph Agent]
    H --> J[Drug Reasoning Agent]
    I --> J
    J --> K[Target Prioritization]
    K --> L[Research Insights and Reports]
    L --> B
```

### Architecture Components

| Component | Responsibility |
|---|---|
| User Interface | Accepts research queries and displays results |
| Literature Retrieval | Retrieves scientific publications |
| Evidence Extraction | Extracts relevant scientific findings |
| Evidence Validation | Checks and organizes extracted evidence |
| RAG Pipeline | Retrieves relevant scientific context |
| Knowledge Graph | Represents biomedical entities and relationships |
| Drug Reasoning | Supports evidence-based research reasoning |
| Target Prioritization | Ranks candidate targets using research evidence |
| Reporting | Organizes research results into reports |

---

## 🤖 Multi-Agent Framework

The system uses specialized agents to divide complex research activities into manageable tasks.

| Agent | Primary Responsibility |
|---|---|
| Literature Agent | Coordinates scientific literature retrieval |
| Query Agent | Processes and manages research queries |
| Research Retriever | Retrieves relevant publications |
| Evidence Agent | Extracts scientific evidence from publications |
| Validation Agent | Validates and organizes extracted findings |
| Knowledge Graph Agent | Builds and manages biomedical relationships |
| Drug Reasoning Agent | Analyzes evidence for drug discovery research |
| Drug Discovery Reasoner | Coordinates research reasoning |
| Target Prioritizer | Prioritizes candidate biological targets |

The modular design allows individual agents to be improved or extended without requiring a complete redesign of the system.

---

## 🔄 Research Workflow

The research process follows these major stages:

**1. Query Input**

The user enters a disease-related or biomedical research query.

**2. Literature Retrieval**

The retrieval module searches Europe PMC and collects relevant scientific publications.

**3. Evidence Extraction**

The evidence module processes available publication information and extracts relevant findings.

**4. Evidence Validation**

Extracted findings are organized and checked to improve traceability and consistency.

**5. Knowledge Organization**

The system prepares evidence for RAG retrieval and represents identified biomedical entities and relationships in a knowledge graph.

**6. AI-Assisted Reasoning**

The reasoning module analyzes relevant retrieved evidence to generate research-oriented insights.

**7. Target Prioritization**

Candidate biological targets can be organized using the current evidence-based scoring approach.

**8. Research Output**

The application presents literature findings, evidence, graph relationships, and reasoning outputs through its Streamlit interface.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development language |
| Streamlit | Interactive research application |
| Groq | LLM inference |
| Europe PMC API | Scientific literature retrieval |
| RAG | Evidence-grounded information retrieval |
| Knowledge Graph | Biomedical entity and relationship representation |
| Graphviz | Knowledge graph visualization |
| Pandas | Data processing and organization |
| REST APIs | Communication with external research services |
| Git and GitHub | Version control and project hosting |

---

## 📁 Project Structure

The project follows a modular directory structure.

```text
MediGenesis-AI/
│
├── app.py
│
├── app/
│   ├── agents/
│   ├── core/
│   ├── knowledge_graph/
│   ├── rag/
│   ├── reasoning/
│   ├── reporting/
│   ├── retrieval/
│   ├── utils/
│   └── validation/
│
├── assets/
│
├── components/
│
├── config/
│
├── pages/
│
├── tests/
│
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

### Directory Description

- `app/agents/` — Specialized research agents.
- `app/core/` — Core application functionality.
- `app/knowledge_graph/` — Knowledge graph construction and management.
- `app/rag/` — Retrieval-Augmented Generation components.
- `app/reasoning/` — Drug discovery reasoning and target prioritization.
- `app/reporting/` — Research reporting functionality.
- `app/retrieval/` — Scientific literature retrieval.
- `app/utils/` — Shared utilities.
- `app/validation/` — Evidence validation components.
- `assets/` — Application assets.
- `components/` — Reusable interface components.
- `config/` — Configuration settings.
- `pages/` — Streamlit application pages.
- `tests/` — Project tests.

---

## ⚙️ Installation and Setup

Follow these steps to run MediGenesis AI locally.

### Prerequisites

Make sure you have installed:

- Python 3.10 or higher.
- Git.
- A Groq API key.
- A Hugging Face access token if required by the configured application components.

### Step 1: Clone the Repository

```bash
git clone https://github.com/AnamikaBhatt01/MediGenesis-AI.git
```

### Step 2: Navigate to the Project Directory

```bash
cd MediGenesis-AI
```

### Step 3: Create a Virtual Environment

**Windows:**

```powershell
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

```powershell
.venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure Environment Variables

Create a local `.env` file in the project root directory.

Copy the example file:

```powershell
Copy-Item .env.example .env
```

Add your own API credentials to `.env`.

### Step 7: Run the Application

```bash
streamlit run app.py
```

The application should open in your default browser.

---

## 🔐 Environment Configuration

MediGenesis AI uses environment variables to manage API credentials.

Example `.env.example`:

```env
GROQ_API_KEY=your_groq_api_key_here
HF_TOKEN=your_huggingface_token_here
```

### Getting API Credentials

- Groq API: https://console.groq.com/keys
- Hugging Face: https://huggingface.co/settings/tokens

**Security Guidelines**

- Never upload your actual `.env` file.
- Never commit API keys or access tokens.
- Keep credentials in environment variables.
- Do not share private API credentials in screenshots or public documentation.
- The `.gitignore` file excludes `.env` and local virtual environments from Git tracking.

Each person running the project should create their own `.env` file using their own credentials.

---

## 🖥️ Application Modules

The Streamlit application is organized into research-oriented modules.

### 1. Research Dashboard

Provides an overview of the research workflow and relevant research statistics.

### 2. Start Drug Discovery

Allows users to initiate a drug discovery research workflow using a biomedical query.

### 3. Literature Explorer

Supports exploration of retrieved scientific publications and their available metadata.

### 4. Knowledge Graph

Visualizes biomedical entities and their identified relationships to help explore research connections.

### 5. AI Drug Reasoning

Provides AI-assisted analysis of retrieved scientific evidence and relevant biological targets.

### 6. Research Reports

Organizes research findings and outputs into a report-oriented interface.

---

## 🧠 Research Focus: Alzheimer's Disease

The current implementation focuses on Alzheimer's disease research.

The framework explores biological targets and mechanisms associated with the disease, including:

| Research Entity | Research Relevance |
|---|---|
| Amyloid Beta (Aβ) | Amyloid-related pathology |
| Tau | Tau-associated pathology |
| BACE1 | Amyloid precursor protein processing |
| APP | Amyloid precursor protein |
| GSK3B | Kinase associated with several cellular processes, including tau phosphorylation |
| Neuroinflammation | Inflammatory processes associated with disease |
| CHI3L1 | Protein investigated in neuroinflammation research |
| Dopamine | Neurotransmitter-related mechanisms |
| Noradrenaline | Neurotransmitter-related mechanisms |

These entities provide a starting point for exploring disease-related publications, biological mechanisms, and potential research directions.

The inclusion of a target does not imply that it is an established or effective therapeutic target.

---

## 📚 Evidence and Validation

A major design principle of MediGenesis AI is evidence traceability.

The system aims to connect research insights with the scientific publications from which they were derived.

Available publication information may include:

- Publication title.
- Publication year.
- Journal.
- Authors.
- PubMed ID (PMID).
- DOI.
- Source URL.
- Abstract.
- Extracted evidence sentences.

### Evidence-Grounded Reasoning

The framework uses retrieved literature as context for its RAG and reasoning components.

This approach is intended to:

1. Provide relevant scientific context.
2. Maintain links to supporting publications.
3. Improve transparency of AI-generated research insights.
4. Make manual verification easier.
5. Reduce reliance on unsupported model-generated information.

Scientific claims should always be checked against their original publications.

---

## ⚠️ Limitations

MediGenesis AI is an experimental research-support framework. It has several limitations:

1. **Literature availability:** Results depend on the availability and completeness of indexed publications and abstracts.
2. **Abstract-based evidence:** An abstract may not contain all the experimental details available in the full paper.
3. **LLM limitations:** Language models can produce inaccurate or incomplete interpretations.
4. **Evidence interpretation:** Extracted relationships require scientific interpretation and manual verification.
5. **Knowledge graph limitations:** Co-occurrence and literature-derived associations do not establish causality.
6. **Target prioritization:** Current scoring is heuristic and should not be interpreted as a validated prediction of drug efficacy.
7. **Experimental validation:** Computational research insights require independent laboratory and clinical investigation.

---

## 🚀 Future Scope

The framework can be extended in several directions:

- **Drug Repurposing:** Explore existing drugs and their potential relationships with disease-associated targets.
- **Molecular Interaction Analysis:** Integrate molecular interaction and protein-target information.
- **Advanced Knowledge Graphs:** Develop richer biomedical relationship representations with stronger evidence typing.
- **Improved Target Prioritization:** Incorporate validated biological datasets, experimental evidence, and more sophisticated ranking methods.
- **Multi-Database Integration:** Extend literature retrieval to additional scientific databases.
- **Enhanced RAG:** Improve retrieval quality, reranking, and source-level evidence attribution.
- **Research Evaluation:** Introduce systematic evaluation metrics for retrieval, extraction, and reasoning accuracy.
- **Advanced Reporting:** Generate more detailed, publication-oriented research reports.

---

## 🤝 Contributing

Contributions, suggestions, and research-oriented improvements are welcome.

To contribute:

1. Fork the repository.
2. Create a new feature branch.
3. Implement your changes.
4. Test your modifications.
5. Submit a pull request with a clear description.

Please avoid committing API credentials, private datasets, or sensitive information.

---

## ⚖️ Disclaimer

MediGenesis AI is an academic and experimental research-support project.

It is designed to assist with biomedical literature exploration, evidence organization, knowledge representation, and AI-assisted research reasoning.

It is **not** a medical diagnostic system, clinical decision-support tool, validated drug efficacy predictor, or substitute for professional scientific evaluation.

All scientific findings and potential therapeutic relationships must be independently verified using original research publications and appropriate experimental evidence.

The framework does not establish the safety, efficacy, or clinical suitability of any drug or therapeutic target.

---

## 👩‍💻 Author

**Anamika Bhatt**

B.Tech – Artificial Intelligence and Machine Learning

Interested in Artificial Intelligence, Machine Learning, Generative AI, Agentic AI, and evidence-driven research systems.

- GitHub: [@AnamikaBhatt01](https://github.com/AnamikaBhatt01)
- Project Repository: [MediGenesis AI](https://github.com/AnamikaBhatt01/MediGenesis-AI)

---

### ⭐ Support the Project

If you find MediGenesis AI interesting or useful for research and learning, consider giving the repository a star ⭐.

Your feedback, suggestions, and contributions are appreciated.

**MediGenesis AI — Connecting Biomedical Literature with Evidence-Grounded AI Reasoning.**
