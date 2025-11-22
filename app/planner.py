import logging
from .tools.email_fetcher import fetch_unread_emails
from .llm_chains import extract_tasks_from_text
from .tools.task_store import save_tasks

logger = logging.getLogger(__name__)

def run_cycle():
    logger.info("Planner cycle start")

    emails = fetch_unread_emails()
    logger.info("Fetched %d emails", len(emails))

    for email in emails:
        content = email.get("text", "")
        extracted = extract_tasks_from_text(content)
        save_tasks(extracted.tasks, source="email", external_id=email.get("id"))

    logger.info("Planner cycle complete")
