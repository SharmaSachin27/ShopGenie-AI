import os
from fastapi import FastAPI, Form, Response
from pydantic import BaseModel
from llm import get_ai_response

app = FastAPI(title="The Smart Shop WhatsApp API")

# This is what a message looks like coming from our test tool
class ChatMessage(BaseModel):
    message: str

@app.get("/")
def health_check():
    return {"status": "Online", "bot": "The Smart Shop Assistant"}

@app.post("/webhook")
async def chat_endpoint(Body: str = Form(...)):
    print(f"DEBUG: Processing message: {Body}") # Check if this prints on message #2
    try:
        bot_response = get_ai_response(Body)
        print(f"DEBUG: AI Replied: {bot_response}")
        
        twiml_response = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response><Message>{bot_response}</Message></Response>"""
        return Response(content=twiml_response, media_type="application/xml")
    except Exception as e:
        print(f"ERROR: {e}")
        return Response(content="<Response><Message>Sorry, I hit a snag. Try again!</Message></Response>", media_type="application/xml")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)