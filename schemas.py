from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class Ticket(BaseModel):
    title: str = Field(..., min_length=2, max_length=50)
    description: str | None = None              # 允许为空，跟数据库对齐
    priority: int = Field(default=2, ge=1, le=3)  # 改为 1~3 整数，默认 2，跟 SMALLINT 对齐


class TicketResponse(Ticket):
    id: int
    status: str
    created_at: datetime                        # 补上数据库自动生成的创建时间

    # 关键开关：允许 Pydantic 直接读取 SQLAlchemy 对象的属性（如 t.id、t.title）
    model_config = ConfigDict(from_attributes=True)


class TicketStatusUpdate(BaseModel):
    status: Literal["open", "in_progress", "closed"]