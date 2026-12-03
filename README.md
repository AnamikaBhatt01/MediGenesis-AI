# 🧬 MediGenesis AI
### An Evidence-Grounded Multi-Agent Framework for Drug Discovery Knowledge Retrieval and Intelligent Reasoning

<p align="center">
  <b>Transforming Biomedical Literature into Structured, Evidence-Driven Drug Discovery Insights</b>
</p>

---

## 📌 Overview

**MediGenesis AI** is an AI-powered, multi-agent framework designed to support drug discovery research through biomedical literature retrieval, evidence extraction, knowledge graph construction, and intelligent reasoning.

The system integrates multiple specialized AI agents to retrieve scientific publications, extract relevant biomedical evidence, identify relationships between biological entities, and generate research-oriented insights.

Unlike conventional AI systems that may generate unsupported information, MediGenesis AI emphasizes evidence-grounded reasoning by connecting its outputs to retrieved scientific literature and source references.

The framework currently focuses on Alzheimer's disease-related research and associated biological targets, pathways, and mechanisms.

## 🎯 Objectives

- Retrieve relevant biomedical research publications from trusted scientific sources.
- Extract structured evidence from scientific literature.
- Build knowledge graphs representing relationships between biomedical entities.
- Enable AI-assisted reasoning over retrieved research evidence.
- Prioritize potential biological targets using evidence-based scoring.
- Improve transparency and traceability in AI-assisted drug discovery research.

## ✨ Key Features

### 1. Multi-Agent Architecture
A collection of specialized agents working together to perform different stages of the research workflow.

### 2. Biomedical Literature Retrieval
Retrieves scientific publications using the Europe PMC API.

### 3. Evidence Extraction
Extracts relevant sentences and supporting information from retrieved publications.

### 4. Knowledge Graph Construction
Creates structured graphs representing biomedical entities and their relationships.

### 5. AI-Powered Drug Reasoning
Uses retrieved research evidence to support intelligent analysis of biological targets and drug discovery-related questions.

### 6. Target Prioritization
Provides a research-oriented scoring mechanism to prioritize biological targets based on publication and evidence counts.

### 7. Evidence Validation
Checks generated findings against available research evidence to identify unsupported claims.

### 8. Interactive Research Dashboard
Provides a Streamlit-based interface for exploring research results, literature, knowledge graphs, and AI-generated insights.

## 🏗️ System Architecture

MediGenesis AI follows a modular multi-agent architecture.

**Core Agents and Components:**

| Agent / Component | Responsibility |
|---|---|
| Literature Agent | Coordinates biomedical literature retrieval |
| Query Agent | Processes research queries |
| Evidence Agent | Extracts and structures scientific evidence |
| Knowledge Graph Agent | Constructs biomedical knowledge graphs |
| Drug Reasoning Agent | Performs evidence-grounded reasoning |
| Validation Agent | Validates findings against retrieved evidence |
| Research Retriever | Retrieves relevant research information |
| Drug Discovery Reasoner | Coordinates drug discovery reasoning |
| Target Prioritizer | Scores and prioritizes biological targets |

## 🔬 Research Focus

The current research implementation explores Alzheimer's disease-related biological mechanisms and targets, including:

- Amyloid Beta (Aβ)
- Tau Protein
- BACE1
- APP
- GSK3B
- Neuroinflammation
- CHI3L1
- Dopamine
- Noradrenaline

These entities are explored through retrieved scientific publications and their associated evidence.

## 🔄 Workflow

1. **Research Query:** The user enters a biomedical research query.
2. **Literature Retrieval:** Relevant publications are retrieved from Europe PMC.
3. **Evidence Extraction:** Scientific information is extracted and organized.
4. **Knowledge Representation:** Biomedical entities and relationships are represented in a knowledge graph.
5. **AI Reasoning:** Specialized agents analyze the retrieved evidence.
6. **Validation:** Findings are checked against available supporting evidence.
7. **Research Insights:** Results are presented through an interactive dashboard.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| AI / LLM | Groq, Large Language Models |
| Multi-Agent Framework | Modular Agent-Based Architecture |
| Literature Database | Europe PMC API |
| Retrieval | Retrieval-Augmented Generation (RAG) |
| Knowledge Representation | Knowledge Graphs |
| Frontend | Streamlit |
| Visualization | Graphviz |
| Data Processing | Python |

## 📂 Project Structure

The project is organized into modular components:

```text
MediGenesis-AI/
│
├── app.py
│
├── agents/
│   ├── literature_agent.py
│   ├── query_agent.py
│   ├── evidence_agent.py
│   ├── knowledge_graph_agent.py
│   ├── drug_reasoning_agent.py
│   └── validation_agent.py
│
├── modules/
│   ├── research_retriever.py
│   ├── drug_discovery_reasoner.py
│   └── target_prioritizer.py
│
├── pages/
│   ├── 1_Research_Dashboard.py
│   ├── 2_Start_Drug_Discovery.py
│   ├── 3_Literature_Explorer.py
│   ├── 4_Drug_Reasoning.py
│   └── 5_Research_Reports.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: Adjust this illustrative structure to match the actual folders and filenames in your repository.*

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or above
- Git
- Groq API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/MediGenesis-AI.git
```

### Step 2: Navigate to the Project

```bash
cd MediGenesis-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure API Key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Ensure that API keys are never committed to GitHub.

### Step 6: Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

## 📊 Research Capabilities

The framework combines:

- Biomedical literature retrieval.
- Retrieval-Augmented Generation (RAG).
- Evidence extraction and validation.
- Biomedical knowledge graph construction.
- Multi-agent reasoning.
- Biological target prioritization.

The goal is to provide researchers with a structured environment for exploring scientific evidence and generating research-oriented insights.

## 🚀 Future Scope

- Integration of additional biomedical databases.
- Advanced drug repurposing analysis.
- Drug-target interaction prediction.
- Molecular property analysis.
- Integration of protein structure and molecular docking tools.
- Improved knowledge graph reasoning.
- Advanced evidence ranking and confidence estimation.
- Expansion to additional diseases and therapeutic research areas.

## ⚠️ Limitations and Disclaimer

MediGenesis AI is an AI-assisted research framework and not a clinically validated drug discovery system.

Its outputs depend on the availability, quality, and relevance of retrieved scientific literature and the reliability of the underlying models.

Target prioritization scores are research heuristics, not experimentally validated measures of drug efficacy.

The platform does not establish clinical effectiveness, prove causal biological relationships, or replace experimental validation and expert scientific review.

## 👩‍💻 Author

**Anamika Bhatt**

B.Tech – Artificial Intelligence and Machine Learning

Project: MediGenesis AI

GitHub: [AnamikaBhatt01](https://github.com/AnamikaBhatt01)

## 📜 License

This project is intended for academic and research purposes. A formal open-source license can be added to the repository separately.

---

<p align="center">
  <b>MediGenesis AI — Bridging Biomedical Literature and Intelligent Drug Discovery Research.</b>
</p>
