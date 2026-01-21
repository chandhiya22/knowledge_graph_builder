# Knowledge Graph Builder from Text

## Problem Statement
Organizations store massive amounts of information in unstructured documents
such as PDFs, Word files, and reports. Extracting entities, relationships, and
actionable insights from these documents is difficult using traditional search
systems.

This project aims to automatically convert unstructured text into a structured
knowledge graph and enable intelligent querying over the extracted knowledge.

---

## Day 1 Scope
- Load documents (PDF, DOCX, TXT)
- Extract raw text from documents
- Preprocess text for downstream NLP tasks
- Set up project architecture and libraries

---

## Libraries Used / Explored

### Document Processing
- **PyPDF2** – Extract text from PDF files
- **python-docx** – Extract text from Word documents

### NLP & Information Extraction
- **spaCy** – Tokenization, sentence segmentation, NER
- **NLTK** – Text cleaning and linguistic utilities

### Knowledge Graph (Planned)
- **Neo4j** – Graph database for storing entities and relationships
- **NetworkX** – In-memory graph construction and testing

### LLM & Graph-RAG (Planned)
- **Transformers** – LLM-based reasoning
- **Sentence-Transformers** – Semantic search
- **OpenAI API** – Query understanding and answer generation

---

## How to Run
```bash
pip install -r requirements.txt
python src/main.py
