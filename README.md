
# PDF Chatbot using LlamaIndex and Gemini

A simple AI-powered chatbot that answers questions
based on the content of a PDF document.

## Technologies Used
- Python
- LlamaIndex
- Google Gemini
- PyMuPDF
- Python-dotenv

## Features
- Extracts text from PDF documents
- Creates a searchable vector index
- Answers questions based on PDF content
- Supports follow-up questions

## Setup

1. Clone this repository.
2. Create and activate a virtual environment.
3. Install dependencies:
   pip install llama-index llama-index-llms-google-genai llama-index-embeddings-google-genai python-dotenv pymupdf

4. Create a `.env` file and add:
   GOOGLE_API_KEY=your_api_key

5. Put your PDF inside the data folder as notes.pdf.
6. Run:
   python main.py
