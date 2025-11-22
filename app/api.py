from fastapi import FastAPI
from pydantic import BaseModel
from .models import init_db, SessionLocal, Task
from .logging_conf import setup_logging
from .llm_chains import extract_tasks_from_text
from .tools.task_store import save_tasks
from .planner import run_cycle

setup_logging()
init_db()

app = FastAPI(title="LLM Task Automation Agent")

class ExtractRequest(BaseModel):
    text: str

@app.post("/extract-tasks")
def extract_tasks(payload: ExtractRequest):
    extracted = extract_tasks_from_text(payload.text)
    ids = save_tasks(extracted.tasks, source="manual")
    return {"task_ids": ids}

@app.get("/tasks")
def list_tasks():
    with SessionLocal() as db:
        tasks = db.query(Task).all()
        return [
            {"id": t.id, "title": t.title, "status": t.status}
            for t in tasks
        ]

@app.post("/run-cycle")
def run():
    run_cycle()
    return {"message": "cycle executed"}
