# API模块初始化
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from priadt.app_layer.backend.api.endpoints import router
from priadt.common.log_utils import get_logger

# 创建日志记录器
logger = get_logger(__name__)

# 创建FastAPI应用
app = FastAPI(
    title="PRIADT System API",
    description="珠三角地区淡水养殖数字孪生系统API",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该设置具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(router, prefix="/api")

# 根路径
@app.get("/")
def root():
    """根路径"""
    return {
        "message": "Welcome to PRIADT System API",
        "version": "1.0.0",
        "docs": "/api/docs"
    }

# 启动事件
@app.on_event("startup")
async def startup_event():
    """启动事件"""
    logger.info("PRIADT System API starting up...")
    # 这里可以添加启动时的初始化逻辑

# 关闭事件
@app.on_event("shutdown")
async def shutdown_event():
    """关闭事件"""
    logger.info("PRIADT System API shutting down...")
    # 这里可以添加关闭时的清理逻辑

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "priadt.app_layer.backend.api:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )