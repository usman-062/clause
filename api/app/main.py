from contextlib import asynccontextmanager

from fastapi import FastAPI, Request

from app.schemas import AgentReply, AskRequest
from app.services.agent import ClauseAgent


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.agent = ClauseAgent()
    yield
    app.state.agent.close()


app = FastAPI(title="Clause AI APIs", lifespan=lifespan)


@app.get("/")
async def health():
    return {"status": "ok"}


@app.post("/ask", response_model=AgentReply)
async def ask_query(body: AskRequest, req: Request, thread_id) -> AgentReply:
    return await req.app.state.agent.ask(body.question)


# cd api
# uv run fastapi dev app/main.py
