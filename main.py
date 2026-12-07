from fastapi import FastAPI
from routers import tickets

app = FastAPI(title = "初识API")

app.include_router(tickets.router)





