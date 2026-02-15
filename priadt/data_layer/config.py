# 数据层配置

from config.env_config import get_env_config

# 传感器配置
SENSOR_CONFIG = get_env_config("SENSOR")

# MQTT配置
MQTT_CONFIG = get_env_config("MQTT")

# Redis配置
REDIS_CONFIG = get_env_config("REDIS")

# InfluxDB配置
INFLUXDB_CONFIG = get_env_config("INFLUXDB")

# MySQL配置
MYSQL_CONFIG = get_env_config("MYSQL")

# 数据采集配置
DATA_COLLECT_CONFIG = {
    "collect_interval": SENSOR_CONFIG.get("collect_interval", 10),
    "retry_interval": SENSOR_CONFIG.get("retry_interval", 5),
    "max_retries": SENSOR_CONFIG.get("max_retries", 3),
    "timeout": SENSOR_CONFIG.get("timeout", 30),
    "batch_size": 100,  # 批量处理大小
    "queue_size": 1000  # 队列大小
}

# 数据预处理配置
DATA_PREPROCESS_CONFIG = {
    "window_size": 24,  # 滑动窗口大小
    "sigma_threshold": 3,  # 异常值检测阈值（3σ原则）
    "interpolate_method": "linear",  # 缺失值插值方法
    "normalize_method": "z-score",  # 归一化方法
    "min_sample_size": 10  # 最小样本量
}

# 数据存储配置
DATA_STORAGE_CONFIG = {
    "redis_expire": 3600,  # Redis过期时间（秒）
    "influxdb_retention": "30d",  # InfluxDB数据保留时间
    "mysql_batch_insert": 100,  # MySQL批量插入大小
    "backup_interval": 3600,  # 备份间隔（秒）
    "max_storage_size": 1073741824  # 最大存储大小（1GB）
}

# 串口配置
SERIAL_CONFIG = {
    "baudrate": 9600,
    "timeout": 1,
    "bytesize": 8,
    "parity": "N",
    "stopbits": 1
}

# MQTT主题配置
MQTT_TOPICS = {
    "sensor_data": "aquaculture/sensor/data",
    "device_control": "aquaculture/device/control",
    "system_status": "aquaculture/system/status",
    "alert": "aquaculture/alert"
}

# Redis键配置
REDIS_KEYS = {
    "sensor_data": "sensor:{node_id}:data",
    "sensor_last": "sensor:{node_id}:last",
    "device_status": "device:{device_id}:status",
    "system_status": "system:status",
    "alert_queue": "alert:queue"
}

# 数据字段配置
DATA_FIELDS = {
    "water_quality": ["ph", "dissolved_oxygen", "temperature", "ammonia_nitrogen", "turbidity"],
    "environment": ["air_temperature", "air_humidity", "light_intensity", "wind_speed"],
    "biology": ["fish_behavior", "growth_rate", "feeding_status"],
    "device": ["status", "power", "runtime", "error_code"]
}

# 工具函数
def get_data_collect_config():
    """获取数据采集配置"""
    return DATA_COLLECT_CONFIG

def get_data_preprocess_config():
    """获取数据预处理配置"""
    return DATA_PREPROCESS_CONFIG

def get_data_storage_config():
    """获取数据存储配置"""
    return DATA_STORAGE_CONFIG

def get_serial_config():
    """获取串口配置"""
    return SERIAL_CONFIG

def get_mqtt_topics():
    """获取MQTT主题配置"""
    return MQTT_TOPICS

def get_redis_keys():
    """获取Redis键配置"""
    return REDIS_KEYS

def get_data_fields():
    """获取数据字段配置"""
    return DATA_FIELDS

# 打印数据层配置
def print_data_layer_config():
    """打印数据层配置"""
    print("数据层配置:")
    print(f"  数据采集配置: {DATA_COLLECT_CONFIG}")
    print(f"  数据预处理配置: {DATA_PREPROCESS_CONFIG}")
    print(f"  数据存储配置: {DATA_STORAGE_CONFIG}")
    print(f"  串口配置: {SERIAL_CONFIG}")
    print(f"  MQTT主题: {MQTT_TOPICS}")
    print(f"  Redis键: {REDIS_KEYS}")
    print(f"  数据字段: {DATA_FIELDS}")

if __name__ == "__main__":
    print_data_layer_config()
