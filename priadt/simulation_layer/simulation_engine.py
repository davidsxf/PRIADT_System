# 仿真引擎模块
import time
import threading
from typing import List, Dict, Any, Optional
import numpy as np
from priadt.simulation_layer.config import SimulationConfig
from priadt.data_layer.data_storage import DataStorage
from priadt.model_layer.environment_model import EnvironmentModel
from priadt.model_layer.biology_model import BiologyModel

class FishAgent:
    """鱼群智能体"""
    def __init__(self, agent_id: int, initial_position: np.ndarray):
        self.agent_id = agent_id
        self.position = initial_position
        self.velocity = np.random.uniform(-0.05, 0.05, 3)
        self.acceleration = np.zeros(3)
        self.size = np.random.uniform(0.5, 1.5)  # 鱼的大小
        self.health = np.random.uniform(0.8, 1.0)  # 健康状态
        self.species = np.random.choice(["草鱼", "鲢鱼", "鳙鱼", "鲤鱼"])
        
    def update(self, dt: float, other_fish: List['FishAgent'], water_quality: Dict[str, float]):
        """更新鱼的状态"""
        # 计算加速度
        self.acceleration = self._calculate_acceleration(other_fish, water_quality)
        
        # 更新速度
        self.velocity += self.acceleration * dt
        
        # 限制速度
        speed = np.linalg.norm(self.velocity)
        if speed > SimulationConfig.FISH_SPEED:
            self.velocity = (self.velocity / speed) * SimulationConfig.FISH_SPEED
        
        # 更新位置
        self.position += self.velocity * dt
        
        # 边界检查
        self._check_boundaries()
        
        # 更新健康状态
        self._update_health(water_quality)
    
    def _calculate_acceleration(self, other_fish: List['FishAgent'], water_quality: Dict[str, float]) -> np.ndarray:
        """计算加速度"""
        # 分离力
        separation = np.zeros(3)
        # 对齐力
        alignment = np.zeros(3)
        # 凝聚力
        cohesion = np.zeros(3)
        
        nearby_fish = 0
        for fish in other_fish:
            if fish.agent_id != self.agent_id:
                distance = np.linalg.norm(self.position - fish.position)
                if distance < SimulationConfig.FISH_SENSOR_RANGE:
                    nearby_fish += 1
                    # 分离力
                    direction = self.position - fish.position
                    if distance > 0:
                        separation += direction / (distance ** 2)
                    
                    # 对齐力
                    alignment += fish.velocity
                    
                    # 凝聚力
                    cohesion += fish.position
        
        if nearby_fish > 0:
            alignment /= nearby_fish
            cohesion /= nearby_fish
            cohesion = cohesion - self.position
        
        # 组合力
        acceleration = (
            0.1 * separation +
            0.1 * alignment +
            0.05 * cohesion
        )
        
        # 随机游走
        acceleration += np.random.uniform(-0.01, 0.01, 3)
        
        return acceleration
    
    def _check_boundaries(self):
        """边界检查"""
        boundaries = np.array([
            SimulationConfig.SCENE_WIDTH, 
            SimulationConfig.SCENE_HEIGHT, 
            SimulationConfig.SCENE_DEPTH
        ])
        
        for i in range(3):
            if self.position[i] < 0:
                self.position[i] = 0
                self.velocity[i] *= -0.5
            elif self.position[i] > boundaries[i]:
                self.position[i] = boundaries[i]
                self.velocity[i] *= -0.5
    
    def _update_health(self, water_quality: Dict[str, float]):
        """根据水质更新健康状态"""
        # 简化的健康状态更新
        dissolved_oxygen = water_quality.get('dissolved_oxygen', 5.0)
        temperature = water_quality.get('temperature', 25.0)
        ph = water_quality.get('ph', 7.0)
        
        # 理想值范围
        ideal_oxygen = 6.0
        ideal_temp = 25.0
        ideal_ph = 7.0
        
        # 计算偏差
        oxygen_deviation = abs(dissolved_oxygen - ideal_oxygen)
        temp_deviation = abs(temperature - ideal_temp)
        ph_deviation = abs(ph - ideal_ph)
        
        # 健康影响因子
        health_factor = 1.0 - (oxygen_deviation * 0.05 + temp_deviation * 0.02 + ph_deviation * 0.1)
        health_factor = max(0.1, health_factor)
        
        # 更新健康状态
        self.health = min(1.0, max(0.1, self.health * health_factor))

class SimulationEngine:
    """仿真引擎"""
    def __init__(self):
        self.config = SimulationConfig()
        self.data_storage = DataStorage()
        self.environment_model = EnvironmentModel()
        self.biology_model = BiologyModel()
        
        # 仿真状态
        self.is_running = False
        self.simulation_time = 0.0
        self.fish_agents = []
        self.current_water_quality = {}
        
        # 线程控制
        self.simulation_thread = None
        self.lock = threading.Lock()
    
    def initialize(self, fish_count: int = 100):
        """初始化仿真引擎"""
        # 初始化鱼群
        self._initialize_fish(fish_count)
        
        # 初始化水质数据
        self.current_water_quality = {
            'temperature': 25.0,
            'dissolved_oxygen': 6.0,
            'ph': 7.0,
            'ammonia': 0.1,
            'nitrite': 0.05,
            'nitrate': 1.0
        }
        
        print(f"仿真引擎初始化完成，鱼群数量: {fish_count}")
    
    def _initialize_fish(self, fish_count: int):
        """初始化鱼群"""
        self.fish_agents = []
        max_count = min(fish_count, SimulationConfig.MAX_FISH_COUNT)
        
        for i in range(max_count):
            # 随机初始位置
            position = np.random.uniform(0, [
                SimulationConfig.SCENE_WIDTH, 
                SimulationConfig.SCENE_HEIGHT, 
                SimulationConfig.SCENE_DEPTH
            ])
            
            fish = FishAgent(i, position)
            self.fish_agents.append(fish)
    
    def start_simulation(self):
        """启动仿真"""
        if self.is_running:
            print("仿真已经在运行中")
            return
        
        self.is_running = True
        self.simulation_time = 0.0
        
        # 启动仿真线程
        self.simulation_thread = threading.Thread(target=self._simulation_loop)
        self.simulation_thread.daemon = True
        self.simulation_thread.start()
        
        print("仿真已启动")
    
    def stop_simulation(self):
        """停止仿真"""
        self.is_running = False
        if self.simulation_thread:
            self.simulation_thread.join()
        
        print("仿真已停止")
    
    def _simulation_loop(self):
        """仿真主循环"""
        last_time = time.time()
        
        while self.is_running:
            current_time = time.time()
            dt = current_time - last_time
            last_time = current_time
            
            # 限制时间步长
            dt = min(dt, 0.1)  # 最大时间步长0.1秒
            
            # 更新仿真
            self._update_simulation(dt)
            
            # 控制帧率
            time.sleep(max(0, SimulationConfig.SIMULATION_STEP - dt))
            
            # 检查最大仿真时间
            if self.simulation_time >= SimulationConfig.MAX_SIMULATION_TIME:
                self.is_running = False
                print("仿真达到最大时间限制")
    
    def _update_simulation(self, dt: float):
        """更新仿真状态"""
        with self.lock:
            # 更新仿真时间
            self.simulation_time += dt
            
            # 更新水质数据（使用模型预测）
            self._update_water_quality()
            
            # 更新鱼群状态
            for fish in self.fish_agents:
                fish.update(dt, self.fish_agents, self.current_water_quality)
            
            # 每10秒记录一次数据
            if int(self.simulation_time) % 10 == 0 and self.simulation_time > 0:
                self._record_simulation_data()
    
    def _update_water_quality(self):
        """更新水质数据"""
        # 这里可以集成环境模型进行水质预测
        # 简化版本：添加一些随机波动
        for key in self.current_water_quality:
            self.current_water_quality[key] += np.random.uniform(-0.05, 0.05)
            
            # 保持在合理范围内
            if key == 'temperature':
                self.current_water_quality[key] = max(15.0, min(35.0, self.current_water_quality[key]))
            elif key == 'dissolved_oxygen':
                self.current_water_quality[key] = max(2.0, min(10.0, self.current_water_quality[key]))
            elif key == 'ph':
                self.current_water_quality[key] = max(6.0, min(8.5, self.current_water_quality[key]))
            elif key in ['ammonia', 'nitrite', 'nitrate']:
                self.current_water_quality[key] = max(0.0, min(5.0, self.current_water_quality[key]))
    
    def _record_simulation_data(self):
        """记录仿真数据"""
        # 记录水质数据
        water_quality_data = {
            'timestamp': time.time(),
            'temperature': self.current_water_quality['temperature'],
            'dissolved_oxygen': self.current_water_quality['dissolved_oxygen'],
            'ph': self.current_water_quality['ph'],
            'ammonia': self.current_water_quality['ammonia'],
            'nitrite': self.current_water_quality['nitrite'],
            'nitrate': self.current_water_quality['nitrate']
        }
        
        # 记录鱼群状态
        fish_status = {
            'timestamp': time.time(),
            'total_fish': len(self.fish_agents),
            'average_health': np.mean([fish.health for fish in self.fish_agents]),
            'species_distribution': {}
        }
        
        # 统计物种分布
        for fish in self.fish_agents:
            if fish.species not in fish_status['species_distribution']:
                fish_status['species_distribution'][fish.species] = 0
            fish_status['species_distribution'][fish.species] += 1
        
        print(f"仿真时间: {self.simulation_time:.1f}秒, 鱼群健康度: {fish_status['average_health']:.2f}")
        print(f"水质: 温度={self.current_water_quality['temperature']:.1f}°C, 溶氧={self.current_water_quality['dissolved_oxygen']:.1f}mg/L")
    
    def get_simulation_state(self) -> Dict[str, Any]:
        """获取当前仿真状态"""
        with self.lock:
            return {
                'is_running': self.is_running,
                'simulation_time': self.simulation_time,
                'fish_count': len(self.fish_agents),
                'water_quality': self.current_water_quality.copy(),
                'fish_positions': [fish.position.tolist() for fish in self.fish_agents],
                'fish_health': [fish.health for fish in self.fish_agents]
            }
    
    def get_fish_agents(self) -> List[FishAgent]:
        """获取鱼群智能体"""
        return self.fish_agents

# 测试代码
if __name__ == "__main__":
    # 初始化仿真引擎
    engine = SimulationEngine()
    engine.initialize(fish_count=50)
    
    # 启动仿真
    engine.start_simulation()
    
    # 运行10秒
    time.sleep(10)
    
    # 停止仿真
    engine.stop_simulation()
    
    # 获取仿真状态
    state = engine.get_simulation_state()
    print("\n最终仿真状态:")
    print(f"仿真时间: {state['simulation_time']:.1f}秒")
    print(f"鱼群数量: {state['fish_count']}")
    print(f"水质状态: {state['water_quality']}")
    print(f"平均鱼群健康度: {np.mean(state['fish_health']):.2f}")