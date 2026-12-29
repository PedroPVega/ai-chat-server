from .graph import build_graph
from src.schemas import BaseAgent
from langgraph.checkpoint.memory import InMemorySaver

_app_conv_db = InMemorySaver()
_base_graph = build_graph(memory=_app_conv_db)

app_agent = BaseAgent(graph=_base_graph, memory=_app_conv_db)