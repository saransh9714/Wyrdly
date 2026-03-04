# Wyrdly  
### Local RAG Assistant for the Wyrd Media Labs Wiki

---

## Output Screenshots

### Chat Interface
![Chat Interface](screenshots/chat.png)

### Example Query Result
![Example Output](screenshots/output.png)

---

# Overview

**Wyrdly** is a local Retrieval-Augmented Generation (RAG) assistant designed to answer questions about the Wyrd Media Labs company wiki.

The system processes exported Notion documentation, converts the text into vector embeddings, and stores them in a local vector database. When a user asks a question, Wyrdly retrieves the most relevant sections of the wiki and generates a concise answer while displaying the source sections used.

The entire pipeline runs **fully locally**, requiring **no external APIs or per-query costs**.

---

# Technologies Used

- Python  
- SentenceTransformers (embeddings)  
- ChromaDB (vector database)  
- Hugging Face Transformers (QA model)  
- Streamlit (UI)

---

# Limitations

- The system relies entirely on retrieved context.
- Queries requiring reasoning across multiple sections may produce incomplete answers.
- Retrieval quality depends on chunk size and embedding similarity.

---

# Future Improvements

- Hybrid retrieval with BM25 + embeddings
- Integration with a lightweight local LLM
- Improved chunking strategy
- Enhanced UI and conversation history

---
