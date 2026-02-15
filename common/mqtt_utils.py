import paho.mqtt.client as mqtt
import json
import time
from common.log_utils import get_logger

logger = get_logger()

class MQTTClient:
    """MQTT客户端封装"""
    
    def __init__(self, client_id, broker='localhost', port=1883, username=None, password=None):
        """
        初始化MQTT客户端
        :param client_id: 客户端ID
        :param broker: MQTT代理地址
        :param port: MQTT代理端口
        :param username: 用户名
        :param password: 密码
        """
        self.client_id = client_id
        self.broker = broker
        self.port = port
        self.username = username
        self.password = password
        self.client = None
        self.connected = False
    
    def on_connect(self, client, userdata, flags, rc):
        """连接回调"""
        if rc == 0:
            self.connected = True
            logger.info(f"MQTT连接成功: {self.broker}:{self.port}")
        else:
            self.connected = False
            logger.error(f"MQTT连接失败，错误码: {rc}")
    
    def on_message(self, client, userdata, msg):
        """消息回调"""
        try:
            payload = msg.payload.decode('utf-8')
            logger.debug(f"收到MQTT消息: {msg.topic} -> {payload}")
        except Exception as e:
            logger.error(f"处理MQTT消息失败: {e}")
    
    def connect(self):
        """连接到MQTT代理"""
        try:
            self.client = mqtt.Client(client_id=self.client_id, clean_session=True)
            self.client.on_connect = self.on_connect
            self.client.on_message = self.on_message
            
            if self.username and self.password:
                self.client.username_pw_set(self.username, self.password)
            
            self.client.connect(self.broker, self.port, keepalive=60)
            self.client.loop_start()
            
            # 等待连接成功
            for _ in range(5):
                if self.connected:
                    break
                time.sleep(1)
            
            if not self.connected:
                logger.error("MQTT连接超时")
                return False
            
            return True
        except Exception as e:
            logger.error(f"MQTT连接异常: {e}")
            return False
    
    def publish(self, topic, payload, qos=0, retain=False):
        """
        发布消息
        :param topic: 主题
        :param payload: 消息内容（支持字典自动转JSON）
        :param qos: 服务质量
        :param retain: 是否保留消息
        :return: 是否发布成功
        """
        try:
            if not self.client or not self.connected:
                logger.error("MQTT客户端未连接")
                return False
            
            # 如果payload是字典，自动转换为JSON
            if isinstance(payload, dict):
                payload = json.dumps(payload, ensure_ascii=False)
            elif not isinstance(payload, str):
                payload = str(payload)
            
            result = self.client.publish(topic, payload, qos=qos, retain=retain)
            if result.rc == mqtt.MQTT_ERR_SUCCESS:
                logger.debug(f"MQTT消息发布成功: {topic} -> {payload}")
                return True
            else:
                logger.error(f"MQTT消息发布失败，错误码: {result.rc}")
                return False
        except Exception as e:
            logger.error(f"MQTT发布异常: {e}")
            return False
    
    def subscribe(self, topic, qos=0):
        """
        订阅主题
        :param topic: 主题
        :param qos: 服务质量
        :return: 是否订阅成功
        """
        try:
            if not self.client or not self.connected:
                logger.error("MQTT客户端未连接")
                return False
            
            result, mid = self.client.subscribe(topic, qos=qos)
            if result == mqtt.MQTT_ERR_SUCCESS:
                logger.info(f"MQTT订阅成功: {topic}")
                return True
            else:
                logger.error(f"MQTT订阅失败，错误码: {result}")
                return False
        except Exception as e:
            logger.error(f"MQTT订阅异常: {e}")
            return False
    
    def disconnect(self):
        """断开连接"""
        try:
            if self.client:
                self.client.loop_stop()
                self.client.disconnect()
                self.connected = False
                logger.info("MQTT连接已断开")
        except Exception as e:
            logger.error(f"MQTT断开连接异常: {e}")

# 工具函数
def init_mqtt_client(client_id, broker='localhost', port=1883, username=None, password=None):
    """
    初始化MQTT客户端
    :return: MQTTClient实例
    """
    client = MQTTClient(client_id, broker, port, username, password)
    client.connect()
    return client

# 示例使用
if __name__ == "__main__":
    # 创建MQTT客户端
    mqtt_client = init_mqtt_client(
        client_id="test_client",
        broker="localhost",
        port=1883,
        username="admin",
        password="123456"
    )
    
    # 发布测试消息
    test_data = {
        "node_id": "sensor_001",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "ph": 7.5,
        "dissolved_oxygen": 8.2,
        "temperature": 25.3
    }
    mqtt_client.publish("aquaculture/sensor/data", test_data)
    
    # 订阅测试主题
    mqtt_client.subscribe("aquaculture/control/#")
    
    # 等待接收消息
    time.sleep(5)
    
    # 断开连接
    mqtt_client.disconnect()
