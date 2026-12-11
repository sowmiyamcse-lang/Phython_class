# AI & LLM Training Exercises

This repository contains the completed exercises and outputs for **Day 01** (Environment Setup, Groq API, and Local Ollama), **Day 02** (Support-Ticket Classifier Evaluation), **Day 03** (Retrieval-Augmented Generation), and **Day 04** (Tool Calling & Model Context Protocol).

---

## Folder Structure

```text
├── Day-01/
│   ├── groq/
│   │   ├── 1_groq_demo.py
│   │   ├── 1_output.txt
│   │   ├── 2_groq_message_response.py
│   │   ├── 2_output.txt
│   │   ├── 3_groq_chat.py
│   │   ├── 3_output.txt
│   │   ├── request_api.py
│   │   └── 4_output.txt
│   ├── ollama/
│   │   ├── commands.txt
│   │   └── ollama_windows_powershell_guide.md
│   └── venv_setup.txt
│
├── Day-02/
│   ├── tickets.json
│   ├── compare.py
│   ├── compare_output.txt
│   ├── json_test.py
│   ├── jsonTest_output.txt
│   └── submission.txt
│
├── Day-03/
│   └── RAG.ipynb
│
└── Day-04/
    └── mcp.ipynb
```

---

## Day-01: Environment Setup, Groq & Ollama

### 1. Virtual Environment Setup (Windows PowerShell)
Created an isolated Python virtual environment and installed `llm`, `llm-groq`, and `requests` (see `Day-01/venv_setup.txt`).

### 2. Groq API Exercises (`Day-01/groq/`)
- `1_groq_demo.py` → `1_output.txt`: Basic single-prompt API call using `llm`.
- `2_groq_message_response.py` → `2_output.txt`: Stateless API calls using a `system` prompt (`tutor_rule`).
- `3_groq_chat.py` → `3_output.txt`: Stateful multi-turn conversation using `model.conversation()`.
- `request_api.py` → `4_output.txt`: Direct HTTP `POST` request to Groq's `/openai/v1/chat/completions` endpoint using `requests`.

### 3. Local Ollama (`Day-01/ollama/`)
Setup guide (`ollama_windows_powershell_guide.md`) and PowerShell commands (`commands.txt`) for running `llama3.2` locally via CLI and REST API (`http://localhost:11434/api/chat`).

---

## Day-02: Support-Ticket Classifier Assignment
1. **Test Dataset (`tickets.json`)**: 5 fictional customer support tickets labeled across `Billing`, `Technical`, and `Account`.
2. **Zero-Shot vs. Few-Shot (`compare.py` → `compare_output.txt`)**: Evaluated both prompting strategies with `temperature=0` (Zero-Shot: `5/5`, Few-Shot: `5/5`).
3. **JSON Template Test (`json_test.py` → `jsonTest_output.txt`)**: Enforced strict `{"category": "<label>"}` JSON output (`5/5` valid JSON).
4. **Final Submission (`submission.txt`)**: Summary of prompts, routing scores, JSON validity score, and observed limitation.

---

## Day-03: Retrieval-Augmented Generation (`Day-03/RAG.ipynb`)
Explores No-RAG baseline, naive vs. section-level chunking (`POL-01`–`POL-05`), keyword overlap vs. MiniLM vector search (`sentence-transformers/all-MiniLM-L6-v2`), grounded prompting with policy citations, `TOP_K` comparisons, and context-size experiments using `Qwen/Qwen2.5-3B-Instruct` (GPU) / `Qwen/Qwen2.5-1.5B-Instruct` (CPU).

---

## Day-04: Tool Calling & Model Context Protocol (`Day-04/mcp.ipynb`)
Builds an `AcmeCloud` customer-support assistant using direct function calling, a standalone `MCPServer` (`acme_server.py`) over `stdio`, resource/prompt discovery, host-side `READ_ONLY` authorization enforcement, and dynamic `get_account_status` tool registration.
