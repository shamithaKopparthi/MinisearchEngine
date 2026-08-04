import os
import re
from flask import Flask, render_template, request, redirect, url_for
from trie import Trie
from semantic_engine import SemanticSearchEngine
from utils import highlight_matches, save_uploaded_pdf
from werkzeug.utils import secure_filename

# Paths
ROOT_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA_FOLDER = os.path.join(ROOT_FOLDER, 'data')
UPLOAD_FOLDER = DATA_FOLDER

# Flask app
app = Flask(__name__, template_folder=os.path.join(ROOT_FOLDER, 'templates'), static_folder=os.path.join(ROOT_FOLDER, 'static'))
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Initialize search engines
trie = Trie()
semantic_engine = SemanticSearchEngine(DATA_FOLDER)

# Insert words into Trie
for filename, content in semantic_engine.file_contents.items():
    for word in re.findall(r'\b\w+\b', content.lower()):
        trie.insert(word, filename)

# File statistics
file_contents = semantic_engine.file_contents
num_files = len(file_contents)
total_words = sum(len(re.findall(r'\b\w+\b', content.lower())) for content in file_contents.values())

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html",
                           results=[],
                           query="",
                           search_type="",
                           stats={"num_files": num_files, "total_words": total_words})

@app.route("/search", methods=["POST"])
def search():
    query = request.form["query"]
    query_words = re.findall(r'\b\w+\b', query.lower())
    results = []

    for filename, content in file_contents.items():
        if any(word in content.lower() for word in query_words):
            highlighted = highlight_matches(content, query_words)
            results.append((filename, highlighted))

    return render_template("index.html",
                           results=results,
                           query=query,
                           search_type="Keyword Search",
                           stats={"num_files": num_files, "total_words": total_words})

@app.route("/semantic_search", methods=["POST"])
def semantic_search():
    query = request.form["query"]
    results = semantic_engine.semantic_search(query)
    formatted_results = [(r["filename"], r["content"][:300] + "...") for r in results]

    return render_template("index.html",
                           results=formatted_results,
                           query=query,
                           search_type="Semantic Search",
                           stats={"num_files": num_files, "total_words": total_words})

@app.route("/upload", methods=["POST"])
def upload():
    if 'pdf_file' not in request.files:
        return redirect(url_for("home"))

    pdf = request.files['pdf_file']
    if pdf.filename == '':
        return redirect(url_for("home"))

    if pdf:
        filename = secure_filename(pdf.filename)
        save_uploaded_pdf(pdf, os.path.join(app.config['UPLOAD_FOLDER'], filename))
        semantic_engine.reindex_files(DATA_FOLDER)
        global file_contents, num_files, total_words
        file_contents = semantic_engine.file_contents
        num_files = len(file_contents)
        total_words = sum(len(re.findall(r'\b\w+\b', content.lower())) for content in file_contents.values())

    return redirect(url_for("home"))

if __name__ == "__main__":
    print(f"🔍 Looking in folder: {DATA_FOLDER}")
    app.run(debug=True)
