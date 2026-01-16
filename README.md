# 🌏 ASEAN Translation API

> **Break language barriers across Southeast Asia** — Translate text into 8 ASEAN languages instantly using OpenAI GPT-4o

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat&logo=openai)](https://openai.com/)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python)](https://www.python.org/)

A powerful, production-ready translation API that leverages OpenAI GPT-4o to translate text into all 8 ASEAN languages in a single API call. Built with FastAPI for blazing-fast performance and includes a beautiful Streamlit UI for easy testing.

## ✨ Features

- 🚀 **One API call, 8 languages** — Get translations for all ASEAN languages simultaneously
- 🎯 **High-quality translations** — Powered by OpenAI GPT-4o for accurate, context-aware translations
- 🔥 **Fast & scalable** — Built on FastAPI with async support
- 🎨 **Beautiful UI** — Interactive Streamlit interface for testing
- 📊 **Observability** — Integrated with LangSmith for monitoring and evaluation
- 📚 **Auto-generated docs** — Swagger UI and ReDoc included

## 🗺️ Supported Languages

| Language | Code |
|----------|------|
| 🇮🇩 Indonesian | `indonesian` |
| 🇲🇾 Malay | `malay` |
| 🇹🇭 Thai | `thai` |
| 🇻🇳 Vietnamese | `vietnamese` |
| 🇵🇭 Filipino | `filipino` |
| 🇲🇲 Burmese | `burmese` |
| 🇰🇭 Khmer | `khmer` |
| 🇱🇦 Lao | `lao` |

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- OpenAI API key

### Installation

1. **Clone and install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure your environment:**
   
   Copy the sample environment file and fill in your credentials:
   ```bash
   cp env.example .env
   ```
   
   Then edit `.env` with your OpenAI credentials:
   ```env
   OPENAI_API_KEY=your_api_key_here
   OPENAI_ENDPOINT=your_endpoint_here
   OPENAI_API_VERSION=your_api_version_here
   ```
   
   > 💡 Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)

3. **Optional: Enable LangSmith observability**
   
   For tracing, monitoring, and evaluation, add these to your `.env`:
   ```env
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_ENDPOINT=https://api.smith.langchain.com
   LANGCHAIN_API_KEY=your_langsmith_api_key_here
   LANGCHAIN_PROJECT=your_project_name_here
   ```
   
   Get your LangSmith API key from [LangSmith](https://smith.langchain.com)
   
   ![LangSmith Dashboard](langsmith.png)

## 🎮 Usage

### Start the API Server

```bash
uvicorn main:app --reload
```

The API will be running at `http://localhost:8000` 🎉

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check and API info |
| `POST` | `/translate` | Translate text into 8 ASEAN languages |

### Example Requests

**Using curl:**
```bash
curl -X POST "http://localhost:8000/translate" \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello, how are you?"}'
```

**Using Python:**
```python
import requests

response = requests.post(
    "http://localhost:8000/translate",
    json={"text": "Hello, how are you?"}
)
print(response.json())
```

**Using the Streamlit UI:**
```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

![Streamlit UI](app.png)

## 📸 Example Results

![Translation Results](result.png)

## 🧪 Evaluation & Testing

This project includes comprehensive evaluation capabilities using LangSmith to ensure translation quality and track performance over time.

### Running Evaluations

1. **Ensure LangSmith is configured** (see Setup section above)

2. **Create a test dataset in LangSmith:**
   - Go to your LangSmith project
   - Create a dataset named `translate-ai-agent-test-dataset`
   - Add test cases with input text and expected translation outputs
   
   ![LangSmith Dataset](langsmith-dataset.png)

3. **Run the evaluation:**
   ```bash
   python eval.py
   ```

The evaluation script will:
- ✅ Load test cases from your LangSmith dataset
- 🔄 Run translations through the agent
- 📊 Compare outputs against reference translations
- 🎯 Calculate correctness scores
- 📈 Log results to LangSmith for analysis

![LangSmith Evaluation Results](langsmith-eval-result.png)

## 📖 API Documentation

Once the server is running, explore the interactive API documentation:

- **Swagger UI**: `http://localhost:8000/docs` — Interactive API explorer
- **ReDoc**: `http://localhost:8000/redoc` — Beautiful API documentation

## 🏗️ Architecture

- **FastAPI** — Modern, fast web framework for building APIs
- **OpenAI GPT-4o** — State-of-the-art language model for translations
- **LangChain** — Framework for building LLM applications
- **LangSmith** — Observability and evaluation platform
- **Streamlit** — Interactive UI for testing and demos

## 📝 License

This project is open source and available for use.