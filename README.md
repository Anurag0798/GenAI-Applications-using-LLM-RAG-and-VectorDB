# GenAI Applications using LLM, RAG, and VectorDB

This repository contains hands-on projects that showcase how to build practical **GenAI applications** using Large Language Models, Retrieval-Augmented Generation (RAG), and Vector Databases.

The applications in this project focus on:

- PDF Knowledge Extraction ChatBot
- Multi-document Search ChatBot
- Real-time Sentiment Analyzer
- Unstructured Data Parser

## Project Overview

This repository is a collection of **end-to-end GenAI apps** designed to help you understand:

- How to connect LLMs with your own data (RAG)
- How to use **vector databases** for retrieval
- How to integrate **memory** into chatbots
- How to process **unstructured data** (PDFs, free text, etc.)

## Core Applications

### 1. PDF Knowledge Extraction ChatBot

A **PDF Knowledge Extraction ChatBot** that lets users upload one or more PDF files, then ask questions about their content.

**Pipeline:**

1. **Upload PDF**
   - User uploads a PDF via the UI.

2. **Read & Extract**
   - PDF is read page by page.
   - Text is extracted from each page.

3. **Chunking**
   - Extracted text is split into **chunks** with overlapping windows:
     - Prevents information loss at chunk boundaries.
     - Improves retrieval quality.

4. **Embeddings**
   - Each chunk is converted to a vector using an **embedding model** (e.g., Euri embedding API, or any chosen model).
   - These embeddings capture the semantic meaning of each chunk.

5. **Vector Database**
   - Embeddings are stored in a **VectorDB** (e.g., FAISS, Chroma, etc.).
   - Each entry links:
     - The embedding
     - The original chunk
     - Metadata (page number, filename, etc.).

6. **RAG + Memory for Q&A**
   - When a user asks a question:
     - The question is embedded.
     - Top-k relevant chunks are retrieved from the vector store.
     - Conversational memory (chat history) may also be included.
   - A final prompt is built:
     - Question + context chunks + memory
   - LLM answers grounded in the **PDF content**.

### 2. Multi-document Search ChatBot

An extension of the PDF Knowledge Extraction ChatBot to handle **multiple PDFs** at once.

**Enhancements:**

- UI updated to support **multiple file uploads**.
- For each uploaded document:
  - Extract pages
  - Create chunks
  - Generate embeddings
  - Store in the **same vector database** with metadata for `source` (file name, etc.).
- A user’s question is then answered using **all uploaded documents**.

**Use cases:**

- Searching across:
  - Multiple reports
  - Research papers
  - Policy/contract documents
- Cross-document Q&A:
  - “Compare policy A and policy B on X”
  - “Which document mentions Y and in what context?”

### 3. Real-time Sentiment Analyzer

A **Real-time Sentiment Analyzer** powered by an LLM.

**What it does:**

- Simple UI where users input free text.
- Text is sent to an LLM that classifies sentiment as:
  - Positive
  - Negative
  - Neutral
  - Political
- Results can be:
  - Displayed as labels
  - Aggregated and visualized on a dashboard (e.g., with charts).

**Key point:**

- Modern LLMs make sentiment analysis **much easier**:
  - No need to build/train a custom sentiment model.
  - Just define a clear prompt and parse LLM’s structured output.

### 4. Unstructured Data Parser

A demonstration of extracting **structured information from messy text** using LLMs.

**Example:**

Given an unstructured block like:

> “Hi, I’m John Doe, you can reach me at john.doe@example.com or +1-555-123-4567. I live at 123 Main Street, Springfield.”

We extract:

- Name
- Email
- Phone number
- Address

**How it works:**

- A prompt is given to the LLM:
  - “Extract name, email, phone, address from the following text and return as JSON.”
- The LLM:
  - Parses the unstructured text.
  - Returns data in a structured format (e.g., JSON).

**Advantages:**

- No need for complex regex pipelines.
- Robust to variation in text formatting.
- Easy to extend to more entities (company, role, etc.).

## Concepts Highlighted

- **LLMs + RAG + VectorDB**
  - How to connect LLMs with your own data.
  - How to build retrieval pipelines with embeddings and vector stores.

- **Memory in AI Systems**
  - Why memory is crucial for truly conversational agents.
  - Strategies for combining:
    - Short-term (chat history)
    - Long-term (vector memory)

- **Unstructured → Structured**
  - Using LLMs to make sense of raw text, PDFs, and multi-document corpora.

## Getting Started (Generic Flow)

> Exact filenames and commands may vary; check the repository structure for details.

### 1. Clone the Repository

```bash
git clone https://github.com/Anurag0798/GenAI-Applications-using-LLM-RAG-and-VectorDB.git

cd GenAI-Applications-using-LLM-RAG-and-VectorDB
```

### 2. Create and Activate a Virtual Environment (Optional but Recommended)

```bash
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Contributing

Contributions, ideas, and improvements are welcome!

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request with a clear description

## License

This project is open-source. See the `LICENSE` file in the repository for full details.