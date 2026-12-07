from fastapi import HTTPException,APIRouter,Depends
from schemas import TicketResponse,TicketStatusUpdate,Ticket
from dependencies import get_pagination,verify_api_key

router = APIRouter(prefix = "/tickets",tags = ["工单管理"])

@router.patch("/{ticket_id}",response_model = TicketResponse)
async def update_ticket_status(ticket_id: int, update_data: TicketStatusUpdate):
    for item in fake_db:
        if item["id"] == ticket_id:
            item["status"] = update_data.status
            return item
    raise HTTPException(status_code=404, detail="未找到该工单")


# 2. 一个普通的空列表，当临时笔记本用
fake_db = []

# 3. 写一条记录进笔记本
@router.post("",response_model=TicketResponse)
async def create_ticket(ticket: Ticket):
    new_item = {
        "id": len(fake_db) + 1,
        "title": ticket.title,
        "description": ticket.description,
        "status": "open",
        "priority": ticket.priority
    }
    fake_db.append(new_item)
    return new_item

# # 4. 把笔记本里所有记录都交出去
# @app.get("/tickets")
# async def list_tickets():
#     return fake_db

@router.get("", response_model=list[TicketResponse])
async def list_tickets(
    status: str | None = None,
    page: dict = Depends(get_pagination),
):
    # 1. 先按状态筛选
    result = fake_db
    if status is not None:
        result = [item for item in fake_db if item["status"] == status]

    # 2. 再按 skip 和 limit 切片分页（例如 skip=1, limit=2 -> 取 result[1:3]）
    start = page["skip"]
    end = start + page["limit"]
    return result[start:end]

# 5. 按编号翻笔记本，找到就返回
@router.get("/{ticket_id}",response_model=TicketResponse)
async def get_ticket(ticket_id: int):
    for item in fake_db:
        if item["id"] == ticket_id:
            return item
    raise HTTPException(status_code=404,detail =f"工单{ticket_id}不存在")

@router.delete("/{ticket_id}", dependencies=[Depends(verify_api_key)])
async def delete_ticket(ticket_id: int):
    # 你原来的删除和 404 代码保持不变
    for item in fake_db:
        if item["id"] == ticket_id:
            fake_db.remove(item)
            return {"message": "删除成功"}
    raise HTTPException(status_code=404, detail=f"工单{ticket_id}不存在")

@router.put("/{ticket_id}",response_model=TicketResponse)
async def put_ticket(ticket_id:int,ticket: Ticket):
    for item in fake_db:
        if item["id"] == ticket_id:
            item["title"] = ticket.title
            item["description"] = ticket.description
            item["priority"] = ticket.priority
            return item
    raise HTTPException(status_code=404,detail =f"工单{ticket_id}不存在")

