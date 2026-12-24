from typing import TypedDict

from langchain.messages import AnyMessage

class GraphState(TypedDict):
    messages: list[AnyMessage]
    error: str | None
    
    def __init__(self):
        self.messages = []
        self.error = None