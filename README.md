# ShopGenie AI

An LLM-powered product search and recommendation assistant that uses a FAISS vector store built from your product catalog. This project provides scripts to prepare embeddings, build/query a vector index, and run a simple app or test harness.

## How It Works

1. Product data is stored in `data/products.csv`.
2. `app/llm.py` (or your chosen embedding provider) converts product text into embeddings.
3. `app/retriever.py` builds or updates the FAISS vector index stored under `vector_store/faiss_index/index.faiss`.
4. `app/main.py` runs the application or API to answer queries using the vector store + LLM.
5. `app/test.py` contains quick checks / examples for local testing.

## Tech Stack

- **Python 3.10+**
- **FAISS** – Vector search index (local index in `vector_store/faiss_index/`).
- **LLM / Embedding Provider** – configurable in `app/llm.py` (OpenAI, local model, or other).
- **Pandas / NumPy** – data handling and processing.

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd "ShopGenie AI"
```

### 2. Create a Python virtual environment and install dependencies

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If `requirements.txt` is missing, install the typical packages used here (adjust as needed):

```bash
pip install pandas numpy faiss-cpu python-dotenv
# plus your embedding/LLM client, e.g. openai
```

### 3. Add environment variables

Create a `.env` file in the project root (if used) with variables your `app/llm.py` expects, for example:

```env
OPENAI_API_KEY=your_openai_api_key
EMBEDDING_MODEL=text-embedding-3-small
# Any other keys/config your code references
```

### 4. Prepare the vector store

Build or update the FAISS index from the product CSV:

```bash
python app/retriever.py
```

This should create/update `vector_store/faiss_index/index.faiss`.

### 5. Run the app / test

Run the main application (if `app/main.py` is the entrypoint):

```bash
python app/main.py
```

Run quick tests/examples:

```bash
python app/test.py
```

## Project Structure

```
├── app/
│   ├── llm.py         # Embedding and LLM helper functions
│   ├── main.py        # App or API entry point
│   ├── retriever.py   # Builds and queries the FAISS index
│   └── test.py        # Local tests / examples
├── data/
│   └── products.csv   # Product catalog used to build embeddings
├── vector_store/
│   └── faiss_index/
│       └── index.faiss
└── README.md
```

## Notes

- Inspect `app/llm.py` to configure your embedding provider and model.
- Adjust `retriever.py` if you want to change how products are tokenized or embedded.
- If you plan to deploy an API, consider running `app/main.py` under `uvicorn` or another ASGI server.

## License

MIT
