from typing import Any

from pydantic import BaseModel, ConfigDict, Field

class MessageResponse(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    user_id: str = Field(strict = True, default = "default")
    conv_session_id: str = Field(default = "default")
    ai_message: str = Field(strict = True)
    error: str | dict[str, Any] | None = Field(default = None)