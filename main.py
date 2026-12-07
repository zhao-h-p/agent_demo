from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from typing import Literal
from routers import tickets

app = FastAPI(title = "初识API")

app.include_router(tickets.router)





