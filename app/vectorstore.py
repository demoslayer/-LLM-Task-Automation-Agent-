from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from .config import settings

embeddings = OpenAIEmbeddings(api_key=settings.openai_api_key)

def get_task_vectorstore():
    return Chroma(
        collection_name="tasks",
        embedding_function=embeddings,
        persist_directory=settings.chroma_dir,
    )
