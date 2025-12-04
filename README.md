# 🚀 LangChain Multi-Tool Project

A modular LangChain project featuring separate tools for API serving, chatbot interactions, and future RAG implementations.

## 📋 Overview

- **🌐 api/**: FastAPI server with LangServe for LLM access (Gemini, Groq, HuggingFace) + Streamlit client for advice/motivation/solutions
- **💬 chatbot/**: Standalone scripts for different LLMs (Gemini, Groq, HuggingFace)
- **📚 rag/**: Retrieval-Augmented Generation tools (coming soon)

## ⚡ Quick Start

1. **Clone the repo**:

   ```bash
   git clone <your-repo-url>
   cd langchain
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Setup environment variables**:

   - Copy `.env.example` to `.env`
   - Add your API keys (GROQ_API_KEY, GEMINI_API_KEY, HF_TOKEN)

4. **Navigate to a folder** and follow its README:
   ```bash
   cd api  # or chatbot
   ```

## 🛠️ Requirements

- Python 3.8+
- API keys for LLMs (see `.env.example`)
- Virtual environment (recommended)

## 📁 Project Structure

```
langchain/
├── .gitignore           # Excludes sensitive files
├── .env.example         # Template for API keys
├── requirements.txt     # Shared dependencies
├── api/                 # FastAPI + Streamlit app
│   ├── README.md
│   ├── requirements.txt
│   ├── app.py
│   ├── client.py
│   └── images/          # Screenshots
├── chatbot/             # Standalone LLM scripts
│   ├── README.md
│   ├── requirements.txt
│   └── *.py scripts
└── rag/                 # Future RAG tools
```

## 🤝 Contributing

Each folder is independent—see its README for specific details. Pull requests welcome!

## 📝 License

MIT License (or your preferred license)

---

Made with ❤️ using LangChain and FastAPI
