from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage, AIMessage, AnyMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from src.schemas import GraphState, create_lm, create_google_lm

def build_graph():
    """Method that defines and compiles the graph for the app's agent.
        
    Returns:
        A compiled state graph."""

    lang_model: ChatOpenAI = create_lm()
    # lang_model: ChatGoogleGenerativeAI = create_google_lm()

    async def thinking_node(state: GraphState):
        try:
            inf_response = await lang_model.ainvoke(state['messages'])
            ai_message: AIMessage
            if isinstance(lang_model, ChatGoogleGenerativeAI):
                ai_message: AIMessage = inf_response
            else:
                print(f"client response : {inf_response.content}")
                ai_message: AIMessage = inf_response.content
            state['messages'].append(ai_message)
        except Exception as e:
            print(f"Error during model inference : {e}")
            state["error"] = str(e)
            state['messages'].append(AIMessage(content = "fallback ai message"))
            return state

        return state

    graph: StateGraph = StateGraph(state_schema = GraphState)
    graph.add_node("thinking_node", thinking_node)

    graph.add_edge(START, "thinking_node")
    graph.add_edge("thinking_node", END)

    compiled_graph = graph.compile()

    return compiled_graph

