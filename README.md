# LLM Task Automation Agent

This project is a minimal but complete implementation of a **Task Automation Agent** using:

- Python
- FastAPI
- LangChain
- OpenAI (`gpt-4o-mini`)
- ChromaDB
- SQLAlchemy (SQLite)

## What it does

- Takes raw text (like email content) and sends it to an LLM.
- The LLM extracts **structured tasks** (title + description).
- Tasks are stored in a **SQLite** database.
- A text representation of each task is embedded and stored in **ChromaDB**.
- A simple **planner** simulates reading emails and creating tasks.
- A **FastAPI** server exposes endpoints:
  - `POST /extract-tasks` – extract tasks from arbitrary text.
  - `GET /tasks` – list stored tasks.
  - `POST /run-cycle` – run one planner cycle.

## Installation

1. Create and activate a virtual environment (optional but recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and fill in your values:

   ```bash
   cp .env.example .env
   ```

   At minimum you must set:

   ```env
   OPENAI_API_KEY=your_openai_key_here
   ```

## Running the API

Start the FastAPI server with:

```bash
uvicorn app.api:app --reload
```

Then open the docs in a browser:

- http://localhost:8000/docs

### Example: Extract tasks from text

1. Go to `/docs`.
2. Find `POST /extract-tasks`.
3. Use a sample input text, for example:

   ```text
   Please do the following:
   - Send the sales report to Rahul by Friday
   - Schedule a meeting with the design team
   ```

4. The endpoint will:
   - Call the LLM to extract tasks.
   - Store tasks in the database.
   - Embed and store them in ChromaDB.
   - Return the new task IDs.

### List tasks

- Call `GET /tasks` in the docs UI.
- You will see a list of tasks with `id`, `title`, and `status`.

## How the main components work

### 1. Configuration (`app/config.py`)

- Uses `pydantic.BaseSettings` to read configuration from environment variables and `.env` file.
- Important settings:
  - `openai_api_key`
  - `chroma_dir`
  - `database_url`

### 2. Database & Models (`app/models.py`)

- Uses **SQLAlchemy** with SQLite.
- Defines a single `Task` model with fields:
  - `id`
  - `external_id` (e.g., email id)
  - `title`
  - `description`
  - `status`
  - `source`
  - `created_at`
- `init_db()` creates the tables when the app starts.

### 3. Vector store (`app/vectorstore.py`)

- Uses `OpenAIEmbeddings` from `langchain_openai`.
- Uses `Chroma` as a persistent vector store in `./chroma_store`.
- `get_task_vectorstore()` returns a ready-to-use Chroma instance.

### 4. LLM chain (`app/llm_chains.py`)

- Configures `ChatOpenAI` with model `gpt-4o-mini` and `temperature=0`.
- Defines `TaskItem` and `ExtractedTasks` Pydantic models.
- Uses a `PydanticOutputParser` to force the LLM to return valid JSON.
- `extract_tasks_from_text(text)`:
  - Builds a prompt telling the model to extract tasks.
  - Sends the prompt to the LLM.
  - Parses the output into `ExtractedTasks`.

### 5. Task storage tool (`app/tools/task_store.py`)

- `save_tasks(task_items, source, external_id=None)`:
  - For each `TaskItem`, creates a `Task` row in the database.
  - Adds a text representation of the task to ChromaDB:
    - text: `"<title>. <description>"`
    - metadata: `{"task_id": <db_id>}`
  - Persists the ChromaDB index at the end.

### 6. Email fetcher (`app/tools/email_fetcher.py`)

- Currently a **stub** that just returns a fake email.
- This keeps the project runnable without any email configuration.
- You can replace it with real IMAP or API-based email fetching later.

### 7. CRM updater (`app/tools/crm_updater.py`)

- Currently a **stub** that logs that it would update a CRM.
- You can later integrate any CRM or task management API here.

### 8. Planner (`app/planner.py`)

- `run_cycle()` is a simple orchestrator:
  - Calls `fetch_unread_emails()` to get emails.
  - For each email:
    - Calls `extract_tasks_from_text` to get structured tasks.
    - Calls `save_tasks` to store them.
- In a more advanced setup, this can become a full LLM agent that decides which tools to call.

### 9. API (`app/api.py`)

- Creates a FastAPI app.
- On startup:
  - Sets up logging (writes to `agent.log` and console).
  - Initializes the database.
- Endpoints:
  - `POST /extract-tasks` – body param: `text: str`
    - Extracts tasks using LLM and stores them.
    - Returns new task IDs.
  - `GET /tasks`
    - Lists tasks from the database.
  - `POST /run-cycle`
    - Runs `run_cycle()` once.

### 10. Scheduler (`app/scheduler.py`)

- Designed to be run from the command line or a CRON job.
- When executed:
  - Sets up logging.
  - Initializes the database.
  - Runs `run_cycle()` once.

Example CRON (Linux):

```cron
*/10 * * * * /path/to/python /path/to/llm-task-agent/app/scheduler.py
```

## Pushing to GitHub

Inside the `llm-task-agent` folder:

```bash
git init
git add .
git commit -m "Initial LLM Task Automation Agent"
git branch -M main
git remote add origin <your_repo_url>
git push -u origin main
```

This project is intentionally minimal and easy to understand so you can extend it into a full-featured automation agent.
