import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0.2,
    google_api_key="AIzaSyDD38K0P4NeHNCuV6Xvi643bH5d75NXF0k")
try:
    response = llm.invoke("Hi, are you working?")
    print("Success! Response:", response.content)
except Exception as e:
    print("Error still persists:", e)

    