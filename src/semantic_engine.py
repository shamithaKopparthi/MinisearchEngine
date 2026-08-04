import os
from sentence_transformers import SentenceTransformer, util

class SemanticSearchEngine:
    def __init__(self, data_folder):
        self.data_folder = data_folder
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        print(f"🔍 Looking in folder: {self.data_folder}")
        self.file_contents = self._load_files(self.data_folder)
        self.embeddings = self._embed_files()
        print(f"📁 Indexed {len(self.file_contents)} files for semantic search.")

    def _load_files(self, folder):
        files = {}
        for filename in os.listdir(folder):
            if filename.endswith('.txt'):
                with open(os.path.join(folder, filename), 'r', encoding='utf-8') as f:
                    files[filename] = f.read()
        return files

    def _embed_files(self):
        texts = list(self.file_contents.values())
        return self.model.encode(texts, convert_to_tensor=True)

    def semantic_search(self, query, top_k=5):
        query_embedding = self.model.encode(query, convert_to_tensor=True)
        hits = util.semantic_search(query_embedding, self.embeddings, top_k=top_k)[0]
        results = []
        for hit in hits:
            filename = list(self.file_contents.keys())[hit['corpus_id']]
            content = self.file_contents[filename]
            results.append({"filename": filename, "score": hit['score'], "content": content})
        return results

    def reindex_files(self, folder):
        self.file_contents = self._load_files(folder)
        self.embeddings = self._embed_files()
