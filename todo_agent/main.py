from graph import build_graph
from state import TodoState

def main():
    graph = build_graph()

    state: TodoState = {
        "user_input": "",
        "tasks": [],
        "tool_call": None,
        "response": ""
    }

    while True:
        user_input = input("> ")
        if user_input.lower() == "exit":
            break

        state["user_input"] = user_input
        state = graph.invoke(state)
        print(state["response"])

if __name__ == "__main__":
    main()