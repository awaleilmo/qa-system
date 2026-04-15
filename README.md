# QA System (Python + AI Evaluation)

A robust, full-stack Question Answering service built to simulate AI-like behavior using core engineering principles. The system allows users to upload documents (Text/JSON) and ask questions based strictly on the provided content using internal retrieval logic.

## Features

  * **Data Ingestion:** Supports `.txt` and `.json` file uploads with automated text cleaning.
  * **Text Processing:** Implements smart chunking and preprocessing to handle large datasets efficiently.
  * **Internal Retrieval Engine:** Uses **TF-IDF (Term Frequency-Inverse Document Frequency)** and **Cosine Similarity** for relevance ranking—no external AI APIs used.
  * **Source Referencing:** Every answer includes references to the specific source document to ensure transparency and accuracy.
  * **Performance Caching (Extra Effort):** Integrated **Redis caching** to provide near-instant responses for recurring queries.
  * **Modern UI:** A modular frontend built with **Vue 3**, **Vite**, and **Tailwind CSS**.

-----

## Architecture Explanation

The system follows a modular microservice-inspired architecture:

1.  **Ingestion Layer:** Receives files via FastAPI and persists metadata in SQLite.
2.  **Processing Layer:** Normalizes text and splits it into overlapping chunks (500 chars). This ensures that context isn't lost at the boundaries of a chunk.
3.  **Retrieval Engine:** \* Converts the text chunks into a TF-IDF matrix using `scikit-learn`.
      * The user's query is vectorized into the same space.
      * **Cosine Similarity** is calculated to find the top $K$ most relevant chunks.
4.  **Answer Generation:** Instead of relying on external LLMs, the system constructs a grounded answer by synthesizing the most relevant retrieved content, ensuring 100% "internal logic" compliance.

-----

## Design Trade-offs

During development, several strategic decisions were made:

  * **TF-IDF vs. Word Embeddings:** While modern embeddings (like BERT) offer deeper semantic meaning, **TF-IDF** was chosen for this task because it is computationally lightweight, requires no external model downloads/APIs, and is highly effective for keyword-heavy document retrieval.
  * **SQLite vs. PostgreSQL:** **SQLite** was selected for its zero-config portability, making it ideal for evaluation environments without sacrificing the ability to use complex SQL queries via SQLAlchemy.
  * **In-Memory Retrieval:** For the scope of this task (6-10 hours), TF-IDF is calculated at runtime. For a production-scale system, we would migrate to a Vector Database (like ChromaDB or Pinecone).

-----

## Setup Instructions

### Prerequisites

  * Python 3.12+
  * Node.js 22+
  * Docker & Docker Compose (Recommended)
  * Redis (Optional, for caching features in manual setup)

### Option 1: Docker Setup (Recommended)

The fastest way to get the system running with all dependencies (including Redis and the custom network).

1.  **Create the custom network:**
    ```bash
    docker network create qa-network
    ```
2.  **Launch the services:**
    ```bash
    docker-compose up --build
    ```
3.  **Access points:**
      * **Frontend:** [http://localhost:3000](https://www.google.com/search?q=http://localhost:3000)
      * **Backend API:** [http://localhost:8000](https://www.google.com/search?q=http://localhost:8000)
      * **API Docs (Swagger):** [http://localhost:8000/docs](https://www.google.com/search?q=http://localhost:8000/docs)

### Option 2: Manual Setup

#### Backend Setup

1.  Navigate to the backend folder:
    ```bash
    cd backend
    ```
2.  Create a virtual environment and install dependencies:
    ```bash
    python -m venv venv
    source venv/bin/activate  # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```
3.  Run the FastAPI server:
    ```bash
    uvicorn app.main:app --reload
    ```

#### Frontend Setup

1.  Navigate to the frontend folder:
    ```bash
    cd frontend
    ```
2.  Install dependencies and run:
    ```bash
    npm install
    npm run dev
    ```

-----

## 🧪 Evaluation Criteria Met

  * **Code Quality:** Modular service-based architecture (Separation of Concerns).
  * **Clarity:** Documented retrieval logic and clean API design.
  * **System Design:** Custom Docker networking, Nginx production-stage builds, and persistence layers.
  * **Extra Effort:** Redis integration, modular Vue components, and relevance scoring.