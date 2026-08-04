import os
import re
from src.trie import Trie  # Import the Trie class

DATA_FOLDER = 'data'

# Function to clean and tokenize text
def tokenize(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text.split()

# Read and process all .txt files in the data folder
def process_all_files():
    file_tokens = {}
    for filename in os.listdir(DATA_FOLDER):
        if filename.endswith('.txt'):
            file_path = os.path.join(DATA_FOLDER, filename)
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                tokens = tokenize(content)
                file_tokens[filename] = tokens
    return file_tokens

# Main function
def main():
    print("📂 Reading files from 'data/'...\n")
    tokenized_data = process_all_files()

    for filename, tokens in tokenized_data.items():
        print(f"📄 File: {filename}")
        print(f"📝 Tokens ({len(tokens)} words):")
        print(tokens[:20], '...')
        print("-" * 50)

    # Create a Trie and insert all tokens
    trie = Trie()
    for filename, tokens in tokenized_data.items():
        for word in tokens:
            trie.insert(word, filename)

    # Interactive menu
    while True:
        print("\n🔍 Options:")
        print("   1. Search for a word")
        print("   2. Get autocomplete suggestions")
        print("   3. Exit")
        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == '1':
            query = input("Enter the word to search: ").strip().lower()
            result = trie.search(query)

            if result:
                print(f"✅ '{query}' found in {len(result)} file(s):")
                sorted_result = sorted(result.items(), key=lambda x: x[1], reverse=True)
                for filename, count in sorted_result:
                    print(f"   📄 {filename}: {count} time(s)")
            else:
                print(f"❌ '{query}' not found in any file.")

        elif choice == '2':
            prefix = input("Enter the prefix: ").strip().lower()
            suggestions = trie.autocomplete(prefix)

            if suggestions:
                print(f"💡 Suggestions for '{prefix}':")
                for word in sorted(suggestions):
                    print(f"   🔸 {word}")
            else:
                print(f"❌ No suggestions found for prefix '{prefix}'.")

        elif choice == '3':
            print("👋 Exiting search engine.")
            break

        else:
            print("⚠️ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
