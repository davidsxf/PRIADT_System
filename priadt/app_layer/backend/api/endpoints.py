# API端点模块
from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict, Any
from priadt.data_layer.data_storage import DataStorage
from priadt.model_layer.environment_model import EnvironmentModel
from priadt.model_layer.biology_model import BiologyModel
from priadt.model_layer.economic_model import EconomicModel
from priadt.simulation_layer.simulation_engine import SimulationEngine
from datetime import datetime, timedelta
import json

router = APIRouter()

# 初始化组件
data_storage = DataStorage()
environment_model = EnvironmentModel()
biology_model = BiologyModel()
economic_model = EconomicModel()
simulation_engine = SimulationEngine()

@router.get("/health", response_model=Dict[str, Any])
def health_check():
    """健康检查接口"""
    return {
        "status": "healthy",
        "service": "PRIADT System API",
        "timestamp": datetime.now().isoformat()
    }

@router.get("/water-quality", response_model=Dict[str, Any])
def get_water_quality(
    hours: int = Query(24, ge=1, le=168, description="查询最近几小时的数据")
):
    """获取水质数据"""
    try:
        # 计算时间范围
        end_time = datetime.now()
        start_time = end_time - timedelta(hours=hours)
        
        # 从数据存储中获取数据
        # 这里使用模拟数据
        data = {
            "time_range": {
                "start": start_time.isoformat(),
                "end": end_time.isoformat()
            },
            "parameters": {
                "temperature": {
                    "unit": "°C",
                    "values": [25.0, 25.2, 25.1, 24.9, 24.8, 25.0, 25.3, 25.5]
                },
                "dissolved_oxygen": {
                    "unit": "mg/L",
                    "values": [6.0, 5.9, 5.8, 5.7, 5.9, 6.0, 6.1, 6.2]
                },
                "ph": {
                    "unit": "",
                    "values": [7.0, 7.1, 7.0, 6.9, 7.0, 7.0, 7.1, 7.0]
                },
                "ammonia": {
                    "unit": "mg/L",
                    "values": [0.1, 0.11, 0.1, 0.09, 0.1, 0.1, 0.11, 0.1]
                }
            }
        }
        
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取水质数据失败: {str(e)}")

@router.post("/water-quality/predict", response_model=Dict[str, Any])
def predict_water_quality(
    hours: int = Query(24, ge=1, le=168, description="预测未来几小时的数据")
):
    """预测水质数据"""
    try:
        # 使用环境模型进行预测
        prediction = environment_model.predict_water_quality(hours=hours)
        
        return {
            "prediction": prediction,
            "model": "LSTM",
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"预测水质数据失败: {str(e)}")

@router.get("/fish-growth", response_model=Dict[str, Any])
def get_fish_growth():
    """获取鱼类生长数据"""
    try:
        # 模拟数据
        data = {
            "species": ["草鱼", "鲢鱼", "鳙鱼", "鲤鱼"],
            "growth_rate": [0.8, 0.6, 0.7, 0.5],
            "average_weight": [1.2, 0.8, 1.5, 1.0],
            "feed_conversion": [1.8, 1.5, 1.6, 2.0]
        }
        
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取鱼类生长数据失败: {str(e)}")

@router.post("/fish-growth/predict", response_model=Dict[str, Any])
def predict_fish_growth(
    days: int = Query(30, ge=1, le=90, description="预测未来几天的生长")
):
    """预测鱼类生长"""
    try:
        # 使用生物模型进行预测
        prediction = biology_model.predict_growth(days=days)
        
        return {
            "prediction": prediction,
            "model": "Random Forest",
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"预测鱼类生长失败: {str(e)}")

@router.get("/disease-warning", response_model=Dict[str, Any])
def get_disease_warning():
    """获取疾病预警"""
    try:
        # 模拟数据
        data = {
            "risk_level": "low",
            "risk_factors": ["温度适宜", "溶氧充足", "pH正常"],
            "recommendations": ["定期监测水质", "合理投喂", "保持养殖环境清洁"],
            "timestamp": datetime.now().isoformat()
        }
        
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取疾病预警失败: {str(e)}")

@router.post("/disease-warning/analyze", response_model=Dict[str, Any])
def analyze_disease_risk(
    water_quality: Dict[str, float] = Query(..., description="水质参数")
):
    """分析疾病风险"""
    try:
        # 使用生物模型进行风险分析
        risk_analysis = biology_model.analyze_disease_risk(water_quality)
        
        return {
            "analysis": risk_analysis,
            "model": "SVM",
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"分析疾病风险失败: {str(e)}")

@router.get("/economic-analysis", response_model=Dict[str, Any])
def get_economic_analysis():
    """获取经济分析"""
    try:
        # 模拟数据
        data = {
            "total_cost": 50000,
            "expected_revenue": 80000,
            "profit_margin": 0.375,
            "roi": 0.6,
            "break_even_point": "6个月"
        }
        
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取经济分析失败: {str(e)}")

@router.post("/economic-analysis/calculate", response_model=Dict[str, Any])
def calculate_economic_benefit(
    parameters: Dict[str, Any] = Query(..., description="经济分析参数")
):
    """计算经济效益"""
    try:
        # 使用经济模型进行计算
        benefit = economic_model.calculate_benefit(parameters)
        
        return {
            "benefit": benefit,
            "model": "Linear Regression",
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"计算经济效益失败: {str(e)}")

@router.post("/simulation/start", response_model=Dict[str, Any])
def start_simulation(
    fish_count: int = Query(100, ge=1, le=1000, description="鱼群数量")
):
    """启动仿真"""
    try:
        # 初始化并启动仿真引擎
        simulation_engine.initialize(fish_count=fish_count)
        simulation_engine.start_simulation()
        
        return {
            "status": "started",
            "fish_count": fish_count,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"启动仿真失败: {str(e)}")

@router.post("/simulation/stop", response_model=Dict[str, Any])
def stop_simulation():
    """停止仿真"""
    try:
        # 停止仿真引擎
        simulation_engine.stop_simulation()
        
        return {
            "status": "stopped",
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"停止仿真失败: {str(e)}")

@router.get("/simulation/status", response_model=Dict[str, Any])
def get_simulation_status():
    """获取仿真状态"""
    try:
        # 获取仿真引擎状态
        status = simulation_engine.get_simulation_state()
        
        return {
            "status": status,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取仿真状态失败: {str(e)}")

@router.get("/dashboard", response_model=Dict[str, Any])
def get_dashboard_data():
    """获取仪表盘数据"""
    try:
        # 整合各种数据
        dashboard_data = {
            "water_quality": {
                "temperature": 25.2,
                "dissolved_oxygen": 6.1,
                "ph": 7.0,
                "ammonia": 0.1
            },
            "fish_status": {
                "total_fish": 100,
                "average_health": 0.95,
                "growth_rate": 0.7
            },
            "economic": {
                "daily_cost": 1500,
                "expected_revenue": 80000,
                "profit_margin": 0.375
            },
            "alerts": [
                {
                    "level": "info",
                    "message": "系统运行正常",
                    "timestamp": datetime.now().isoformat()
                }
            ]
        }
        
        return dashboard_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取仪表盘数据失败: {str(e)}")