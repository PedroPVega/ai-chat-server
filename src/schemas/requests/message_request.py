from pydantic import BaseModel, Field

class MessageRequest(BaseModel):
    user_id: str = Field(strict = True, default = "default")
    conv_session_id: str = Field(default = "default")
    message: str = Field(strict = True)