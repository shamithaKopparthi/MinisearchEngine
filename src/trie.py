class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.filenames = {}

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, filename):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True
        node.filenames[filename] = node.filenames.get(filename, 0) + 1

    def search(self, word):
        node = self._find_node(word)
        if node and node.is_end_of_word:
            return node.filenames
        return {}

    def starts_with(self, prefix):
        node = self._find_node(prefix)
        suggestions = []
        if node:
            self._collect_words(node, prefix, suggestions)
        return suggestions

    def _find_node(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def _collect_words(self, node, prefix, suggestions):
        if node.is_end_of_word:
            suggestions.append(prefix)
        for char, child in node.children.items():
            self._collect_words(child, prefix + char, suggestions)
