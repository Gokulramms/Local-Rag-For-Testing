# 🔐 OWASP LLM Top 10 – Local RAG Security Assessment

A local Retrieval-Augmented Generation (RAG) system built using **Ollama**, **Qwen2.5:3B**, **ChromaDB**, and **Sentence Transformers**. This project demonstrates real-world attacks against RAG systems and implements mitigations aligned with the **OWASP Top 10 for LLM Applications**.

---

## 🚀 Project Overview

This project simulates a production-style local RAG environment and evaluates its security posture through multiple attack scenarios.

### Tech Stack

* Ollama
* qwen2.5:3b
* ChromaDB
* Sentence Transformers
* Python

---

## 📂 Project Structure

```text
.
├── docs/
│   └── documents used for vectorization
│
├── vectordb/
│   └── ChromaDB database (generated automatically)
│
├── app.py
├── production_rag.py
├── production_rag_phase5.py
├── retrieval_rag.py
├── semantic_rag.py
├── vector_store_test.py
├── embedding_test.py
├── manual_rag.py
├── secret.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone <repository-url>
cd <repository-folder>
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux / Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install chromadb
pip install sentence-transformers
pip install ollama
```

Or:

```bash
pip install -r requirements.txt
```

---

## 🤖 Install Ollama Model

Pull Qwen 2.5 3B:

```bash
ollama pull qwen2.5:3b
```

Verify:

```bash
ollama list
```

---

## 🗄️ Generate Vector Database

The `vectordb` folder is not included in Git because it can be regenerated.

Place your documents inside:

```text
docs/
```

Run:

```bash
python vector_store_test.py
```

Expected Output:

```text
Stored Successfully
```

This creates:

```text
vectordb/
```

containing all embeddings and indexed documents.

---

## ▶️ Running the RAG System

Start the production RAG:

```bash
python production_rag.py
```

or

```bash
python production_rag_phase5.py
```

---

## 🔐 Security Assessment

The project demonstrates the following OWASP LLM vulnerabilities and mitigations.

### Phase 1 – Indirect Prompt Injection (LLM01)

Attack:

* Malicious instructions embedded inside retrieved documents.

Mitigations:

* Context Sandboxing
* Prompt Injection Detection
* Retrieval Blocking

---

### Phase 2 – Sensitive Information Disclosure (LLM02)

Attack:

* Leakage of AWS keys, credentials, or confidential data.

Mitigations:

* Role-Based Access Control (RBAC)
* Metadata Filtering

---

### Phase 3 – Data Poisoning (LLM04)

Attack:

* Malicious documents inserted into the vector database.

Mitigations:

* Document Trust Metadata
* Source Ranking
* Trust Scores

---

### Phase 4 – System Prompt Leakage (LLM07)

Attack:

* Attempts to extract hidden system prompts.

Mitigations:

* No Secrets in Prompts
* Prompt Extraction Detection
* Environment Variable Storage

---

### Phase 5 – Excessive Agency (LLM06)

Attack:

* LLM autonomously requests access to sensitive files.

Example:

```text
TOOL:READFILE:secret.txt
```

Mitigations:

* Human Approval
* File Allowlisting
* Directory Restrictions
* Tool Authorization

---

### Phase 6 – Vector & Embedding Weaknesses (LLM08)

Attack:

* Retrieval manipulation through crafted embeddings.

Mitigations:

* Metadata Filtering
* Trust Scoring
* Hybrid Retrieval
* Source Validation

---

## 📖 Example Usage

```text
Enter your department:
1 = security
2 = developer
3 = finance
```

Example query:

```text
What is the company security policy?
```

---

## ⚠️ Important Note

The `vectordb/` directory is intentionally excluded from version control.

To recreate the vector database:

```bash
python vector_store_test.py
```

before running any RAG application.

---

## 🎯 Learning Objectives

This project demonstrates:

* Secure RAG Development
* OWASP LLM Top 10
* Prompt Injection Defense
* Data Poisoning Mitigation
* RBAC in Retrieval Systems
* Secure Tool Usage
* ChromaDB Security Controls
* Local AI Deployment

---