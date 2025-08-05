# 🧠 ScholarMate: AI Research Assistant

ScholarMate is a multi-agent AI system that autonomously reads academic research papers (PDFs), generates concise summaries, extracts question-answer (Q\&A) pairs, and creates multiple-choice quizzes. It's built for students, educators, and researchers to save time and enhance comprehension.

---

## 🔍 Key Features

- 📄 Upload research papers (PDF format)
- 📝 Section-wise summarization
- ❓ Q\&A generation from content
- 🧪 MCQ quiz generation with distractors
- 💬 Streamlit UI with interactive output
- ♻️ Modular agent-based architecture using LangChain
- 📦 Ready to deploy and extend

---

## 🧠 System Architecture

```mermaid
graph TD
    A[📄 PDF Upload] --> B[📦 PDF Parser]
    B --> C1[🧠 Summarizer Agent]
    B --> C2[❓ Q&A Generator Agent]
    B --> C3[🧪 Quiz Generator Agent]
    C1 --> D1[📃 Bullet Summary]
    C2 --> D2[🔍 QA Pairs]
    C3 --> D3[✅ MCQs]
    D1 --> E[📊 UI Display / Export]
    D2 --> E
    D3 --> E
```

---

## ⚙️ Tech Stack

| Layer                 | Tools/Libraries                 |
| --------------------- | ------------------------------- |
| UI                    | Streamlit                       |
| LLMs                  | OpenAI / Ollama / HuggingFace   |
| Agent Framework       | LangChain / CrewAI (Optional)   |
| Document Parsing      | PyMuPDF / Unstructured / PyPDF2 |
| Embeddings (optional) | BGE / OpenAI / FAISS            |
| Storage (optional)    | ChromaDB / SQLite / MongoDB     |

---

## 🚀 Getting Started

### 🔧 Installation

```bash
git clone https://github.com/yourusername/ScholarMate.git
cd ScholarMate
pip install -r requirements.txt
```

Add your OpenAI or Ollama keys in a `.env` file (optional).

### 🔠 Run the App

```bash
streamlit run app.py
```

---

## 📂 Folder Structure

```
ScholarMate/
├─ app.py                      # Main UI
├─ agents/
│   ├─ summarizer.py           # Summary generator
│   ├─ qa_generator.py         # Q&A generator
│   └─ quiz_generator.py       # Quiz generator
├─ utils/
│   └─ pdf_parser.py           # PDF extraction logic
├─ prompts/
│   ├─ summary_prompt.txt
│   ├─ qa_prompt.txt
│   └─ quiz_prompt.txt
├─ requirements.txt
└─ README.md
```

---

## 🧪 Example Use Case

Upload any research paper (e.g., arXiv, Springer, IEEE). ScholarMate will:

- Show a summary of each section
- Provide 5–10 Q\&A based on content
- Generate a quiz with multiple-choice questions

---

## 💡 Future Roadmap

- ♻️ Memory-enabled agents with LangGraph
- 🔎 Voice command input and TTS output
- 📁 PDF export of reports
- 🌐 Integration with Google Scholar API

---

## 🤝 Contributing

1. Fork this repository
2. Create a new branch (`feature/your-feature`)
3. Submit a pull request with clear description

---

## 🛡 License

[MIT License](LICENSE)

---

## 📬 Contact

**Debojyoti Mondal**
Email: [mondal.debojyoti17@gmail.com](mailto:mondal.debojyoti17@gmail.com)
LinkedIn: [@debojyotimondal](https://linkedin.com/in/debojyotimondal)

---

## 🌟 Star this repo if it helped you!

Let’s make research easier, together.
