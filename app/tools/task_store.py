import logging
from ..models import SessionLocal, Task
from ..vectorstore import get_task_vectorstore

logger = logging.getLogger(__name__)

def save_tasks(task_items, source: str, external_id: str | None = None):
    """Persist tasks in the database and index them in ChromaDB.

    Returns a list of created task IDs.
    """
    vs = get_task_vectorstore()
    ids: list[int] = []

    with SessionLocal() as db:
        for item in task_items:
            task = Task(
                title=item.title,
                description=item.description,
                source=source,
                external_id=external_id
            )
            db.add(task)
            db.commit()
            db.refresh(task)

            text = f"{item.title}. {item.description or ''}"
            vs.add_texts(
                [text],
                metadatas=[{"task_id": task.id}],
                ids=[str(task.id)]
            )

            ids.append(task.id)

        vs.persist()

    logger.info("Saved %d tasks", len(ids))
    return ids
