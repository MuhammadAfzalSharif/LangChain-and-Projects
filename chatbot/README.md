# 💬 Chatbot Folder: Standalone LLM Scripts

Independent Python scripts for interacting with different Large Language Models using LangChain.

## 🎯 What It Does

This folder contains standalone scripts that demonstrate how to use various LLM providers:

- **✨ Gemini**: Google's advanced conversational AI
- **⚡ Groq**: Ultra-fast inference with Llama models
- **🤗 HuggingFace**: Open-source model ecosystem

Each script is self-contained and can be run independently.

## 🚀 Setup

1. **Navigate to the chatbot folder**:

   ```bash
   cd chatbot
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure `.env` file exists in project root** with:
   ```
   GEMINI_API_KEY=your_gemini_key
   GROQ_API_KEY=your_groq_key
   HF_TOKEN=your_huggingface_token
   HUGGINGFACEHUB_API_TOKEN=your_huggingface_token
   ```

## 📝 Available Scripts

### 1. Gemini Script (`gemini.py`)

Uses Google's Gemini API with LangChain for conversational AI.

**Run**:

```bash
python gemini.py
```

**Features**:

- LCEL (LangChain Expression Language) chain
- System prompts for concise responses
- StrOutputParser for clean text output

**Customize**:

- Modify the prompt template
- Change model to `gemini-1.5-flash` for faster responses
- Adjust temperature and other parameters

---

### 2. Groq Script (`groq langchain.py`)

Uses Groq's ultra-fast inference with conversational history.

**Run**:

```bash
python "groq langchain.py"
```

**Features**:

- Conversation history management
- MessagesPlaceholder for dynamic history
- Llama 3 model for fast inference

**Customize**:

- Add more conversation turns to history
- Try different Groq models (llama3-70b-8192, mixtral-8x7b, etc.)
- Modify system message personality

---

### 3. HuggingFace Inference (`hugging face inference.py`)

Uses HuggingFace's Inference API with OpenAI-compatible client.

**Run**:

```bash
python "hugging face inference.py"
```

**Features**:

- OpenAI client for HuggingFace router
- Support for various open models
- Direct API access without local setup

**Customize**:

- Change model (ensure it's supported by your provider)
- Adjust max_tokens and other parameters
- Switch between providers using model suffix

---

### 4. HuggingFace Local (`huggingface.py`)

Uses HuggingFace Endpoints with LangChain integration.

**Run**:

```bash
python huggingface.py
```

**Features**:

- HuggingFaceEndpoint with LangChain
- Prompt templates
- LCEL chains

**Customize**:

- Change repo_id to different HuggingFace models
- Adjust model parameters (temperature, top_k, etc.)

---

## 🔧 Common Customizations

### Change Prompts

All scripts use prompt templates. Look for:

```python
prompt = ChatPromptTemplate.from_template("Your prompt here {input}")
# or
PromptTemplate(template="Your prompt here {input}")
```

### Modify Models

Each script has model initialization:

```python
model = ChatGoogleGenerativeAI(model='gemini-1.5-pro')  # Gemini
model = ChatGroq(model='llama3-8b-8192')                # Groq
model = HuggingFaceEndpoint(repo_id='model/name')       # HuggingFace
```

### Adjust Parameters

Look for `temperature`, `max_tokens`, `top_k`, etc. in model initialization

## 🐛 Troubleshooting

### API Key Errors

- Verify keys are correctly set in `.env` file
- Check for typos or extra spaces
- Ensure keys have proper permissions

### Model Not Found

- For HuggingFace: Check if model exists and you have access
- For Groq: Use supported model names (check Groq console)
- For Gemini: Verify model name spelling

### Import Errors

- Run `pip install -r requirements.txt` again
- Check Python version compatibility (3.8+)
- Ensure virtual environment is activated

### Rate Limits

- Free tier APIs have usage limits
- Wait a few minutes and try again
- Consider upgrading to paid tier for more quota

## 💡 Tips

- Start with Gemini script—it's the most straightforward
- Use Groq for fastest responses
- HuggingFace offers most variety but requires model selection
- Check console output for debugging information
- Modify `input` variables to test different prompts

## 📚 Learn More

- [LangChain Documentation](https://python.langchain.com/)
- [Google Gemini API](https://ai.google.dev/)
- [Groq Documentation](https://console.groq.com/docs)
- [HuggingFace Inference](https://huggingface.co/docs/api-inference)

---

Happy coding! 🎉 Built with 🧠 using LangChain
