from fastapi import FastAPI
from agents import multi_agent_pipeline

app = FastAPI()


@app.get("/")
def home():
    return {"status": "running"}


@app.get("/chat")
def chat_endpoint(query: str):
    try:
        result = multi_agent_pipeline(query)
        return result
    except Exception as e:
        return {"error": str(e)}
