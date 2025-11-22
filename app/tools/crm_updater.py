import logging

logger = logging.getLogger(__name__)

async def push_task_to_crm(task: dict):
    """Stub CRM updater.

    In a real system, this would call an external CRM or task system API.
    """
    logger.info("Stub CRM update for task: %s", task)
