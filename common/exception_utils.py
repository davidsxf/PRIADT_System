from common.log_utils import get_logger
import traceback

logger = get_logger()

class PRIADTException(Exception):
    """PRIADT系统基础异常类"""
    def __init__(self, message, error_code=500, level="error"):
        """
        初始化异常
        :param message: 异常消息
        :param error_code: 错误码
        :param level: 日志级别 (debug, info, warning, error, critical)
        """
        self.message = message
        self.error_code = error_code
        self.level = level
        super().__init__(self.message)

class DataCollectionException(PRIADTException):
    """数据采集异常"""
    def __init__(self, message, error_code=400):
        super().__init__(message, error_code, "error")

class DataProcessException(PRIADTException):
    """数据处理异常"""
    def __init__(self, message, error_code=400):
        super().__init__(message, error_code, "error")

class DataStorageException(PRIADTException):
    """数据存储异常"""
    def __init__(self, message, error_code=500):
        super().__init__(message, error_code, "error")

class ModelException(PRIADTException):
    """模型异常"""
    def __init__(self, message, error_code=500):
        super().__init__(message, error_code, "error")

class SimulationException(PRIADTException):
    """仿真异常"""
    def __init__(self, message, error_code=500):
        super().__init__(message, error_code, "error")

class AppException(PRIADTException):
    """应用异常"""
    def __init__(self, message, error_code=400):
        super().__init__(message, error_code, "error")

class ConfigException(PRIADTException):
    """配置异常"""
    def __init__(self, message, error_code=400):
        super().__init__(message, error_code, "warning")

class NetworkException(PRIADTException):
    """网络异常"""
    def __init__(self, message, error_code=503):
        super().__init__(message, error_code, "error")

# 异常处理装饰器
def exception_handler(func):
    """
    异常处理装饰器
    :param func: 被装饰的函数
    :return: 包装后的函数
    """
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except PRIADTException as e:
            # 处理自定义异常
            log_method = getattr(logger, e.level)
            log_method(f"{func.__name__} 异常: {e.message}, 错误码: {e.error_code}")
            return {
                "code": e.error_code,
                "message": e.message,
                "data": None
            }
        except Exception as e:
            # 处理其他异常
            logger.error(f"{func.__name__} 未知异常: {str(e)}")
            logger.error(traceback.format_exc())
            return {
                "code": 500,
                "message": f"系统内部错误: {str(e)}",
                "data": None
            }
    return wrapper

# 上下文管理器
def exception_context(operation_name):
    """
    异常处理上下文管理器
    :param operation_name: 操作名称
    :return: 上下文管理器
    """
    class ExceptionContext:
        def __enter__(self):
            return self
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            if exc_type:
                if issubclass(exc_type, PRIADTException):
                    log_method = getattr(logger, exc_val.level)
                    log_method(f"{operation_name} 异常: {exc_val.message}")
                else:
                    logger.error(f"{operation_name} 未知异常: {str(exc_val)}")
                    logger.error(traceback.format_exc())
                return True
            return False
    
    return ExceptionContext()

# 工具函数
def raise_data_collection_error(message):
    """抛出数据采集异常"""
    raise DataCollectionException(message)

def raise_data_process_error(message):
    """抛出数据处理异常"""
    raise DataProcessException(message)

def raise_data_storage_error(message):
    """抛出数据存储异常"""
    raise DataStorageException(message)

def raise_model_error(message):
    """抛出模型异常"""
    raise ModelException(message)

def raise_simulation_error(message):
    """抛出仿真异常"""
    raise SimulationException(message)

def raise_app_error(message):
    """抛出应用异常"""
    raise AppException(message)

def raise_config_error(message):
    """抛出配置异常"""
    raise ConfigException(message)

def raise_network_error(message):
    """抛出网络异常"""
    raise NetworkException(message)

# 示例使用
if __name__ == "__main__":
    # 测试异常处理装饰器
    @exception_handler
    def test_function():
        raise_data_collection_error("测试数据采集异常")
    
    result = test_function()
    print(f"装饰器测试结果: {result}")
    
    # 测试上下文管理器
    with exception_context("测试操作"):
        raise_model_error("测试模型异常")
    
    print("上下文管理器测试完成")
