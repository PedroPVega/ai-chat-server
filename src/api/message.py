from fastapi import APIRouter

from langchain.messages import HumanMessage, AIMessage

from src.agent import app_agent
from src.schemas import MessageRequest, MessageResponse

conv_router = APIRouter()

@conv_router.post("/message", response_model=MessageResponse)
async def message(request: MessageRequest):
    print("Handling '/message' endpoint request")

    human_message = HumanMessage(content = request.message)

    ai_message, error = await app_agent.invoke_agent(
        conversation = [],
        human_message = human_message
    )

    response = MessageResponse(
        user_id=request.user_id,
        conv_session_id=request.conv_session_id,
        ai_message=ai_message,
        error=error
    )

    return response

