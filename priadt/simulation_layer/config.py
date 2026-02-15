# 仿真层配置文件
import os
from typing import Dict, Any

class SimulationConfig:
    # 仿真参数配置
    SIMULATION_FPS: int = 30  # 仿真帧率
    SIMULATION_STEP: float = 1.0 / 30  # 仿真步长（秒）
    MAX_SIMULATION_TIME: int = 3600  # 最大仿真时间（秒）
    
    # 三维场景配置
    SCENE_WIDTH: int = 1024  # 场景宽度
    SCENE_HEIGHT: int = 768  # 场景高度
    SCENE_DEPTH: int = 512  # 场景深度
    
    # 水体参数
    WATER_DENSITY: float = 1000.0  # 水密度 (kg/m³)
    WATER_VISCOSITY: float = 0.001  # 水粘度 (Pa·s)
    
    # 鱼群参数
    MAX_FISH_COUNT: int = 1000  # 最大鱼群数量
    FISH_SPEED: float = 0.1  # 鱼群移动速度
    FISH_SENSOR_RANGE: float = 0.5  # 鱼群感知范围
    
    # 渲染参数
    RENDER_QUALITY: str = "medium"  # 渲染质量: low, medium, high
    ANTI_ALIASING: bool = True  # 抗锯齿
    SHADOW_QUALITY: str = "medium"  # 阴影质量: low, medium, high
    
    # 性能参数
    USE_THREADING: bool = True  # 使用多线程
    MAX_THREADS: int = 4  # 最大线程数
    USE_GPU: bool = False  # 使用GPU加速（需要相应硬件支持）
    
    # 数据更新频率
    DATA_UPDATE_INTERVAL: float = 0.1  # 数据更新间隔（秒）
    VISUAL_UPDATE_INTERVAL: float = 0.033  # 视觉更新间隔（秒），约30fps
    
    @classmethod
    def get_config(cls) -> Dict[str, Any]:
        """获取所有配置参数"""
        return {
            "simulation": {
                "fps": cls.SIMULATION_FPS,
                "step": cls.SIMULATION_STEP,
                "max_time": cls.MAX_SIMULATION_TIME
            },
            "scene": {
                "width": cls.SCENE_WIDTH,
                "height": cls.SCENE_HEIGHT,
                "depth": cls.SCENE_DEPTH
            },
            "water": {
                "density": cls.WATER_DENSITY,
                "viscosity": cls.WATER_VISCOSITY
            },
            "fish": {
                "max_count": cls.MAX_FISH_COUNT,
                "speed": cls.FISH_SPEED,
                "sensor_range": cls.FISH_SENSOR_RANGE
            },
            "render": {
                "quality": cls.RENDER_QUALITY,
                "anti_aliasing": cls.ANTI_ALIASING,
                "shadow_quality": cls.SHADOW_QUALITY
            },
            "performance": {
                "use_threading": cls.USE_THREADING,
                "max_threads": cls.MAX_THREADS,
                "use_gpu": cls.USE_GPU
            },
            "update": {
                "data_interval": cls.DATA_UPDATE_INTERVAL,
                "visual_interval": cls.VISUAL_UPDATE_INTERVAL
            }
        }

# 加载环境变量覆盖默认配置
def load_env_config():
    """从环境变量加载配置"""
    # 这里可以添加从环境变量加载配置的逻辑
    pass

# 初始化配置
load_env_config()