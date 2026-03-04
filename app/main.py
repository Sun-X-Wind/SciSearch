from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from app.browser.manager import browser_manager
from app.llm.orchestrator import Orchestrator

app = FastAPI()
orchestrator = None

class ChatRequest(BaseModel):
    message: str

@app.on_event("startup")
async def startup():
    global orchestrator
    await browser_manager.start()
    orchestrator = Orchestrator(browser_manager)

@app.post("/chat")
async def chat(req: ChatRequest):
    answer = await orchestrator.run(req.message)
    return {"answer": answer}

app.mount("/", StaticFiles(directory="static", html=True), name="static")