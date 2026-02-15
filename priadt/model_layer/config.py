# 模型层配置

from config.env_config import get_env_config
import os

# 模型配置
MODEL_CONFIG = get_env_config("MODEL")

# 模型存储目录
MODEL_STORAGE_DIR = "priadt/model_layer/model_storage"
os.makedirs(MODEL_STORAGE_DIR, exist_ok=True)

# 环境模型配置
ENVIRONMENT_MODEL_CONFIG = {
    "lstm": {
        "input_shape": (24, 5),  # 时间步长, 特征数
        "hidden_units": 50,
        "layers": 2,
        "dropout": 0.2,
        "batch_size": MODEL_CONFIG.get("batch_size", 32),
        "epochs": MODEL_CONFIG.get("epochs", 50),
        "learning_rate": MODEL_CONFIG.get("learning_rate", 0.001),
        "validation_split": 0.2,
        "model_path": os.path.join(MODEL_STORAGE_DIR, "do_prediction_lstm_model.h5"),
        "scaler_path": os.path.join(MODEL_STORAGE_DIR, "do_scaler.pkl")
    }
}

# 生物模型配置
BIOLOGY_MODEL_CONFIG = {
    "growth": {
        "model_type": "random_forest",
        "n_estimators": 100,
        "max_depth": 10,
        "min_samples_split": 2,
        "model_path": os.path.join(MODEL_STORAGE_DIR, "growth_prediction_rf_model.pkl")
    },
    "disease": {
        "model_type": "svm",
        "kernel": "rbf",
        "C": 1.0,
        "gamma": "scale",
        "model_path": os.path.join(MODEL_STORAGE_DIR, "disease_warning_svm_model.pkl")
    }
}

# 经济模型配置
ECONOMIC_MODEL_CONFIG = {
    "cost_benefit": {
        "model_type": "linear_regression",
        "features": ["feed_cost", "energy_cost", "labor_cost", "yield"],
        "target": "profit",
        "model_path": os.path.join(MODEL_STORAGE_DIR, "cost_benefit_model.pkl")
    }
}

# 数据配置
DATA_CONFIG = {
    "window_size": 24,  # 时间窗口大小
    "forecast_horizon": 24,  # 预测 horizon（小时）
    "test_size": MODEL_CONFIG.get("test_size", 0.2),
    "random_state": MODEL_CONFIG.get("random_state", 42),
    "normalize": True,
    "feature_columns": ["ph", "dissolved_oxygen", "temperature", "ammonia_nitrogen", "turbidity"]
}

# 预警配置
ALERT_CONFIG = {
    "ph": {
        "min": 6.5,
        "max": 8.5,
        "alert_threshold": 0.5
    },
    "dissolved_oxygen": {
        "min": 5.0,
        "max": 10.0,
        "alert_threshold": 1.0
    },
    "temperature": {
        "min": 20.0,
        "max": 30.0,
        "alert_threshold": 2.0
    },
    "ammonia_nitrogen": {
        "min": 0.0,
        "max": 0.5,
        "alert_threshold": 0.1
    },
    "turbidity": {
        "min": 5.0,
        "max": 30.0,
        "alert_threshold": 5.0
    }
}

# 工具函数
def get_environment_model_config(model_type="lstm"):
    """获取环境模型配置"""
    return ENVIRONMENT_MODEL_CONFIG.get(model_type, {})

def get_biology_model_config(model_type="growth"):
    """获取生物模型配置"""
    return BIOLOGY_MODEL_CONFIG.get(model_type, {})

def get_economic_model_config(model_type="cost_benefit"):
    """获取经济模型配置"""
    return ECONOMIC_MODEL_CONFIG.get(model_type, {})

def get_data_config():
    """获取数据配置"""
    return DATA_CONFIG

def get_alert_config():
    """获取预警配置"""
    return ALERT_CONFIG

def get_model_path(model_type, sub_type=None):
    """
    获取模型路径
    :param model_type: 模型类型
    :param sub_type: 子类型
    :return: 模型路径
    """
    if model_type == "environment":
        return ENVIRONMENT_MODEL_CONFIG.get(sub_type, {}).get("model_path")
    elif model_type == "biology":
        return BIOLOGY_MODEL_CONFIG.get(sub_type, {}).get("model_path")
    elif model_type == "economic":
        return ECONOMIC_MODEL_CONFIG.get(sub_type, {}).get("model_path")
    return None

# 打印模型层配置
def print_model_layer_config():
    """打印模型层配置"""
    print("模型层配置:")
    print(f"  环境模型配置: {ENVIRONMENT_MODEL_CONFIG}")
    print(f"  生物模型配置: {BIOLOGY_MODEL_CONFIG}")
    print(f"  经济模型配置: {ECONOMIC_MODEL_CONFIG}")
    print(f"  数据配置: {DATA_CONFIG}")
    print(f"  预警配置: {ALERT_CONFIG}")

if __name__ == "__main__":
    print_model_layer_config()
