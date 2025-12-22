from langchain_core.tools import tool

@tool
def add_task(task: str) -> str:
    """Adds."""
    return task

@tool
def list_tasks() -> str:
    """Returns."""
    return "LIST_TASKS"

@tool
def complete_task(task: str) -> str:
    """Complets."""
    return task

TOOLS = [add_task, list_tasks, complete_task]
TOOLS_BY_NAME = {tool.name: tool for tool in TOOLS}
