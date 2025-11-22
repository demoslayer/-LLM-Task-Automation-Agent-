from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain.output_parsers import PydanticOutputParser
from langchain.prompts import ChatPromptTemplate
from .config import settings

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    api_key=settings.openai_api_key
)

class TaskItem(BaseModel):
    title: str
    description: str | None = None

class ExtractedTasks(BaseModel):
    tasks: list[TaskItem]

parser = PydanticOutputParser(pydantic_object=ExtractedTasks)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You extract actionable tasks from the given text."),
    ("human", "Text:\n{input_text}\n\nReturn JSON in the described format: {format_instructions}")
]).partial(format_instructions=parser.get_format_instructions())

def extract_tasks_from_text(input_text: str) -> ExtractedTasks:
    messages = prompt.format_messages(input_text=input_text)
    response = llm.invoke(messages)
    return parser.parse(response.content)
