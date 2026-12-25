# 📄 AI PDF Chatbot

Upload a PDF, ask a question, and get the most relevant passages from the
document — with a match score for every answer.

Built by **Ali Hasnain Raza**, BS Artificial Intelligence student at the
University of Southern Punjab, Pakistan.

## How it works

1. **Extract** — `pypdf` reads the text from every page of the PDF.
2. **Chunk** — the text is split into overlapping sections so no idea is
   cut in half at a boundary.
3. **Vectorize** — each section becomes a TF-IDF vector: words that are
   frequent in one section but rare in the rest get the highest weight.
4. **Retrieve** — your question is compared with every section using
   cosine similarity, and the best-matching passages are returned.

The retrieval engine uses only the Python standard library, so it is fast,
free to run, and needs no API key.

## Run it

```bash
pip install -r requirements.txt

# Web app
streamlit run app.py

# Command line
python src/pdf_chatbot/cli.py your-document.pdf
```

## Run the tests

```bash
python -m unittest discover tests
```

## Project structure

```
ai-pdf-chatbot/
├── app.py                  # Streamlit web interface
├── requirements.txt
├── src/pdf_chatbot/
│   ├── core.py             # Chunking, TF-IDF, cosine similarity
│   ├── pdf_loader.py       # PDF text extraction
│   └── cli.py              # Command-line interface
└── tests/test_core.py
```

## Roadmap

- [ ] Answer generation with an LLM on top of the retrieved passages (RAG)
- [ ] Page numbers cited with every answer
- [ ] Support for scanned PDFs with OCR
- [ ] Chat history and follow-up questions

## Connect

Part of my journey learning Artificial Intelligence and building practical
AI projects with Python — one project at a time.
