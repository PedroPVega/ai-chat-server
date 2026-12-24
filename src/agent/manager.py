from .graph import build_graph
from src.schemas import BaseAgent

_base_graph = build_graph()
print("graph for agent compiled!")
app_agent = BaseAgent(graph=_base_graph)