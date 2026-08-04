# 🔍 Mini Search Engine

A lightweight AI-powered search engine built with **Python** and **Flask** that supports both **keyword-based** and **semantic search** across `.txt` and `.pdf` documents.

## 🚀 Features

- 🔤 Keyword Search using **Trie Data Structure**
- 🧠 Semantic Search using **Sentence Transformers**
- 📄 PDF Upload and Automatic Text Extraction
- 📚 Automatic Indexing of `.txt` and `.pdf` files
- 💡 Search Autocomplete Suggestions
- 📝 Recent Search History
- 📊 File Count & Word Count Statistics
- 🌙 Dark Mode Support
- ⚡ Responsive Flask Web Interface

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| Backend | Flask |
| Frontend | HTML, CSS |
| AI | Sentence Transformers (all-MiniLM-L6-v2) |
| PDF Processing | PyPDF2 |
| Data Structure | Trie |

---

## 📂 Project Structure

```
MiniSearchEngine/
│
├── data/
│   ├── article1.txt
│   ├── article2.txt
│   └── sample.pdf
│
├── src/
│   ├── app.py
│   ├── main.py
│   ├── trie.py
│   ├── semantic_engine.py
│   └── utils.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/shamithaKopparthi/MinisearchEngine.git
```

```bash
cd MinisearchEngine
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
cd src
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📌 How It Works

### 🔎 Keyword Search

Uses a **Trie Data Structure** for fast exact-word lookup.

### 🧠 Semantic Search

Uses the **all-MiniLM-L6-v2 Sentence Transformer** to retrieve documents based on meaning rather than exact words.

### 📄 PDF Support

Uploaded PDF files are automatically processed and indexed for searching.

---

## ✨ Future Improvements

- Voice Search
- OCR Support for Scanned PDFs
- Multi-language Search
- Document Ranking
- User Authentication
- Search Analytics Dashboard

---

## 👩‍💻 Author

**Shamitha Kopparthi**

B.Tech Computer Science Engineering

Interested in:
- Artificial Intelligence
- Full Stack Development
- Data Structures & Algorithms
- Startup Innovation

---

⭐ If you found this project useful, consider giving it a **Star**.
