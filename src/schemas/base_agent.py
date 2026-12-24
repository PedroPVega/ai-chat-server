from pydantic import BaseModel, ConfigDict

from langchain.messages import HumanMessage, AIMessage, AnyMessage
from langgraph.graph.state import CompiledStateGraph

from .graph_state import GraphState

class BaseAgent(BaseModel):
    """Centralized interface class for creating arbitrary agents"""
    model_config = ConfigDict(arbitrary_types_allowed=True)
    graph: CompiledStateGraph | None = None

    async def invoke_agent(self, conversation: list[AnyMessage], human_message: HumanMessage) -> tuple[AIMessage, str | None]:
        prompt = conversation
        prompt.append(human_message)
        i_state: GraphState = GraphState(messages=prompt)

        print("Invoking graph...")
        graph_response: GraphState = await self.graph.ainvoke(i_state)
        print("Graph invocation finished")
        ai_message: AIMessage = graph_response['messages'][-1]
        try:
            error: str | None = graph_response['error']
        except Exception as e:
            error: str | None = None
        return ai_message, error