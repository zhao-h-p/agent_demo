from datetime import datetime
from sqlalchemy import DateTime,SmallInteger,String,Text,func
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column

class Base(DeclarativeBase):
    pass

class Ticket(Base):
    __tablename__ = "tickets"

    id:Mapped[int] = mapped_column(primary_key=True)
    title:Mapped[str] = mapped_column(String(100))
    description: Mapped[str|None] = mapped_column(Text,default=None)
    status:Mapped[str] = mapped_column(String(20),default="open")
    priority:Mapped[int]  = mapped_column(SmallInteger,default=2)
    created_at:Mapped[datetime] = mapped_column(
        DateTime(timezone=True),server_default=func.now()
    )