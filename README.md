<div align="center">

<img src="./assests/banner (1).svg" alt="AI Legal Assistant: Multi-Agent RAG System" width="100%"/>

# ⚖️ AI Legal Assistant

**Describe a legal problem in plain English. Four AI agents classify it, find the matching IPC sections, dig up precedent cases and draft a formal document, passing work along like a relay race.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CrewAI](https://img.shields.io/badge/CrewAI-multi--agent-FF5A50?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-gpt--oss--120b-F55036?style=for-the-badge)
![ChromaDB](https://img.shields.io/badge/ChromaDB-RAG-5B8DEF?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

[**🚀 Live Demo**](https://ai-legal-assistantmulti-agent-rag-system-c5doqrxryprtuujlq5fyz.streamlit.app/) · [Quick start](#-quick-start) · [How it works](#-the-big-picture) · [The crew](#-meet-the-crew) · [Deploy](#-deploy) · [Safety](#-safety-notes)

</div>

> ⚠️ **Disclaimer:** This project is for educational and research purposes only. It is **not** legal advice and not a substitute for a qualified lawyer. LLM outputs can be inaccurate or incomplete, so always verify with a legal professional.

---

## 🌊 The big picture

You give the crew a story. Each agent does one job and hands its result to the next, so every step builds on what came before.

```mermaid
flowchart TD
    Q["🗣️ Your problem in plain English"] --> A
    A["🧾 Case Intake Agent<br/>structured JSON: case type, domain, summary, entities, jurisdiction"] --> B
    B["📚 IPC Section Agent<br/>top-3 sections from Chroma + HuggingFace embeddings"] --> C
    C["🔎 Legal Precedent Agent<br/>Tavily search restricted to Indian Kanoon"] --> D
    D["✍️ Legal Drafter Agent<br/>FIR / complaint / legal notice"] --> OUT["📄 Formal legal document"]
```

---

## ✨ Features

| | Feature | Details |
|---|---|---|
| 🤝 | **Multi-agent workflow** | Four sequential agents, each with a focused role and shared context |
| 📚 | **RAG over the IPC** | 575 IPC sections stored in Chroma with section and chapter metadata |
| 🌐 | **Live precedent search** | Tavily search restricted to trusted Indian legal sources (Indian Kanoon) |
| 📝 | **Document drafting** | Formal complaint or notice with facts, sections and requested action |
| 🖥️ | **Two interfaces** | Streamlit web app and a simple CLI script |
| ⚡ | **Fast inference** | `groq/openai/gpt-oss-120b` served through Groq |

---

## 🧭 Meet the crew

| # | Agent | Job | Tool | Temp |
|---|---|---|---|---|
| 1 | 🧾 **Case Intake Agent** | Classifies the issue into structured JSON | none | 0 |
| 2 | 📚 **IPC Section Agent** | Retrieves the 3 most relevant IPC sections | `search_ipc_sections` (Chroma) | 0.3 |
| 3 | 🔎 **Legal Precedent Agent** | Finds and summarises precedent cases | `search_legal_precedents` (Tavily) | 0 |
| 4 | ✍️ **Legal Drafter Agent** | Drafts the final document from all earlier outputs | none | 0.4 |

All agents use `groq/openai/gpt-oss-120b`. Low temperatures keep the factual steps stable, and the drafter gets a little more freedom for wording.

---

## 💡 Example

**Input**

> A man broke into my house at night while my family was sleeping. He stole jewelry and cash from our bedroom. When I confronted him, he threatened me with a knife and ran away. We reported it to the police, but I'm not sure which legal charges should be filed under IPC.

**What comes back**

- 🧾 Case classification: criminal law (house-breaking, theft, criminal intimidation)
- 📚 Top 3 relevant IPC sections with chapter and text
- 🔎 Summary of related precedents from Indian Kanoon
- 📄 A formal complaint draft with parties, facts, applicable sections and the action requested

More examples live in [`sample_inputs.txt`](./sample_inputs.txt).

---

## 🚀 Quick start

### Prerequisites

- Python 3.10+
- A free [Groq API key](https://console.groq.com/keys)
- A [Tavily API key](https://tavily.com/)

### 1. Clone and install

```bash
git clone https://github.com/RitikaKalia9/AI-Legal-Assistant_Multi-Agent-RAG-System.git
cd AI-Legal-Assistant_Multi-Agent-RAG-System

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

python -m pip install -r requirements.txt
```

### 2. Add your keys

Copy `env_template.txt` to `.env` and fill it in (never commit `.env`):

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
IPC_JSON_PATH=./ipc.json
PERSIST_DIRECTORY_PATH=./chroma_vectordb
IPC_COLLECTION_NAME=ipc_collection
```

| Variable | What it does |
|---|---|
| `GROQ_API_KEY` | LLM inference via Groq |
| `TAVILY_API_KEY` | Precedent web search |
| `IPC_JSON_PATH` | Path to the IPC JSON dataset |
| `PERSIST_DIRECTORY_PATH` | Where the Chroma DB is stored |
| `IPC_COLLECTION_NAME` | Chroma collection name |

### 3. Build the vector database (one time)

```bash
python ipc_vectordb_builder.py
python query_vectordb.py        # optional: check that retrieval works
```

> `query_vectordb.py` reads `PERSIST_DIRECTORY_NAME` (a folder name) and uses the hard-coded collection `ipc_collection`. Add `PERSIST_DIRECTORY_NAME=chroma_vectordb` to `.env` or edit the script to use `PERSIST_DIRECTORY_PATH`.

### 4. Run it

```bash
python -m streamlit run app.py     # web app
python main.py                     # command line (edit user_input in main.py)
```

> If `pip.exe` or `streamlit.exe` is blocked on Windows, always call them through `python -m`.

---

## 📁 Project structure

```
AI-Legal-Assistant_Multi-Agent-RAG-System/
├── assets/
│   └── banner.svg
├── app.py                      # Streamlit web UI
├── main.py                     # CLI entry point (runs a sample case)
├── crew.py                     # Crew definition (agents + tasks)
├── ipc_vectordb_builder.py     # Builds the Chroma DB from ipc.json
├── query_vectordb.py           # Quick retrieval test
├── ipc.json                    # IPC dataset (chapter, section, title, description)
├── sample_inputs.txt           # Example queries
├── env_template.txt            # Template for environment variables
├── requirements.txt
├── agents/
│   ├── case_intake_agent.py
│   ├── ipc_section_agent.py
│   ├── legal_precedent_agent.py
│   └── legal_drafter_agent.py
├── tasks/
│   ├── case_intake_task.py
│   ├── ipc_section_task.py
│   ├── legal_precedent_task.py
│   └── legal_drafter_task.py
└── tools/
    ├── ipc_sections_search_tool.py
    └── legal_precedent_search_tool.py
```

---

## ☁️ Deploy

1. Push the repo to GitHub and sign in at [share.streamlit.io](https://share.streamlit.io).
2. Click **Create app**, pick the repo and branch `main`, and set **Main file path** to `app.py`.
3. In **Advanced settings** choose Python 3.12 and add secrets:
   ```toml
   GROQ_API_KEY = "your_groq_key"
   TAVILY_API_KEY = "your_tavily_key"
   ```
4. Click **Deploy**. Later pushes redeploy automatically.

**Heads up**

- Keys in Secrets are shared by every visitor and use your Groq and Tavily quota. For public apps, let visitors paste their own keys.
- Build the Chroma DB at startup or commit the persisted folder, since the cloud filesystem is not permanent.
- CrewAI plus embeddings is heavy. If the free tier runs out of memory, try Hugging Face Spaces (Docker) or Render.

---

## 🛡️ Safety notes

- Output is a **draft for learning**, never a filed document or legal advice.
- Check every section number and case citation against official sources before relying on it.
- Never paste real personal data, passwords or API keys into your queries.
- Precedent results come from live web search and may be incomplete or off-topic.

---

## ⚠️ Known limitations

- **IPC is outdated for new cases.** The Indian Penal Code was replaced by the Bharatiya Nyaya Sanhita (BNS) for offences on or after 1 July 2024. This project covers the IPC only, so use it for learning or older cases.
- Only a single run at a time per server is recommended on the free tier.
- Groq and Tavily free-tier rate limits apply.
- Civil law and non-IPC statutes are not covered yet.
- Retrieval accuracy has not been formally evaluated.

---

## 🧰 Tech stack

Python · CrewAI · LiteLLM · Groq (`gpt-oss-120b`) · ChromaDB · LangChain · HuggingFace sentence-transformers · Tavily · Streamlit

---

## 🛣️ Roadmap

- [ ] Add BNS / BNSS / CrPC datasets
- [ ] Cache the vector store and embeddings
- [ ] Show each agent's intermediate output in the Streamlit UI
- [ ] Export the drafted document to PDF / DOCX
- [ ] Add more trusted legal sources and civil-law coverage
- [ ] Add evaluation tests for retrieval accuracy

---

## 🤝 Contributing

Issues and pull requests are welcome. Please open an issue first to discuss major changes.

<div align="center">

Built to learn how agents reason, hand off work and stay accountable. ✨

</div>
