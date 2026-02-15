# 数据采集模块

import serial
import time
import json
import threading
import queue
from datetime import datetime
from common.log_utils import get_logger
from common.mqtt_utils import init_mqtt_client
from priadt.data_layer.config import (
    SERIAL_CONFIG, MQTT_CONFIG, DATA_COLLECT_CONFIG,
    MQTT_TOPICS, REDIS_KEYS
)

logger = get_logger()

class SensorCollector:
    """传感器采集器"""
    
    def __init__(self, node_id, port='/dev/ttyUSB0'):
        """
        初始化传感器采集器
        :param node_id: 传感器节点ID
        :param port: 串口端口
        """
        self.node_id = node_id
        self.port = port
        self.ser = None
        self.mqtt_client = None
        self.collect_queue = queue.Queue(maxsize=DATA_COLLECT_CONFIG['queue_size'])
        self.running = False
        self.collect_thread = None
        self.process_thread = None
    
    def init_serial(self):
        """初始化串口"""
        try:
            self.ser = serial.Serial(
                port=self.port,
                baudrate=SERIAL_CONFIG['baudrate'],
                timeout=SERIAL_CONFIG['timeout'],
                bytesize=SERIAL_CONFIG['bytesize'],
                parity=SERIAL_CONFIG['parity'],
                stopbits=SERIAL_CONFIG['stopbits']
            )
            self.ser.flushInput()
            logger.info(f"串口初始化成功: {self.port}")
            return True
        except Exception as e:
            logger.error(f"串口初始化失败: {e}")
            return False
    
    def init_mqtt(self):
        """初始化MQTT客户端"""
        try:
            self.mqtt_client = init_mqtt_client(
                client_id=f"sensor_{self.node_id}",
                broker=MQTT_CONFIG['broker'],
                port=MQTT_CONFIG['port'],
                username=MQTT_CONFIG['username'],
                password=MQTT_CONFIG['password']
            )
            return True
        except Exception as e:
            logger.error(f"MQTT初始化失败: {e}")
            return False
    
    def collect_data(self):
        """采集传感器数据"""
        while self.running:
            try:
                if self.ser and self.ser.is_open:
                    # 读取传感器数据
                    data = self.ser.readline().decode('utf-8').strip()
                    if data:
                        # 解析数据
                        sensor_data = self.parse_sensor_data(data)
                        if sensor_data:
                            # 添加时间戳和节点ID
                            sensor_data['node_id'] = self.node_id
                            sensor_data['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            # 放入队列
                            try:
                                self.collect_queue.put(sensor_data, block=False)
                                logger.debug(f"采集到数据: {sensor_data}")
                            except queue.Full:
                                logger.warning("采集队列已满，丢弃数据")
                # 采集间隔
                time.sleep(DATA_COLLECT_CONFIG['collect_interval'])
            except Exception as e:
                logger.error(f"采集数据失败: {e}")
                # 重试
                time.sleep(DATA_COLLECT_CONFIG['retry_interval'])
    
    def parse_sensor_data(self, raw_data):
        """
        解析传感器原始数据
        :param raw_data: 原始数据
        :return: 解析后的数据字典
        """
        try:
            # 示例：解析逗号分隔的数据
            # 格式: pH,溶解氧,温度,氨氮,浊度
            data_list = raw_data.split(',')
            if len(data_list) >= 5:
                return {
                    "ph": float(data_list[0]),
                    "dissolved_oxygen": float(data_list[1]),
                    "temperature": float(data_list[2]),
                    "ammonia_nitrogen": float(data_list[3]),
                    "turbidity": float(data_list[4])
                }
            return None
        except Exception as e:
            logger.error(f"解析数据失败: {e}")
            return None
    
    def process_data(self):
        """处理和发送数据"""
        while self.running:
            try:
                # 从队列获取数据
                sensor_data = self.collect_queue.get(timeout=1)
                if sensor_data and self.mqtt_client:
                    # 发送到MQTT
                    topic = MQTT_TOPICS['sensor_data']
                    self.mqtt_client.publish(topic, sensor_data)
                    logger.debug(f"发送数据到MQTT: {topic}")
                self.collect_queue.task_done()
            except queue.Empty:
                time.sleep(0.1)
            except Exception as e:
                logger.error(f"处理数据失败: {e}")
                time.sleep(DATA_COLLECT_CONFIG['retry_interval'])
    
    def start(self):
        """启动采集"""
        try:
            # 初始化串口和MQTT
            if not self.init_serial():
                logger.error("无法初始化串口，启动失败")
                return False
            if not self.init_mqtt():
                logger.error("无法初始化MQTT，启动失败")
                return False
            
            # 启动线程
            self.running = True
            self.collect_thread = threading.Thread(target=self.collect_data, daemon=True)
            self.process_thread = threading.Thread(target=self.process_data, daemon=True)
            
            self.collect_thread.start()
            self.process_thread.start()
            
            logger.info(f"传感器采集器启动成功: {self.node_id}")
            return True
        except Exception as e:
            logger.error(f"启动采集器失败: {e}")
            self.running = False
            return False
    
    def stop(self):
        """停止采集"""
        try:
            self.running = False
            
            # 等待线程结束
            if self.collect_thread:
                self.collect_thread.join(timeout=5)
            if self.process_thread:
                self.process_thread.join(timeout=5)
            
            # 关闭串口
            if self.ser and self.ser.is_open:
                self.ser.close()
            
            # 断开MQTT
            if self.mqtt_client:
                self.mqtt_client.disconnect()
            
            logger.info(f"传感器采集器停止成功: {self.node_id}")
        except Exception as e:
            logger.error(f"停止采集器失败: {e}")

class MockSensorCollector(SensorCollector):
    """模拟传感器采集器（用于开发测试）"""
    
    def init_serial(self):
        """模拟初始化串口"""
        logger.info(f"模拟串口初始化成功: {self.port}")
        return True
    
    def collect_data(self):
        """采集模拟数据"""
        while self.running:
            try:
                # 生成模拟数据
                sensor_data = self.generate_mock_data()
                sensor_data['node_id'] = self.node_id
                sensor_data['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # 放入队列
                try:
                    self.collect_queue.put(sensor_data, block=False)
                    logger.debug(f"采集到模拟数据: {sensor_data}")
                except queue.Full:
                    logger.warning("采集队列已满，丢弃数据")
                
                # 采集间隔
                time.sleep(DATA_COLLECT_CONFIG['collect_interval'])
            except Exception as e:
                logger.error(f"采集模拟数据失败: {e}")
                time.sleep(DATA_COLLECT_CONFIG['retry_interval'])
    
    def generate_mock_data(self):
        """
        生成模拟传感器数据
        :return: 模拟数据字典
        """
        import random
        # 生成合理范围内的随机数据
        return {
            "ph": round(random.uniform(6.5, 8.5), 2),
            "dissolved_oxygen": round(random.uniform(5.0, 10.0), 2),
            "temperature": round(random.uniform(20.0, 30.0), 2),
            "ammonia_nitrogen": round(random.uniform(0.1, 1.0), 3),
            "turbidity": round(random.uniform(5.0, 50.0), 2)
        }

# 工具函数
def create_sensor_collector(node_id, port='/dev/ttyUSB0', mock=False):
    """
    创建传感器采集器
    :param node_id: 节点ID
    :param port: 串口端口
    :param mock: 是否使用模拟采集器
    :return: 采集器实例
    """
    if mock:
        return MockSensorCollector(node_id, port)
    else:
        return SensorCollector(node_id, port)

# 示例使用
if __name__ == "__main__":
    # 创建模拟采集器
    collector = create_sensor_collector(node_id="sensor_001", port="COM3", mock=True)
    # 启动采集
    if collector.start():
        logger.info("采集器启动成功，按Ctrl+C停止")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            logger.info("收到停止信号")
        finally:
            collector.stop()
    else:
        logger.error("采集器启动失败")
