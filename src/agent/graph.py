# LangGraph's imports
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

# LangChain's imports
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage, AIMessage, AnyMessage
from langchain_google_genai import ChatGoogleGenerativeAI

# Langfuse imports
from langfuse.langchain import CallbackHandler

from src.schemas import GraphState, create_lm, create_google_lm

def build_graph(memory: InMemorySaver):
    """Method that defines and compiles the graph for the app's agent.
        
    Returns:
        A compiled state graph."""

    langfuse_handler = CallbackHandler()
    lang_model: ChatOpenAI = create_lm()
    # lang_model: ChatGoogleGenerativeAI = create_google_lm()

    async def thinking_node(state: GraphState):
        """Node for agent thinking.
        
        Returns:
            Updated state for next node or inference termination."""
        try:
            langfuse_config = {"callbacks": [langfuse_handler]}
            inf_response = await lang_model.ainvoke(state['messages'], config=langfuse_config)
            ai_message: AIMessage
            
            if isinstance(lang_model, ChatGoogleGenerativeAI):
                ai_message: AIMessage = inf_response
            else: # Assume response in chatopenai format
                print(f"Model inference complete. Returning AIMessage")
                ai_message: AIMessage = AIMessage(content = inf_response.content)
            state['messages'].append(ai_message)
        except Exception as e:
            print(f"Error during model inference. Returning fallback AIMessage...")
            state["error"] = str(e)
            state['messages'].append(AIMessage(content = "fallback ai message"))
            return state

        return state

    graph: StateGraph = StateGraph(state_schema = GraphState)
    graph.add_node("thinking_node", thinking_node)

    graph.add_edge(START, "thinking_node")
    graph.add_edge("thinking_node", END)

    print("Compiling agent graph")
    compiled_graph = graph.compile(checkpointer=memory)

    return compiled_graph

