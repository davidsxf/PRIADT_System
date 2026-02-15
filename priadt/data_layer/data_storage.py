# 数据存储模块

import json
import time
import pandas as pd
from datetime import datetime
from common.log_utils import get_logger
from common.redis_utils import init_redis_client
from common.exception_utils import raise_data_storage_error
from priadt.data_layer.config import (
    REDIS_CONFIG, INFLUXDB_CONFIG, MYSQL_CONFIG,
    DATA_STORAGE_CONFIG, REDIS_KEYS
)

logger = get_logger()

class DataStorage:
    """数据存储管理"""
    
    def __init__(self):
        """初始化数据存储"""
        self.redis_client = None
        self.influxdb_client = None
        self.mysql_client = None
        self.running = False
    
    def init_redis(self):
        """初始化Redis客户端"""
        try:
            self.redis_client = init_redis_client(
                host=REDIS_CONFIG['host'],
                port=REDIS_CONFIG['port'],
                db=REDIS_CONFIG['db'],
                password=REDIS_CONFIG['password']
            )
            logger.info("Redis初始化成功")
            return True
        except Exception as e:
            logger.error(f"Redis初始化失败: {e}")
            return False
    
    def init_influxdb(self):
        """初始化InfluxDB客户端"""
        try:
            from influxdb import InfluxDBClient
            self.influxdb_client = InfluxDBClient(
                host=INFLUXDB_CONFIG['host'],
                port=INFLUXDB_CONFIG['port'],
                username=INFLUXDB_CONFIG['username'],
                password=INFLUXDB_CONFIG['password'],
                database=INFLUXDB_CONFIG['database']
            )
            # 检查数据库是否存在，不存在则创建
            databases = self.influxdb_client.get_list_database()
            db_names = [db['name'] for db in databases]
            if INFLUXDB_CONFIG['database'] not in db_names:
                self.influxdb_client.create_database(INFLUXDB_CONFIG['database'])
            self.influxdb_client.switch_database(INFLUXDB_CONFIG['database'])
            logger.info("InfluxDB初始化成功")
            return True
        except Exception as e:
            logger.error(f"InfluxDB初始化失败: {e}")
            return False
    
    def init_mysql(self):
        """初始化MySQL客户端"""
        try:
            import pymysql
            self.mysql_client = pymysql.connect(
                host=MYSQL_CONFIG['host'],
                port=MYSQL_CONFIG['port'],
                user=MYSQL_CONFIG['username'],
                password=MYSQL_CONFIG['password'],
                database=MYSQL_CONFIG['database'],
                charset='utf8mb4',
                cursorclass=pymysql.cursors.DictCursor
            )
            logger.info("MySQL初始化成功")
            return True
        except Exception as e:
            logger.error(f"MySQL初始化失败: {e}")
            return False
    
    def start(self):
        """启动存储服务"""
        try:
            self.running = True
            # 初始化存储服务
            self.init_redis()
            self.init_influxdb()
            self.init_mysql()
            logger.info("数据存储服务启动成功")
            return True
        except Exception as e:
            logger.error(f"启动存储服务失败: {e}")
            self.running = False
            return False
    
    def stop(self):
        """停止存储服务"""
        try:
            self.running = False
            # 关闭连接
            if self.redis_client:
                self.redis_client.close()
            if self.influxdb_client:
                self.influxdb_client.close()
            if self.mysql_client:
                self.mysql_client.close()
            logger.info("数据存储服务停止成功")
        except Exception as e:
            logger.error(f"停止存储服务失败: {e}")
    
    def save_to_redis(self, key, value, expire=None):
        """
        保存数据到Redis
        :param key: 键
        :param value: 值
        :param expire: 过期时间
        :return: 是否保存成功
        """
        try:
            if not self.redis_client:
                logger.error("Redis客户端未初始化")
                return False
            
            if expire is None:
                expire = DATA_STORAGE_CONFIG['redis_expire']
            
            return self.redis_client.set(key, value, expire=expire)
        except Exception as e:
            logger.error(f"保存到Redis失败: {e}")
            return False
    
    def get_from_redis(self, key):
        """
        从Redis获取数据
        :param key: 键
        :return: 值
        """
        try:
            if not self.redis_client:
                logger.error("Redis客户端未初始化")
                return None
            
            return self.redis_client.get(key)
        except Exception as e:
            logger.error(f"从Redis获取失败: {e}")
            return None
    
    def save_to_influxdb(self, measurement, tags, fields, timestamp=None):
        """
        保存数据到InfluxDB
        :param measurement: 测量值名称
        :param tags: 标签
        :param fields: 字段
        :param timestamp: 时间戳
        :return: 是否保存成功
        """
        try:
            if not self.influxdb_client:
                logger.error("InfluxDB客户端未初始化")
                return False
            
            if timestamp is None:
                timestamp = datetime.now()
            
            # 构建数据点
            point = {
                "measurement": measurement,
                "tags": tags,
                "time": timestamp,
                "fields": fields
            }
            
            # 写入数据
            self.influxdb_client.write_points([point])
            logger.debug(f"保存到InfluxDB成功: {measurement}")
            return True
        except Exception as e:
            logger.error(f"保存到InfluxDB失败: {e}")
            return False
    
    def query_from_influxdb(self, query):
        """
        从InfluxDB查询数据
        :param query: 查询语句
        :return: 查询结果
        """
        try:
            if not self.influxdb_client:
                logger.error("InfluxDB客户端未初始化")
                return None
            
            result = self.influxdb_client.query(query)
            logger.debug(f"从InfluxDB查询成功: {query}")
            return result
        except Exception as e:
            logger.error(f"从InfluxDB查询失败: {e}")
            return None
    
    def save_to_mysql(self, table, data):
        """
        保存数据到MySQL
        :param table: 表名
        :param data: 数据字典
        :return: 是否保存成功
        """
        try:
            if not self.mysql_client:
                logger.error("MySQL客户端未初始化")
                return False
            
            # 构建SQL语句
            columns = ','.join(data.keys())
            values = ','.join(['%s'] * len(data))
            sql = f"INSERT INTO {table} ({columns}) VALUES ({values})"
            
            # 执行SQL
            with self.mysql_client.cursor() as cursor:
                cursor.execute(sql, list(data.values()))
                self.mysql_client.commit()
            
            logger.debug(f"保存到MySQL成功: {table}")
            return True
        except Exception as e:
            logger.error(f"保存到MySQL失败: {e}")
            return False
    
    def query_from_mysql(self, table, conditions=None):
        """
        从MySQL查询数据
        :param table: 表名
        :param conditions: 查询条件
        :return: 查询结果
        """
        try:
            if not self.mysql_client:
                logger.error("MySQL客户端未初始化")
                return None
            
            # 构建SQL语句
            if conditions:
                where_clause = ' WHERE ' + ' AND '.join([f"{k} = %s" for k in conditions.keys()])
                sql = f"SELECT * FROM {table}{where_clause}"
                params = list(conditions.values())
            else:
                sql = f"SELECT * FROM {table}"
                params = []
            
            # 执行SQL
            with self.mysql_client.cursor() as cursor:
                cursor.execute(sql, params)
                result = cursor.fetchall()
            
            logger.debug(f"从MySQL查询成功: {table}")
            return result
        except Exception as e:
            logger.error(f"从MySQL查询失败: {e}")
            return None
    
    def save_sensor_data(self, sensor_data):
        """
        保存传感器数据
        :param sensor_data: 传感器数据
        :return: 是否保存成功
        """
        try:
            # 1. 保存到Redis（缓存）
            node_id = sensor_data.get('node_id', 'unknown')
            redis_key = REDIS_KEYS['sensor_data'].format(node_id=node_id)
            self.save_to_redis(redis_key, sensor_data)
            
            # 保存最新数据
            last_key = REDIS_KEYS['sensor_last'].format(node_id=node_id)
            self.save_to_redis(last_key, sensor_data)
            
            # 2. 保存到InfluxDB（时序数据）
            tags = {
                'node_id': node_id
            }
            fields = {
                'ph': sensor_data.get('ph', 0),
                'dissolved_oxygen': sensor_data.get('dissolved_oxygen', 0),
                'temperature': sensor_data.get('temperature', 0),
                'ammonia_nitrogen': sensor_data.get('ammonia_nitrogen', 0),
                'turbidity': sensor_data.get('turbidity', 0)
            }
            timestamp = sensor_data.get('timestamp')
            if timestamp:
                timestamp = pd.to_datetime(timestamp)
            self.save_to_influxdb('sensor_data', tags, fields, timestamp)
            
            logger.debug(f"保存传感器数据成功: {node_id}")
            return True
        except Exception as e:
            logger.error(f"保存传感器数据失败: {e}")
            return False
    
    def get_realtime_sensor_data(self, node_id):
        """
        获取实时传感器数据
        :param node_id: 节点ID
        :return: 传感器数据
        """
        try:
            last_key = REDIS_KEYS['sensor_last'].format(node_id=node_id)
            return self.get_from_redis(last_key)
        except Exception as e:
            logger.error(f"获取实时传感器数据失败: {e}")
            return None
    
    def get_history_sensor_data(self, node_id, start_time, end_time):
        """
        获取历史传感器数据
        :param node_id: 节点ID
        :param start_time: 开始时间
        :param end_time: 结束时间
        :return: 传感器数据
        """
        try:
            query = f"""
            SELECT * FROM sensor_data 
            WHERE node_id = '{node_id}' 
            AND time >= '{start_time}' 
            AND time <= '{end_time}' 
            ORDER BY time
            """
            result = self.query_from_influxdb(query)
            return result
        except Exception as e:
            logger.error(f"获取历史传感器数据失败: {e}")
            return None

# 工具函数
def create_data_storage():
    """
    创建数据存储实例
    :return: DataStorage实例
    """
    return DataStorage()

# 示例使用
if __name__ == "__main__":
    # 创建数据存储实例
    storage = create_data_storage()
    
    # 启动存储服务
    if storage.start():
        logger.info("数据存储服务启动成功")
        
        # 测试保存传感器数据
        test_data = {
            'node_id': 'sensor_001',
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'ph': 7.5,
            'dissolved_oxygen': 8.2,
            'temperature': 25.3,
            'ammonia_nitrogen': 0.3,
            'turbidity': 15.5
        }
        
        if storage.save_sensor_data(test_data):
            logger.info("测试数据保存成功")
            
            # 测试获取实时数据
            realtime_data = storage.get_realtime_sensor_data('sensor_001')
            logger.info(f"实时数据: {realtime_data}")
        else:
            logger.error("测试数据保存失败")
        
        # 停止存储服务
        storage.stop()
    else:
        logger.error("数据存储服务启动失败")
