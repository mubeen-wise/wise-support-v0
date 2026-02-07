# Phase 2: AI Support Bot (RAG Architecture)

## 1. Objective
Create an **Intelligent Support Agent** ("WiseBot") that can answer user questions by retrieving accurate context from the **Wise.live Support Guide**.

## 2. Technical Stack
*   **Source Data**: `Support_Guide_Master_v1.md`.
*   **Embeddings**: `text-embedding-3-small` (OpenAI) or `models/embedding-001` (Gemini).
*   **Vector Query Engine**: Simple **Cosine Similarity** (using standard libraries `numpy` / `scikit-learn`) or a lightweight store like `ChromaDB`.
    *   *Decision*: Since the corpus is small (< 50 pages), a local in-memory vector store is fastest and cheapest.
*   **LLM Generator**: `GPT-4o` or `Gemini 1.5 Pro` to synthesize answers.

## 3. Data Pipeline (Ingestion)
1.  **Loader**: Read `Support_Guide_Master_v1.md`.
2.  **Chunking Strategy**:
    *   **Split by Header**: Each "Unit" (e.g., `# Unit 1: Platform Setup`) and "Sub-section" (e.g., `## 1.1 Overview`) will be treated as a distinct chunk.
    *   *Why?*: Preserves semantic context. A strict token split might cut instructions in half.
3.  **Indexing**: Generate embeddings for each chunk and store in `vector_store.json`.

## 4. Query Workflow
1.  **User Input**: "How do I hide fees from my tutors?"
2.  **Retrieval**: System embeds the query and finds the top 3 most relevant chunks (e.g., "Unit 5: Financial Access").
3.  **Synthesis**:
    *   *System Prompt*: "You are WiseBot. Use the provided context to answer the user. Do not hallucinate features."
    *   *Context*: [Content of Unit 5]
    *   *Output*: "To hide fees, you likely need to ensure the tutor is NOT an admin with special permissions..."

## 5. Deliverables
*   `ingest.py`: Script to process the markdown and save embeddings.
*   `bot.py`: CLI or Web Interface to chat with the manual.
