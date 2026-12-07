# dependencies.py
from fastapi import Header, HTTPException, Query

# 1. 分页依赖：用 Query 约束合法范围，防止传入负数或一次拉取过多数据
def get_pagination(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(10, ge=1, le=100, description="每页最多返回的条数"),
):
    return {"skip": skip, "limit": limit}


# 2. API Key 鉴权依赖：从 HTTP 请求头读取密钥并校验
def verify_api_key(x_api_key: str = Header(..., description="管理员 API Key")):
    if x_api_key != "secret-admin-key":
        raise HTTPException(status_code=401, detail="无效的 API Key，无权操作")
    return x_api_key