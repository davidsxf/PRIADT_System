import loguru
import os
from datetime import datetime

# 确保日志目录存在
log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs')
os.makedirs(log_dir, exist_ok=True)

# 配置日志格式
log_format = "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | <level>{message}</level>"

# 创建日志记录器
logger = loguru.logger

# 移除默认的控制台输出
logger.remove()

# 添加控制台输出
logger.add(
    sink=lambda msg: print(msg, end=""),
    format=log_format,
    level="INFO"
)

# 添加文件输出（按天滚动）
logger.add(
    sink=os.path.join(log_dir, "{time:YYYY-MM-DD}_system.log"),
    format=log_format,
    level="INFO",
    rotation="00:00",
    retention="7 days",
    encoding="utf-8"
)

# 添加错误日志文件
logger.add(
    sink=os.path.join(log_dir, "{time:YYYY-MM-DD}_error.log"),
    format=log_format,
    level="ERROR",
    rotation="00:00",
    retention="30 days",
    encoding="utf-8"
)

# 日志工具函数
def get_logger():
    """获取日志记录器实例"""
    return logger

# 示例使用
if __name__ == "__main__":
    logger.info("系统启动")
    logger.warning("测试警告")
    logger.error("测试错误")
    logger.debug("测试调试信息")
