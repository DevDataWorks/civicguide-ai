from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "CivicGuide AI running 🚀"}

@app.get("/chat")
def chat(query: str):
    query = query.lower()

    if "water" in query:
        intent = "water_issue"
    elif "electricity" in query:
        intent = "electricity_issue"
    else:
        intent = "general"

    return {"query": query, "intent": intent}