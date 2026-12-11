from fastapi import HTTPException,APIRouter,Depends
from schemas import TicketResponse,TicketStatusUpdate,Ticket
from dependencies import get_pagination,verify_api_key
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from models import Ticket as TicketModel

router = APIRouter(prefix = "/tickets",tags = ["工单管理"])

@router.patch("/{ticket_id}",response_model = TicketResponse)
async def update_ticket_status(
    ticket_id: int,
    update_data: TicketStatusUpdate,
    db:AsyncSession = Depends(get_db) 
):
    ticket = await db.get(TicketModel,ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail=f"工单{ticket_id}不存在")
    ticket.status = update_data.status
    await db.commit()
    await db.refresh(ticket)
    return ticket





# 3. 写一条记录进笔记本
@router.post("", response_model=TicketResponse)
async def create_ticket(
    ticket: Ticket,
    db: AsyncSession = Depends(get_db),
):
    # 1. 把前端表单数据装进数据库表模型（status 和 created_at 会由数据库自动填默认值）
    new_ticket = TicketModel(
        title=ticket.title,
        description=ticket.description,
        priority=ticket.priority,
    )
    # 2. 昨天的三连招：放暂存区 -> 提交落盘 -> 拉回自动生成的 id 和 created_at
    db.add(new_ticket)
    await db.commit()
    await db.refresh(new_ticket)
    return new_ticket

@router.get("", response_model=list[TicketResponse])
async def list_tickets(
    status: str | None = None,
    page: dict = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),  # 找管家 get_db 领一个本次请求专用的会话
):
    # 1. 拼基础语句：SELECT * FROM tickets
    stmt = select(TicketModel)

    # 2. 按状态筛选：翻译成 SQL 的 WHERE status = ...
    if status is not None:
        stmt = stmt.where(TicketModel.status == status)

    # 3. 分页：翻译成 SQL 的 OFFSET skip LIMIT limit
    stmt = stmt.offset(page["skip"]).limit(page["limit"])

    # 4. 发给 PostgreSQL 执行、拆包，转成列表返回
    result = await db.scalars(stmt)
    return result.all()

# 5. 按编号翻笔记本，找到就返回
@router.get("/{ticket_id}", response_model=TicketResponse)
async def get_ticket(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
):
    ticket = await db.get(TicketModel, ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail=f"工单{ticket_id}不存在")
    return ticket


@router.delete("/{ticket_id}", dependencies=[Depends(verify_api_key)])
async def delete_ticket(
    ticket_id: int,
    db:AsyncSession = Depends(get_db)
    ):
    ticket = await db.get(TicketModel,ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail=f"工单{ticket_id}不存在")
    await db.delete(ticket)
    await db.commit()
    return {"message":"删除成功"}

@router.put("/{ticket_id}",response_model=TicketResponse)
async def put_ticket(
    ticket_id:int,
    ticket: Ticket,
    db:AsyncSession = Depends(get_db)    
):
    new_ticket = await db.get(TicketModel,ticket_id)
    if new_ticket is None:
        raise HTTPException(status_code=404, detail=f"工单{ticket_id}不存在")
    new_ticket.title = ticket.title
    new_ticket.description = ticket.description
    new_ticket.priority = ticket.priority
    
    await db.commit()
    await db.refresh(new_ticket)
    return new_ticket

