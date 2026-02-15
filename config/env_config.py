# 环境配置

import os
from config.global_config import RUN_MODE

# 基础配置
BASE_CONFIG = {
    # MQTT配置
    "MQTT": {
        "broker": "localhost",
        "port": 1883,
        "username": "admin",
        "password": "123456",
        "keepalive": 60
    },
    
    # Redis配置
    "REDIS": {
        "host": "localhost",
        "port": 6379,
        "db": 0,
        "password": None
    },
    
    # InfluxDB配置
    "INFLUXDB": {
        "host": "localhost",
        "port": 8086,
        "database": "priadt",
        "username": "admin",
        "password": "123456"
    },
    
    # MySQL配置
    "MYSQL": {
        "host": "localhost",
        "port": 3306,
        "database": "priadt",
        "username": "root",
        "password": "123456"
    },
    
    # API配置
    "API": {
        "host": "0.0.0.0",
        "port": 8000,
        "debug": False,
        "reload": False
    },
    
    # 传感器配置
    "SENSOR": {
        "collect_interval": 10,  # 采集间隔（秒）
        "retry_interval": 5,     # 重试间隔（秒）
        "max_retries": 3,        # 最大重试次数
        "timeout": 30            # 超时时间（秒）
    },
    
    # 模型配置
    "MODEL": {
        "batch_size": 32,
        "epochs": 50,
        "learning_rate": 0.001,
        "test_size": 0.2,
        "random_state": 42
    },
    
    # 仿真配置
    "SIMULATION": {
        "update_interval": 10,  # 更新间隔（秒）
        "quality": "high",      # 质量级别
        "window_size": [1200, 800]  # 窗口大小
    }
}

# 开发环境配置
DEVELOPMENT_CONFIG = {
    "MQTT": {
        "broker": "localhost",
        "port": 1883
    },
    "REDIS": {
        "host": "localhost"
    },
    "INFLUXDB": {
        "host": "localhost"
    },
    "MYSQL": {
        "host": "localhost"
    },
    "API": {
        "debug": True,
        "reload": True
    },
    "SENSOR": {
        "collect_interval": 5  # 开发环境缩短采集间隔
    }
}

# 测试环境配置
TESTING_CONFIG = {
    "MQTT": {
        "broker": "test-mqtt"
    },
    "REDIS": {
        "host": "test-redis",
        "db": 1
    },
    "INFLUXDB": {
        "host": "test-influxdb",
        "database": "priadt_test"
    },
    "MYSQL": {
        "host": "test-mysql",
        "database": "priadt_test"
    },
    "API": {
        "port": 8001
    }
}

# 生产环境配置
PRODUCTION_CONFIG = {
    "MQTT": {
        "broker": "mqtt-server",
        "username": os.getenv("MQTT_USER", "admin"),
        "password": os.getenv("MQTT_PASS", "123456")
    },
    "REDIS": {
        "host": "redis-server",
        "password": os.getenv("REDIS_PASS", None)
    },
    "INFLUXDB": {
        "host": "influxdb-server",
        "username": os.getenv("INFLUXDB_USER", "admin"),
        "password": os.getenv("INFLUXDB_PASS", "123456")
    },
    "MYSQL": {
        "host": "mysql-server",
        "username": os.getenv("MYSQL_USER", "root"),
        "password": os.getenv("MYSQL_PASS", "123456")
    },
    "API": {
        "port": int(os.getenv("API_PORT", "8000"))
    },
    "SENSOR": {
        "collect_interval": 10
    }
}

# 根据运行模式选择配置
ENV_CONFIG = BASE_CONFIG.copy()

if RUN_MODE == "development":
    for key, value in DEVELOPMENT_CONFIG.items():
        if key in ENV_CONFIG:
            ENV_CONFIG[key].update(value)
elif RUN_MODE == "testing":
    for key, value in TESTING_CONFIG.items():
        if key in ENV_CONFIG:
            ENV_CONFIG[key].update(value)
elif RUN_MODE == "production":
    for key, value in PRODUCTION_CONFIG.items():
        if key in ENV_CONFIG:
            ENV_CONFIG[key].update(value)

# 工具函数
def get_env_config(section, key=None, default=None):
    """
    获取环境配置
    :param section: 配置 section
    :param key: 配置键
    :param default: 默认值
    :return: 配置值
    """
    if section not in ENV_CONFIG:
        return default
    
    section_config = ENV_CONFIG[section]
    if key:
        return section_config.get(key, default)
    return section_config

def get_mqtt_config():
    """获取MQTT配置"""
    return get_env_config("MQTT")

def get_redis_config():
    """获取Redis配置"""
    return get_env_config("REDIS")

def get_influxdb_config():
    """获取InfluxDB配置"""
    return get_env_config("INFLUXDB")

def get_mysql_config():
    """获取MySQL配置"""
    return get_env_config("MYSQL")

def get_api_config():
    """获取API配置"""
    return get_env_config("API")

def get_sensor_config():
    """获取传感器配置"""
    return get_env_config("SENSOR")

def get_model_config():
    """获取模型配置"""
    return get_env_config("MODEL")

def get_simulation_config():
    """获取仿真配置"""
    return get_env_config("SIMULATION")

# 打印环境配置
def print_env_config():
    """打印环境配置"""
    print(f"当前环境: {RUN_MODE}")
    print("环境配置:")
    for section, config in ENV_CONFIG.items():
        print(f"  {section}:")
        for key, value in config.items():
            # 隐藏密码
            if key == "password" and value:
                value = "******"
            print(f"    {key}: {value}")

if __name__ == "__main__":
    print_env_config()
