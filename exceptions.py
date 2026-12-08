import traceback
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException


def register_exception_handlers(app: FastAPI):
    # 1. 捕获所有 HTTP 异常（包括你主动 raise 的和路由找不到的 404）
    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "code": exc.status_code,
                "message": exc.detail,
                "data": None,
            },
        )

    # 2. 捕获 Pydantic 参数校验异常（422）
    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        # 提取第一条最直观的报错信息，避免把复杂的底层结构直接丢给前端
        first_error = exc.errors()[0]
        field = " -> ".join(str(loc) for loc in first_error["loc"])
        msg = f"参数校验失败 [{field}]: {first_error['msg']}"
        return JSONResponse(
            status_code=422,
            content={
                "code": 422,
                "message": msg,
                "data": None,
            },
        )

    # 3. 兜底捕获所有未预料的未知异常（500）
    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        # 在服务端终端打印完整报错堆栈，方便后端自己排查 Bug
        print(f"未捕获的系统异常: {request.url}")
        traceback.print_exc()
        # 但返回给前端的必须是脱敏后的友好提示，绝不暴露源码路径或数据库信息
        return JSONResponse(
            status_code=500,
            content={
                "code": 500,
                "message": "服务器内部错误，请稍后重试",
                "data": None,
            },
        )