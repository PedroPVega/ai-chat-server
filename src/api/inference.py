from fastapi import APIRouter

from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
# from langchain_google_genai import ChatGoogleGenerativeAI

from src.schemas import MessageResponse, create_lm #, create_google_lm()

inf_router = APIRouter()

@inf_router.post("/chat")
async def chat_inference(query: str):
    print("Handling '/chat' request")
    model_language: ChatOpenAI = create_lm()
    # model_language: ChatGoogleGenerativeAI = create_google_lm()

    print("Client for inference created, invoking chat openai...")
    prompt = HumanMessage(content = query)
    response = await model_language.ainvoke([prompt])

    print(f"Returning response...")
    response: MessageResponse = MessageResponse(ai_message=response.content)
    return response