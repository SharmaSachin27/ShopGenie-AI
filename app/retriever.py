import os
from langchain_community.document_loaders import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Paths
DATA_PATH = "data/products.csv"
INDEX_PATH = "vector_store/faiss_index"

# 1. Initialize Embeddings ONCE (Global)
# This stays in RAM and is ready for every request instantly.
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def build_vector_store():
    print("Reading products.csv...")
    loader = CSVLoader(file_path=DATA_PATH)
    documents = loader.load()
    
    print("Building FAISS index...")
    vector_db = FAISS.from_documents(documents, embeddings)
    
    os.makedirs("vector_store", exist_ok=True)
    vector_db.save_local(INDEX_PATH)
    print(f"Success! Vector store saved to {INDEX_PATH}")
    return vector_db

# 2. Load the Vector DB ONCE (Global)
if os.path.exists(INDEX_PATH):
    print("Loading existing vector store...")
    vector_db = FAISS.load_local(INDEX_PATH, embeddings, allow_dangerous_deserialization=True)
else:
    vector_db = build_vector_store()

# 3. Create the retriever ONCE
# Now get_retriever() just returns this pre-loaded object
retriever = vector_db.as_retriever(search_kwargs={"k": 20})

def get_retriever():
    return retriever