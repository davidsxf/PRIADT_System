# 系统全局配置

# 系统基本信息
SYSTEM_NAME = "珠水智养·数字孪生系统"
SYSTEM_CODE = "PRIADT"
SYSTEM_VERSION = "1.0.0"

# Python版本要求
PYTHON_VERSION_REQUIRED = "3.9.x"

# 运行模式
RUN_MODE = "development"  # development, testing, production

# 时区设置
TIMEZONE = "Asia/Shanghai"

# 编码设置
ENCODING = "utf-8"

# 日志配置
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_DIR = "logs"
LOG_ROTATION = "00:00"
LOG_RETENTION = "7 days"

# 网络配置
DEFAULT_PORT = 8000
MAX_CONNECTIONS = 1000

# 数据配置
DATA_DIR = "data"
TEMP_DIR = "temp"

# 模型配置
MODEL_DIR = "priadt/model_layer/model_storage"
MODEL_UPDATE_INTERVAL = 7  # 模型自动更新间隔（天）

# 仿真配置
SIMULATION_UPDATE_INTERVAL = 10  # 仿真更新间隔（秒）
SIMULATION_QUALITY = "high"  # low, medium, high

# 安全配置
SECRET_KEY = "your-secret-key-here"
API_KEY_EXPIRY = 3600  # API密钥过期时间（秒）

# 性能配置
MAX_WORKERS = 4
TIMEOUT = 30  # 超时时间（秒）

# 调试配置
DEBUG = RUN_MODE == "development"
VERBOSE = DEBUG

# 工具函数
def get_config(key, default=None):
    """
    获取配置值
    :param key: 配置键
    :param default: 默认值
    :return: 配置值
    """
    return globals().get(key, default)

def is_development():
    """是否为开发环境"""
    return RUN_MODE == "development"

def is_production():
    """是否为生产环境"""
    return RUN_MODE == "production"

def is_testing():
    """是否为测试环境"""
    return RUN_MODE == "testing"

# 打印配置信息
def print_config():
    """打印配置信息"""
    config_info = {
        "系统名称": SYSTEM_NAME,
        "系统版本": SYSTEM_VERSION,
        "运行模式": RUN_MODE,
        "Python版本要求": PYTHON_VERSION_REQUIRED,
        "日志级别": LOG_LEVEL,
        "调试模式": DEBUG
    }
    for key, value in config_info.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    print_config()
