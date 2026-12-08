
import os
import fitz
from dotenv import load_dotenv

from llama_index.core import (
    VectorStoreIndex,
    Settings,
    Document
)

from llama_index.llms.google_genai import GoogleGenAI
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding


# 1. Load API key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# 2. Connect Gemini
Settings.llm = GoogleGenAI(
    model="gemini-3.5-flash-lite",
    api_key=api_key
)

# 3. Set up embeddings
Settings.embed_model = GoogleGenAIEmbedding(
    model_name="gemini-embedding-001",
    api_key=api_key
)

# 4. Extract actual text from PDF
pdf = fitz.open("data/notes.pdf")

text = ""

for page in pdf:
    text += page.get_text() + "\n"

pdf.close()

# Check extracted text
print("\nExtracted text preview:")
print(text[:1000])

if not text.strip():
    raise ValueError("No readable text found in the PDF.")

# 5. Limit text for free-tier embedding
document = Document(text=text[:15000])

# 6. Create index
index = VectorStoreIndex.from_documents([document])
print("\nPDF indexed successfully!")

# 7. Create chat engine
chat_engine = index.as_chat_engine(
    chat_mode="context",
    verbose=False
)

# 8. Start chatbot
print("\nPDF Chatbot is ready!")
print("Ask questions about your PDF. Type 'exit' to stop.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    response = chat_engine.chat(question)
    print("\nBot:", response, "\n")
