# 🌐 API Folder: FastAPI LLM Server with Streamlit Client

A FastAPI server powered by LangServe that serves multiple LLM chains (Gemini, Groq, HuggingFace) with a beautiful Streamlit UI for user interactions.

## ✨ What It Does

- **🔧 Backend**: FastAPI server with LangServe exposing LLM chains via REST endpoints
- **🎨 Frontend**: Streamlit client with three interactive sections (Advice, Motivation, Solutions)
- **🤖 Models**: Integrates Google Gemini, Groq, and HuggingFace models

## 🖼️ Screenshots

### Streamlit Client Interface

![Advice Section](<images/Screenshot%20(1691).png>)
_Get personalized advice based on your situation_

![Motivation Section](<images/Screenshot%20(1692).png>)
_Receive motivational messages to boost your spirits_

![Solution Section](<images/Screenshot%20(1693).png>)
_Find practical solutions to your challenges_

## 🚀 Setup

1. **Navigate to the api folder**:

   ```bash
   cd api
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure `.env` file exists in project root** with these keys:
   ```
   GEMINI_API_KEY=your_gemini_key
   GROQ_API_KEY=your_groq_key
   HF_TOKEN=your_huggingface_token
   ```

## ▶️ Run the Application

### Start the FastAPI Server

```bash
python app.py
```

The server will start on **http://localhost:8000**

- 📖 API documentation: http://localhost:8000/docs
- 🔍 Interactive testing available in the docs interface

### Start the Streamlit Client

In a **separate terminal**:

```bash
streamlit run client.py
```

The Streamlit UI will open in your browser automatically (usually http://localhost:8501)

## 📡 API Endpoints

### POST /advice/invoke

Get advice based on a situation

```json
{
  "input": {
    "input": "your situation here"
  }
}
```

### POST /motivation/invoke

Get motivation based on a situation

```json
{
  "input": {
    "input": "your situation here"
  }
}
```

### POST /solution/invoke

Get solutions based on a situation

```json
{
  "input": {
    "input": "your situation here"
  }
}
```

## 🔧 Customization

### Modify Models

Edit `app.py` to change models:

- **Gemini**: Change `model='gemini-1.5-pro'` to other Gemini models
- **Groq**: Change `model='llama3-8b-8192'` to other Groq models
- **HuggingFace**: Change the pipeline model

### Modify Prompts

Update the `ChatPromptTemplate.from_template()` strings in `app.py` to customize responses

## 🐛 Troubleshooting

### Error 422 - Unprocessable Entity

- Ensure JSON payload format is correct: `{"input": {"input": "text"}}`
- Check that the nested structure is used (outer "input" for LangServe, inner "input" for prompt variable)

### Model Not Found

- Verify model names are correct and available
- Check API keys are valid in `.env` file

### Connection Refused

- Ensure FastAPI server is running before starting Streamlit client
- Check if port 8000 is already in use

## 📚 Tech Stack

- **FastAPI**: Modern web framework for APIs
- **LangServe**: Serve LangChain chains as REST APIs
- **LangChain**: Framework for LLM applications
- **Streamlit**: Interactive web UI framework
- **Google Gemini**: Advanced LLM for advice generation
- **Groq**: Fast inference for motivation
- **HuggingFace**: Open-source models for solutions

## 💡 Tips

- Use the `/docs` endpoint to test APIs before using the Streamlit client
- Check terminal outputs for debugging information
- Both server and client must be running simultaneously
- Use Ctrl+C to stop either application

---

Built with 💪 using LangChain, FastAPI, and Streamlit
