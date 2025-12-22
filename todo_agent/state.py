from typing import TypedDict, List, Optional

class TodoState(TypedDict):
    user_input: str
    tasks: List[str]
    tool_call: Optional[dict]
    response: str