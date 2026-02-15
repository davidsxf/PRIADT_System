import redis
import json
import time
from common.log_utils import get_logger

logger = get_logger()

class RedisClient:
    """Redis客户端封装"""
    
    def __init__(self, host='localhost', port=6379, db=0, password=None):
        """
        初始化Redis客户端
        :param host: Redis主机地址
        :param port: Redis端口
        :param db: 数据库编号
        :param password: 密码
        """
        self.host = host
        self.port = port
        self.db = db
        self.password = password
        self.client = None
        self.connected = False
    
    def connect(self):
        """连接到Redis"""
        try:
            self.client = redis.Redis(
                host=self.host,
                port=self.port,
                db=self.db,
                password=self.password,
                decode_responses=True,
                socket_connect_timeout=5,
                socket_timeout=5
            )
            # 测试连接
            self.client.ping()
            self.connected = True
            logger.info(f"Redis连接成功: {self.host}:{self.port}, db={self.db}")
            return True
        except Exception as e:
            logger.error(f"Redis连接失败: {e}")
            self.connected = False
            return False
    
    def set(self, key, value, expire=None):
        """
        设置键值对
        :param key: 键
        :param value: 值（支持字典自动转JSON）
        :param expire: 过期时间（秒）
        :return: 是否设置成功
        """
        try:
            if not self.client or not self.connected:
                logger.error("Redis客户端未连接")
                return False
            
            # 如果value是字典，转换为JSON
            if isinstance(value, dict):
                value = json.dumps(value, ensure_ascii=False)
            elif not isinstance(value, str):
                value = str(value)
            
            if expire:
                result = self.client.setex(key, expire, value)
            else:
                result = self.client.set(key, value)
            
            logger.debug(f"Redis设置成功: {key} = {value}")
            return result
        except Exception as e:
            logger.error(f"Redis设置失败: {e}")
            return False
    
    def get(self, key):
        """
        获取值
        :param key: 键
        :return: 值（如果是JSON字符串，自动转换为字典）
        """
        try:
            if not self.client or not self.connected:
                logger.error("Redis客户端未连接")
                return None
            
            value = self.client.get(key)
            if value:
                # 尝试转换为字典
                try:
                    return json.loads(value)
                except (json.JSONDecodeError, TypeError):
                    return value
            return None
        except Exception as e:
            logger.error(f"Redis获取失败: {e}")
            return None
    
    def delete(self, key):
        """
        删除键
        :param key: 键
        :return: 是否删除成功
        """
        try:
            if not self.client or not self.connected:
                logger.error("Redis客户端未连接")
                return False
            
            result = self.client.delete(key)
            logger.debug(f"Redis删除成功: {key}")
            return result > 0
        except Exception as e:
            logger.error(f"Redis删除失败: {e}")
            return False
    
    def exists(self, key):
        """
        检查键是否存在
        :param key: 键
        :return: 是否存在
        """
        try:
            if not self.client or not self.connected:
                logger.error("Redis客户端未连接")
                return False
            
            return self.client.exists(key) > 0
        except Exception as e:
            logger.error(f"Redis检查失败: {e}")
            return False
    
    def keys(self, pattern='*'):
        """
        查找匹配的键
        :param pattern: 匹配模式
        :return: 键列表
        """
        try:
            if not self.client or not self.connected:
                logger.error("Redis客户端未连接")
                return []
            
            return self.client.keys(pattern)
        except Exception as e:
            logger.error(f"Redis查找键失败: {e}")
            return []
    
    def hset(self, name, key, value):
        """
        设置哈希表字段
        :param name: 哈希表名称
        :param key: 字段名
        :param value: 值
        :return: 是否设置成功
        """
        try:
            if not self.client or not self.connected:
                logger.error("Redis客户端未连接")
                return False
            
            result = self.client.hset(name, key, value)
            logger.debug(f"Redis哈希设置成功: {name}[{key}] = {value}")
            return result
        except Exception as e:
            logger.error(f"Redis哈希设置失败: {e}")
            return False
    
    def hget(self, name, key):
        """
        获取哈希表字段
        :param name: 哈希表名称
        :param key: 字段名
        :return: 值
        """
        try:
            if not self.client or not self.connected:
                logger.error("Redis客户端未连接")
                return None
            
            return self.client.hget(name, key)
        except Exception as e:
            logger.error(f"Redis哈希获取失败: {e}")
            return None
    
    def hgetall(self, name):
        """
        获取哈希表所有字段
        :param name: 哈希表名称
        :return: 字段值字典
        """
        try:
            if not self.client or not self.connected:
                logger.error("Redis客户端未连接")
                return {}
            
            return self.client.hgetall(name)
        except Exception as e:
            logger.error(f"Redis哈希获取失败: {e}")
            return {}
    
    def close(self):
        """关闭连接"""
        try:
            if self.client:
                self.client.close()
                self.connected = False
                logger.info("Redis连接已关闭")
        except Exception as e:
            logger.error(f"Redis关闭失败: {e}")

# 工具函数
def init_redis_client(host='localhost', port=6379, db=0, password=None):
    """
    初始化Redis客户端
    :return: RedisClient实例
    """
    client = RedisClient(host, port, db, password)
    client.connect()
    return client

# 示例使用
if __name__ == "__main__":
    # 创建Redis客户端
    redis_client = init_redis_client(
        host="localhost",
        port=6379,
        db=0,
        password=None
    )
    
    # 测试字符串操作
    redis_client.set("test_key", "test_value", expire=60)
    value = redis_client.get("test_key")
    print(f"获取值: {value}")
    
    # 测试字典操作
    test_data = {
        "name": "测试设备",
        "value": 123.45,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }
    redis_client.set("test_dict", test_data, expire=60)
    dict_value = redis_client.get("test_dict")
    print(f"获取字典: {dict_value}")
    
    # 测试哈希操作
    redis_client.hset("test_hash", "field1", "value1")
    redis_client.hset("test_hash", "field2", "value2")
    hash_value = redis_client.hgetall("test_hash")
    print(f"获取哈希: {hash_value}")
    
    # 关闭连接
    redis_client.close()
