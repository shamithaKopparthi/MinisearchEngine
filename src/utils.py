import re
from PyPDF2 import PdfReader

def highlight_matches(text, keywords):
    for keyword in keywords:
        pattern = re.compile(re.escape(keyword), re.IGNORECASE)
        text = pattern.sub(lambda m: f"<mark>{m.group(0)}</mark>", text)
    return text

def save_uploaded_pdf(file, save_path):
    file.save(save_path)
    text = ""
    try:
        reader = PdfReader(save_path)
        for page in reader.pages:
            text += page.extract_text()
        txt_path = save_path.replace('.pdf', '.txt')
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write(text)
    except Exception as e:
        print(f"❌ Failed to extract text from PDF: {e}")
