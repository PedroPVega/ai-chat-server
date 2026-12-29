from collections.abc import AsyncIterable

from fastapi import APIRouter
from fastapi.sse import EventSourceResponse, ServerSentEvent

from langchain.messages import HumanMessage

from src.agent import app_agent
from src.schemas import MessageRequest, MessageResponse

conv_router = APIRouter()

@conv_router.post("/message", response_model=MessageResponse)
async def message(request: MessageRequest):
    print("Handling '/message' request")

    human_message = HumanMessage(content = request.message)

    print("Invoking agent object...")
    ai_message, error = await app_agent.invoke_agent(
        human_message = human_message,
        conversation_id=request.conv_session_id
    )

    print("Inference with agent object complete, returning response...")
    response = MessageResponse(
        user_id=request.user_id,
        conv_session_id=request.conv_session_id,
        ai_message=ai_message.content,
        error=error
    )

    return response

# same service as above but with Server-Sent Event implementation
@conv_router.post("/message/2", response_model=MessageResponse, response_class=EventSourceResponse)
async def message(request: MessageRequest) -> AsyncIterable[ServerSentEvent]:
    print("Handling '/message/2' request")

    human_message = HumanMessage(content = request.message)

    print("Invoking agent object...")
    ai_message, error = await app_agent.invoke_agent(
        human_message = human_message,
        conversation_id=request.conv_session_id
    )

    print("Inference with agent object complete, yielding response...")
    response = MessageResponse(
        user_id=request.user_id,
        conv_session_id=request.conv_session_id,
        ai_message=ai_message.content,
        error=error
    )

    yield ServerSentEvent(data=response, event="stop")