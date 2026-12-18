# Document Chunking & RAG Pipeline

A modular Python-based document processing pipeline designed to prepare unstructured text for efficient information retrieval and Retrieval-Augmented Generation (RAG).

## Overview

Large Language Models (LLMs) have finite context windows. Processing entire documents can increase computational overhead, token consumption, and retrieval noise.

This project explores document preprocessing and retrieval strategies to improve context preservation, retrieval relevance, and resource efficiency in LLM-powered applications.

## Architecture

```text
Source Documents
       |
Document Ingestion
       |
Text Preprocessing & Chunking
       |
Embedding Generation
       |
Vector Storage & Indexing
       |
Context Retrieval
       |
LLM Response Generation
```

**Current implementation:** Document chunking.

## Implemented Features

- Configurable word-based document chunking
- Fixed-size and overlapping chunking strategies
- Sliding window implementation
- Context preservation across chunk boundaries
- Input validation and exception handling
- Redundant trailing chunk prevention
- Automated unit testing

## Usage

```python
from chunk_doc import chunk_document

text = (
    "Enterprise applications require secure access. "
    "Authentication verifies user identity. "
    "Authorization controls resource permissions."
)

chunks = chunk_document(
    text,
    chunk_size=6,
    overlap=2
)

print(chunks)
```

### Configuration Parameters

| Parameter | Description |
|---|---|
| `text` | Input document content |
| `chunk_size` | Maximum number of words per chunk |
| `overlap` | Number of shared words between consecutive chunks |

### Design Considerations

- **Context preservation:** Overlapping windows reduce information loss at chunk boundaries.
- **Configurability:** Adjustable chunk sizes support different document processing requirements.
- **Reliability:** Input validation prevents invalid chunking configurations.
- **Modularity:** Independent processing functions support integration with downstream retrieval pipelines.

## Technology Stack

- Python
- Pytest

## Project Structure

```text
document-chunking-rag/
├── chunk_doc.py
├── test_chunk_doc.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

```bash
pip install -r requirements.txt
```

## Execution

```bash
python3 chunk_doc.py
```

## Testing

```bash
python3 -m pytest -v
```

The test suite covers standard chunking behavior, boundary conditions, empty documents, overlapping windows, and invalid input configurations.

## Development Roadmap

- [x] Fixed-size chunking
- [x] Overlapping chunking
- [ ] Sentence-based chunking
- [ ] Paragraph-based chunking
- [ ] Token-based chunking
- [ ] Document ingestion and metadata extraction
- [ ] Embedding generation
- [ ] Vector storage and indexing
- [ ] Semantic search and context retrieval
- [ ] LLM integration
- [ ] Retrieval and response evaluation

## Project Status

Active development — Document Preprocessing and Chunking.