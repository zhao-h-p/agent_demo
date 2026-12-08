from fastapi import FastAPI
from routers import tickets
from exceptions import register_exception_handlers
app = FastAPI(title = "智能工单系统")


register_exception_handlers(app)

app.include_router(tickets.router)





