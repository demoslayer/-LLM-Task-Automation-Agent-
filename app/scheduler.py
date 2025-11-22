from .logging_conf import setup_logging
from .models import init_db
from .planner import run_cycle

def main():
    setup_logging()
    init_db()
    run_cycle()

if __name__ == "__main__":
    main()
