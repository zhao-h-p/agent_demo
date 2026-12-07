from pydantic import BaseModel,Field
from typing import Literal


# 1. 规定表单长什么样（和昨天的 class User 一模一样）
class Ticket(BaseModel):
    title: str = Field(...,min_length=2,max_length=50)
    description: str = Field(...,min_length=1)
    priority: Literal["low","medium","high"] = "medium"

class TicketResponse(Ticket):
    id: int
    status: str

class TicketStatusUpdate(BaseModel):
    status: Literal["open", "in_progress", "closed"]