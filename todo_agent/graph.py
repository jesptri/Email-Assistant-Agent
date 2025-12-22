from langgraph.graph import StateGraph, END
from state import TodoState
from agent import agent_llm
from tools import TOOLS_BY_NAME

def execute_tool(state: TodoState):
    """
    Execute the tool asked by the LLM and update the state
    """
    tool_call = state["tool_call"]
    tool_name = tool_call["name"]
    args = tool_call["args"]

    tool = TOOLS_BY_NAME[tool_name]
    result = tool.invoke(args)

    tasks = state["tasks"].copy()

    if tool_name == "add_task":
        tasks.append(result)

    elif tool_name == "complete_task":
        tasks = [
            t for t in tasks if result.lower() not in t.lower()
        ]

    return {
        "tasks": tasks, # liste mise à jour
        "response": format_response(tool_name, tasks, result),
        "tool_call": None
    }

def format_response(tool_name, tasks, result):
    if tool_name == "add_task":
        return f"Tâche ajoutée : {result}"

    if tool_name == "complete_task":
        return f"Tâche terminée : {result}"

    if tool_name == "list_tasks":
        if not tasks:
            return "Aucune tâche."
        return "Tes tâches :\n" + "\n".join(f"- {t}" for t in tasks)

    return "OK"

def route(state: TodoState):
    if state.get("tool_call"): # if tool_call exists, it goes to the "execute_tool" node
        return "execute_tool" 
    return END # if it does not exist, it ends

def build_graph():

    # initialize the graph
    builder = StateGraph(TodoState)

    # this node is to analyze the query and to decide which tool to call
    builder.add_node("agent_llm", agent_llm)

    # the node to execute the chosen tool
    builder.add_node("execute_tool", execute_tool)

    # the graph always starts with agent_llm
    builder.set_entry_point("agent_llm")

    # if route() returns either "execute_tool" or END, 
    builder.add_conditional_edges(
        "agent_llm" ,
        route,
        {
            "execute_tool": "execute_tool",
            END: END
        }
    )

    # after a tool execution the graph ends
    builder.add_edge("execute_tool", END)

    # return the compiled graph ready to be executed
    return builder.compile()