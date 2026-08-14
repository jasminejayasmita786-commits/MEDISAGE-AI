<p align="center">
     <img width="2400" height="640" alt="image" src="https://github.com/user-attachments/assets/581a1452-80c4-40a9-a8e1-548e625c5536" />
</p>
# 🩺 MediSage — RAG-Based Medical Q&A Assistant

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.x-black?logo=flask)
![LangChain](https://img.shields.io/badge/LangChain-0.3-1C3C3C?logo=chainlink)
![FAISS](https://img.shields.io/badge/FAISS-vector%20search-orange)
![Groq](https://img.shields.io/badge/Groq-Llama%203.1-purple)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

A retrieval-augmented chatbot that answers medical questions using only the
content of a real reference document — not the model's general training
data — so every answer stays traceable back to a source instead of a
hallucination.

---

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Data Source](#data-source)
- [Folder Structure](#folder-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Workflow](#workflow)
- [Retrieval Pipeline](#retrieval-pipeline)
- [Testing](#testing)
- [Screenshots](#screenshots)
- [Deploying](#deploying)
- [Future Scope](#future-scope)
- [Known Limitations](#known-limitations)
- [Contribution Guide](#contribution-guide)
- [Author](#author)
- [License](#license)

---

## Overview

MediSage was built as a portfolio-ready RAG (retrieval-augmented
generation) application. It demonstrates the full pipeline behind a
grounded AI assistant — document ingestion, chunking, embedding, vector
search, and generation — behind a calm, low-clutter Flask web app.

**Objectives**
1. Answer free-text medical questions using only a fixed, chosen reference document.
2. Keep every answer short (2–3 lines) and readable at a glance.
3. Present it in an interface that stays usable and non-overwhelming even for someone anxious or unwell.

## Features

- 💬 **Grounded Q&A** — ask a medical question, get a short answer sourced from the loaded document, not the model's general knowledge.
- 🕘 **Chat History** — every question and answer is saved locally (SQLite) and shown in the sidebar.
- 🎨 **Calm, low-stimulation UI** — soft animated depth field, subtle 3D tilt on the chat panel, and a **Calm mode** toggle that kills all motion instantly (also respects OS-level reduced-motion).
- 🧹 **One-click clear chat**.
- 🪵 **Structured logging** — every pipeline step (PDF load, chunking, embedding, vector store, LLM call) logs to a daily file for debugging.

## Tech Stack

| Layer | Technology |
|---|---|
| LLM | Groq (Llama 3.1 8B Instant) via `langchain-groq` |
| Orchestration | LangChain (`RetrievalQA` chain) |
| Embeddings | HuggingFace `sentence-transformers/all-MiniLM-L6-v2` |
| Vector store | FAISS |
| Backend | Flask |
| Frontend | HTML5, CSS3 (3D transforms), vanilla JavaScript |
| Persistence | SQLite (chat history) |
| PDF parsing | `pypdf` via LangChain's `PyPDFLoader` |

## Data Source

By default, MediSage is loaded with **The Gale Encyclopedia of Medicine**
(759 pages) — a general medical reference covering conditions, symptoms,
and treatments in plain language.

The PDF lives in `data/` and is **not required to match this one exactly**
— drop in any medical PDF(s) you have rights to use, and rebuild the
vector store (see [Installation](#installation), step 5). The app answers
only from whatever is in `data/` at build time.

## Folder Structure

```
MediSage/
├── app/
│   ├── application.py         # Flask entry point
│   ├── common/                # logger + custom exception handling
│   │   ├── logger.py
│   │   └── custom_exception.py
│   ├── components/
│   │   ├── pdf_load.py         # loads + chunks the PDF(s)
│   │   ├── embeddings.py       # HuggingFace embedding model
│   │   ├── vector_store.py     # FAISS build/load
│   │   ├── llm.py               # Groq LLM loader
│   │   ├── retriever.py         # builds the RetrievalQA chain
│   │   ├── history.py           # SQLite chat history
│   │   └── data_loader.py       # one-shot script: PDF → vector store
│   ├── config/
│   │   └── config.py            # paths, chunk size, API key
│   └── templates/
│       └── index.html           # the UI
├── data/                        # put your source PDF(s) here
├── vectorstore/                  # generated FAISS index (gitignored)
├── logs_data/                     # daily log files (gitignored)
├── assets/
│   └── banner.svg
├── requirements.txt
├── Dockerfile
├── setup.py
├── .gitignore
└── LICENSE
```

## Installation

```bash
# 1. Clone and enter the project
git clone https://github.com/your-username/MediSage.git
cd MediSage

# 2. Create & activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your Groq API key — create a .env file in the project root:
#    GROQ_API_KEY=your_key_here
#    (free key at console.groq.com)

# 5. Add your source PDF(s) to data/, then build the vector store
python -m app.components.data_loader

# 6. Launch the web app
python -m app.application
```

Then open **http://localhost:5000** in your browser.

> Always run with `python -m app.application` (module mode) — never
> `python app/application.py` or anything with a literal `run` in the
> command. Module mode is what lets `app.components.*` imports resolve.

> The app also runs with no vector store built yet — it will simply show
> a clear inline error ("QA chain couldn't be created") instead of
> crashing, until step 5 has been run successfully.

## Usage

- **Ask a question** — type something like *"what are the symptoms of anemia"* and click Send.
- **Review history** — every question you've asked this session sits in the left sidebar.
- **Calm mode** — flip the switch in the sidebar to stop all background and hover motion instantly.
- **Clear chat** — wipes the saved history and starts fresh.

## Workflow

```mermaid
flowchart LR
    A[PDF in data/] --> B[pdf_load.py: load + chunk]
    B --> C[embeddings.py: HuggingFace embeddings]
    C --> D[vector_store.py: build FAISS index]
    D --> E[vectorstore/db_faiss]
    E --> F[retriever.py: RetrievalQA chain]
    F --> G[llm.py: Groq Llama 3.1]
    G --> H[application.py: Flask /]
    H --> I[User browser]
    I -- question --> H
```

## Retrieval Pipeline

```
PDF(s) → RecursiveCharacterTextSplitter(chunk_size=500, overlap=50)
       → MiniLM-L6-v2 embeddings → FAISS index (top-1 retrieval)
       → stuffed into a fixed prompt template
       → Groq Llama 3.1 8B Instant (temperature 0.8, max_tokens 250)
       → 2-3 line answer
```

The prompt explicitly restricts the model to the retrieved context only,
which is what keeps answers grounded instead of generic.

## Testing

No automated test suite yet. Manual testing covers:
- Empty vector store (shows inline error, doesn't crash)
- Missing `GROQ_API_KEY` (shows inline error, doesn't crash)
- Long questions, repeated questions, clearing history mid-session

Adding `pytest` coverage for `pdf_load.py` chunking edge cases and the
Flask routes is on the [Future Scope](#future-scope) list.

## Screenshots
<img width="960" height="540" alt="MEDIFORGE-HOME" src="https://github.com/user-attachments/assets/b0241678-13eb-4d21-b1a9-062cb5c55f52" />
<img width="960" height="540" alt="MEDIFORGE-CHAT" src="https://github.com/user-attachments/assets/ae806c9e-fd01-45b9-b2a8-3088b6644b64" />

## Deploying

The blocker for most free hosts is size: `sentence-transformers` +
`torch` + `faiss` is a heavy install. Pick a host that doesn't choke on
that — the included `Dockerfile` works for all three below.

**Hugging Face Spaces (recommended)** — new Space → Docker SDK → push
this repo as the Space's git remote → add `GROQ_API_KEY` under Settings →
Repository secrets. Generous free CPU, built for exactly this weight
class of app.

**Render** — new Web Service → connect repo → environment: Docker → add
`GROQ_API_KEY`. Free tier spins down when idle and has limited RAM, so
treat it as an occasional-demo tier, not steady traffic.

**Railway / Fly.io** — same Dockerfile, usage-based free credit instead
of a permanent free tier.

Before going public: confirm `.env` and `vectorstore/` are gitignored,
and that the in-app disclaimer stays visible on the deployed version.

## Future Scope

- Swap the fixed top-1 retrieval for a re-ranked top-k for better answer coverage.
- Add `pytest` coverage for the pipeline and Flask routes.
- Support multiple source documents with per-document citations in the answer.
- Deploy a persistent hosted version instead of local-only.
- Add streaming token-by-token responses instead of waiting for the full answer.

## Known Limitations

- Answers are only as good as the loaded PDF — a general encyclopedia
  gives general answers, not clinical-grade specificity.
- `k=1` retrieval means only the single most relevant chunk is used per
  question, which can miss context split across two chunks.
- Chat history is per-machine SQLite, not multi-user — fine for a
  portfolio/demo, not production.
- This is not a diagnostic tool and does not replace a licensed medical
  professional.

## Contribution Guide

1. Fork the repo
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit with a clear message: `git commit -m "Add: short description"`
4. Push and open a Pull Request

## Author

**Jasmine Jayasmita (Jasss)** — B.Tech student, ITER, SOA University

## License

Released under the [MIT License](LICENSE).

## License

MIT — see `LICENSE`.
