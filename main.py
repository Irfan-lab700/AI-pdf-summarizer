# main.py
from transformers import pipeline
import PyPDF2

# -------------------------------
# 1️⃣ Load Hugging Face summarization pipeline
# -------------------------------
summarizer = pipeline("summarization")

# -------------------------------
# 2️⃣ PDF Reading Function
# -------------------------------
def read_pdf(file_path):
    """Reads PDF and returns full text"""
    pdf_reader = PyPDF2.PdfReader(file_path)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text

# -------------------------------
# 3️⃣ Chunking Function
# -------------------------------
def chunk_text(text, max_chars=1000):
    """Split text into smaller chunks to avoid model max length errors"""
    chunks = []
    start = 0
    while start < len(text):
        end = start + max_chars
        chunks.append(text[start:end])
        start = end
    return chunks

# -------------------------------
# 4️⃣ Summarization Function
# -------------------------------
def summarize_text(text):
    """Summarizes long text by splitting into chunks"""
    text_chunks = chunk_text(text, max_chars=1000)
    all_summaries = []

    for chunk in text_chunks:
        summary = summarizer(
            chunk,
            max_length=70,   # adjust as needed
            min_length=30,   # adjust as needed
            do_sample=False
        )
        all_summaries.append(summary[0]['summary_text'])

    final_summary = " ".join(all_summaries)
    return final_summary

# -------------------------------
# 5️⃣ Main Program
# -------------------------------
if __name__ == "__main__":
    print("=== AI Assistant: PDF Summarizer ===\n")
    
    # Input PDF file path
    pdf_path = input("Enter PDF file path: ").strip()
    
    # Read PDF
    try:
        text = read_pdf(pdf_path)
        if not text.strip():
            print("No text found in PDF!")
            exit()
    except Exception as e:
        print("Error reading PDF:", e)
        exit()
    
    # Summarize PDF
    print("\n--- SUMMARY ---\n")
    summary_text = summarize_text(text)
    print(summary_text)
