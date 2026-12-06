from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from typing import Literal

app = FastAPI(title = "初识API")

# 1. 规定表单长什么样（和昨天的 class User 一模一样）
class Ticket(BaseModel):
    title: str = Field(...,min_length=2,max_length=50)
    description: str = Field(...,min_length=1)
    priority: Literal["low","medium","high"] = "medium"

# 2. 一个普通的空列表，当临时笔记本用
fake_db = []

# 3. 写一条记录进笔记本
@app.post("/tickets")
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

# 4. 把笔记本里所有记录都交出去
@app.get("/tickets")
async def list_tickets():
    return fake_db

# 5. 按编号翻笔记本，找到就返回
@app.get("/tickets/{ticket_id}")
async def get_ticket(ticket_id: int):
    for item in fake_db:
        if item["id"] == ticket_id:
            return item
    raise HTTPException(status_code=404,detail =f"工单{ticket_id}不存在")

@app.delete("/tickets/{ticket_id}")
async def delete_ticket(ticket_id:int):
    for item in fake_db:
        if item["id"] == ticket_id:
            fake_db.remove(item)
            return {"message": "删除成功"}
    raise HTTPException(status_code=404,detail =f"工单{ticket_id}不存在")

@app.put("/tickets/{ticket_id}")
async def put_ticket(ticket_id:int,ticket: Ticket):
    for item in fake_db:
        if item["id"] == ticket_id:
            item["title"] = ticket.title
            item["description"] = ticket.description
            item["priority"] = ticket.priority
            return{"message":"修改成功"}
    raise HTTPException(status_code=404,detail =f"工单{ticket_id}不存在")
