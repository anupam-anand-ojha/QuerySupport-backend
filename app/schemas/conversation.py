from pydantic import BaseModel, Field
from typing import Literal


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1)


class ConversationCreate(BaseModel):
    customer_email: str
    message: str = Field(min_length=1, max_length=2000)


class ConversationMessageCreate(BaseModel):
    message: str = Field(min_length=1, max_length=2000)