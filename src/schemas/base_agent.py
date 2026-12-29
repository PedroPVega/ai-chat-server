from pydantic import BaseModel, ConfigDict

# LangChain's imports
from langchain.messages import HumanMessage, AIMessage, AnyMessage

# LangGraph's imports
from langgraph.types import StateSnapshot
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.state import CompiledStateGraph

from .graph_state import GraphState

class BaseAgent(BaseModel):
    """Centralized interface class that handles session to session inference with the agent and conversation management."""
    model_config = ConfigDict(arbitrary_types_allowed=True)
    graph: CompiledStateGraph | None = None
    memory: InMemorySaver

    async def invoke_agent(self, human_message: HumanMessage, conversation_id: str) -> tuple[AIMessage, str | None]:
        graph_config: dict = {"configurable":{"thread_id": conversation_id}}

        last_snapshot: StateSnapshot = self.graph.get_state(config=graph_config)
        conv_history = last_snapshot.values.get('messages')
        if conv_history:
            prompt = conv_history.copy()
            prompt.append(human_message)
        else:
            prompt = [human_message]

        i_state: GraphState = GraphState(messages=prompt)

        print("Invoking graph...")
        graph_response: GraphState = await self.graph.ainvoke(i_state, config=graph_config)
        print("Graph invocation finished")
        ai_message: AIMessage = graph_response['messages'][-1]
        try:
            error: str | None = graph_response['error']
        except Exception as e:
            error: str | None = None
        return ai_message, error