# Wise.live Support System

This repository contains the comprehensive documentation and AI support tools for the Wise.live platform.

## 📂 Repository Structure

### 1. Documentation (`/docs`)
The "Single Source of Truth" for platform operations.
*   **`Support_Guide_Master_v1.md`**: The complete, editable operational manual.
*   **`Support_Guide_Export.html`**: Print-ready version (Save as PDF).
*   **Individual Units**: Modular guides for specific teams (Finance, Ops, etc.).

### 2. AI Support Bot (`/scripts`)
A RAG (Retrieval-Augmented Generation) system that answers questions based on the documentation.

#### Quick Start (Windows)
1.  Run **`01_setup.bat`** to install dependencies.
2.  Run **`02_ingest_data.bat`** to index the documentation.
3.  Run **`03_chat_with_docs.bat`** to start the AI Assistant.

## 🛠️ Project Status
*   **Coverage**: 100% of Platform Modules (Setup, Courses, Ops, Finance, Settings, Store).
*   **AI Engine**: Local Vector Store + OpenAI GPT-4o.

## 📄 License
Internal Use Only for Wise.live Institute Administration.
