# 🔍 Mini Search Engine Project

A lightweight yet powerful text-based search engine built using Python and Flask. It supports both **Keyword Search** and **Semantic Search** across `.txt` and `.pdf` files.

---

## 🚀 Features

- 🔤 **Keyword Search** using Trie data structure
- 🧠 **Semantic Search** using Sentence Transformers
- 📄 Upload `.pdf` files and index their contents
- 📝 Auto-indexes `.txt` and `.pdf` files from a `/data` folder
- 💡 Autocomplete suggestions for search queries
- 🕓 Recent search history display
- 🌙 Dark mode toggle (optional)
- 📊 Displays file count and total word count
- ⚡ Flask-based web UI (with `index.html` & `style.css`)

---

## 🗂️ Project Structure

MiniSearchEngineProject/
│
├── data/ # All .txt and .pdf files to be searched
├── src/
│ ├── app.py # Main Flask app
│ ├── trie.py # Trie implementation for keyword search
│ ├── semantic_engine.py # Semantic search using transformers
│ ├── utils.py # Utility functions (highlighting, PDF extraction)
│
├── templates/
│ └── index.html # Frontend UI (HTML)
├── static/
│ └── style.css # Styling for the UI
├── requirements.txt # All required Python packages
└── README.md # Project documentation

yaml
Copy
Edit

---

## 🛠️ Installation & Running Locally

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/MiniSearchEngineProject.git
cd MiniSearchEngineProject
2. Install required libraries
bash
Copy
Edit
pip install -r requirements.txt
3. Run the Flask app
bash
Copy
Edit
cd src
python app.py
Then open your browser and go to:
http://127.0.0.1:5000

📦 Requirements
Your requirements.txt should include:

txt
Copy
Edit
flask
sentence-transformers
PyPDF2
📌 Usage
🔍 Type a query and choose either:

Keyword Search (Exact word match)

Semantic Search (AI-based meaning match)

📄 Upload PDFs to add to search index

See matching documents with highlights

Review recent search history

Stats like total files and word count shown at bottom

🌐 Deployment
You can deploy this project on:

Render

PythonAnywhere

Ask for deployment help if needed.

🧠 Tech Stack
Frontend: HTML5, CSS3 (Flask templates)

Backend: Python 3, Flask

AI Model: all-MiniLM-L6-v2 from sentence-transformers

📥 PDF Upload Support
Uploaded .pdf files are extracted using PyPDF2 and automatically indexed for search.

👩‍💻 Created by
Shamitha Kopparthi
B.Tech in Computer Science
Enthusiast in AI, Web Development, and Startup Innovation

pgsql
Copy
Edit
