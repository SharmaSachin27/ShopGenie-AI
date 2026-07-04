from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from retriever import get_retriever

# 1. Initialize Gemini
# Replace with your actual key or ensure it's in your environment variables
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0.2, # Low temperature for factual business answers
    google_api_key="AIzaSyDD38K0P4NeHNCuV6Xvi643bH5d75NXF0k"  # Passing it directly
)

# 2. Create the System Prompt
# This tells the AI how to behave as a shop assistant
template = """
You are a helpful and polite WhatsApp Business Assistant for "The Smart Shop". 

Use the following retrieved product information to answer the customer's question. 
- If the product is found, give details like price and features.
- If you cannot find the answer in the context, politely tell the customer you'll check with the team.
- Keep the response concise and friendly (WhatsApp style).
- Use emojis where appropriate.

Context:
{context}

Customer Question:
{question}

Assistant Answer:
"""

prompt = ChatPromptTemplate.from_template(template)

# 3. Helper to format retrieved docs
def format_docs(docs):
    return "\n\n".join([doc.page_content for doc in docs])

# 4. Build the RAG Chain
retriever = get_retriever()

rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

def get_ai_response(user_query: str):
    return rag_chain.invoke(user_query)

if __name__ == "__main__":
    # Test the full RAG system
    query = input("Customer: ")
    response = get_ai_response(query)
    print(f"\nBot: {response}")