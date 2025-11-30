# 🤖 Social Media Agent (LangChain + Streamlit + Groq)

This project is an **AI Social Media Agent** that helps marketers and creators generate:

- ✅ Content ideas  
- ✅ Captions  
- ✅ Hashtags  

based on **Brand**, **Audience**, **Platform**, and **Tone**.

Built with **Python**, **Streamlit**, **LangChain**, and the **Groq API** (free LLM hosting for Mixtral 8x7B).

---

## 🚀 Features

- Clean Streamlit web interface
- Uses LangChain `ChatPromptTemplate` + the new `prompt | llm` pipeline
- Supports multiple platforms:
  - Instagram, Facebook, LinkedIn, Twitter/X, TikTok, YouTube Shorts, Other
- Lets you control:
  - Brand description
  - Target audience
  - Tone of voice
  - Number of content ideas
- Returns neatly formatted Markdown output:
  - Idea title
  - Post concept
  - Caption
  - Hashtags

---

## 🧱 Tech Stack

- **Language:** Python
- **Frontend:** Streamlit
- **AI Orchestration:** LangChain
- **LLM Provider:** Groq API (`mixtral-8x7b-32768`)
- **Config & Secrets:** `.env` + `python-dotenv`

---

## 📂 Project Structure

```bash
.
├── app.py            # Main Streamlit app
├── requirements.txt  # Python dependencies
├── README.md         # Project documentation
└── .env              # Environment variables (not committed)

Model used - llama-3.1-8b-instant


pip install -r requirements.txt
streamlit run app.py
