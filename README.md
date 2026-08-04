# Mini Search Engine

> **A lightweight AI-powered document search engine built with Python and Flask that enables both keyword-based and semantic search across text and PDF documents.**

---

## Overview

Mini Search Engine is a document retrieval application designed to provide fast and intelligent search capabilities. It combines the efficiency of a **Trie-based indexing algorithm** for exact keyword matching with **Sentence Transformers** for semantic search, allowing users to retrieve documents based on both exact terms and contextual meaning.

The application also supports PDF uploads, automatic document indexing, autocomplete suggestions, and a responsive web interface, making it suitable for educational and research purposes.

---

## Key Features

- **Keyword Search** using Trie Data Structure
- **Semantic Search** powered by Sentence Transformers
- Automatic indexing of **TXT** and **PDF** documents
- PDF text extraction using **PyPDF2**
- Autocomplete search suggestions
- Recent search history
- Document statistics (File Count & Word Count)
- Responsive Flask-based web interface
- Dark mode support

---

## Technology Stack

| Layer | Technologies |
|--------|--------------|
| Language | Python |
| Backend | Flask |
| Frontend | HTML5, CSS3 |
| AI / NLP | Sentence Transformers (all-MiniLM-L6-v2) |
| PDF Processing | PyPDF2 |
| Data Structure | Trie |

---

## Project Structure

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

## Installation

Clone the repository

```bash
git clone https://github.com/shamithaKopparthi/Mini-Search-Engine.git
```

Navigate to the project directory

```bash
cd Mini-Search-Engine
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
cd src
python app.py
```

Open your browser and visit

```
http://127.0.0.1:5000
```

---

## Search Workflow

### Keyword Search

- Documents are indexed using a Trie.
- User queries are matched against indexed keywords.
- Matching documents are returned instantly.

### Semantic Search

- User queries are converted into vector embeddings.
- Documents are compared using semantic similarity.
- Results are ranked based on contextual relevance instead of exact word matching.

---

## Future Enhancements

- OCR support for scanned PDFs
- Voice-based search
- Multi-language document retrieval
- User authentication
- Document ranking and relevance scoring
- Search analytics dashboard

---

## Screenshots

| Home Page | Search Results |
|-----------|----------------|
| Add Screenshot | Add Screenshot |

---

## Author

**Shamitha Kopparthi**

B.Tech – Computer Science Engineering

**Areas of Interest**

- Artificial Intelligence
- Natural Language Processing
- Full Stack Development
- Data Structures & Algorithms

---

## License

This project is intended for educational and research purposes.

---

If you found this project useful, consider giving it a ⭐ on GitHub.
