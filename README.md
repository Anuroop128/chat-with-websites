# 💬 Chat with Websites (Gemini Version)

This branch features a specialized implementation of the Chat with Websites application using the **Google Gemini API** and **HuggingFace Embeddings**. It utilizes LangChain's Expression Language (LCEL) for a more modular and efficient RAG pipeline.

## 🚀 Features
- **Gemini Pro Integration:** Powered by Google's Gemini-Pro for high-quality reasoning and responses.
- **Open-Source Embeddings:** Uses HuggingFace's `all-MiniLM-L6-v2` for efficient, local vector representations.
- **LCEL Implementation:** Built using LangChain Expression Language for a declarative and transparent data flow.
- **Interactive Sidebar:** Easy-to-use URL input and configuration settings.

## 🛠️ Tech Stack
- **Frontend:** Streamlit
- **LLM:** Google Gemini-Pro
- **Embeddings:** HuggingFace (`sentence-transformers/all-MiniLM-L6-v2`)
- **Orchestration:** LangChain (LCEL)
- **Database:** Chroma DB

## 📋 Prerequisites
- Python 3.9+
- Google Gemini API Key

## ⚙️ Setup
1. Clone the repository and switch to the Gemini branch:
   ```bash
   git clone https://github.com/Anuroop128/chat-with-websites.git
   cd chat-with-websites
   git checkout using_Gemini_API
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file and add your Google API Key:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key_here
   ```
4. Run the app:
   ```bash
   streamlit run src/app.py
   ```
