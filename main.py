from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    id: int
    name: str

@app.get("/")
async def hello():
    return {"message": "我的第一个 FastAPI 接口跑通了！"}

@app.post("/users")
async def create_user(user: User):
    return {"msg": f"成功收到用户 {user.name}", "id": user.id}