import logging
logger = logging.getLogger(__name__)

def fetch_unread_emails(limit: int = 1):
    """Stub email fetcher.

    Returns a list with a single fake email so the system is runnable
    without any external configuration.
    """
    logger.info("Using stub email fetcher, returning one fake email")
    return [
        {
            "id": "example-email-1",
            "text": "Please send the sales report to the manager and schedule a review meeting."
        }
    ]
