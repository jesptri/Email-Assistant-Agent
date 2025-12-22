from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, SystemMessage
from tools import TOOLS
from state import TodoState

llm = ChatMistralAI(
    model="mistral-lsmall-latest",
    temperature=0
)

def agent_llm(state: TodoState):
    system_prompt = (
        "Tu es un assistant To-Do.\n"
        "Tu dois TOUJOURS utiliser un tool.\n"
        "Outils : add_task, list_tasks, complete_task.\n"
        "Ne réponds jamais en texte libre si un tool est pertinent."
    )

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=state["user_input"])
    ] 

    response = llm.invoke(messages, tools=TOOLS)

    if response.tool_calls:
        return {"tool_call": response.tool_calls[0]}

    return {"response": response.content}