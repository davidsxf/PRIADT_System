# 模型训练工具

import os
import numpy as np
import pandas as pd
from common.log_utils import get_logger
from common.exception_utils import raise_model_error
from priadt.model_layer.environment_model import create_environment_model
from priadt.model_layer.biology_model import create_growth_model, create_disease_model
from priadt.model_layer.economic_model import create_economic_model

logger = get_logger()

class ModelTrainer:
    """模型训练器"""
    
    def __init__(self):
        """初始化模型训练器"""
        self.models = {
            'environment': create_environment_model(),
            'growth': create_growth_model(),
            'disease': create_disease_model(),
            'economic': create_economic_model()
        }
    
    def train_environment_model(self, data, target_col="dissolved_oxygen"):
        """
        训练环境模型
        :param data: 训练数据
        :param target_col: 目标列
        :return: 训练后的模型
        """
        try:
            model = self.models['environment']
            feature_cols = ['ph', 'dissolved_oxygen', 'temperature', 'ammonia_nitrogen', 'turbidity']
            model.train(data, feature_cols, target_col)
            logger.info("环境模型训练完成")
            return model
        except Exception as e:
            logger.error(f"环境模型训练失败: {e}")
            raise_model_error(str(e))
    
    def train_growth_model(self, data):
        """
        训练生长模型
        :param data: 训练数据
        :return: 训练后的模型
        """
        try:
            model = self.models['growth']
            feature_cols = ['temperature', 'dissolved_oxygen', 'feed_amount', 'fish_density']
            model.train(data, feature_cols, 'growth_rate')
            logger.info("生长模型训练完成")
            return model
        except Exception as e:
            logger.error(f"生长模型训练失败: {e}")
            raise_model_error(str(e))
    
    def train_disease_model(self, data):
        """
        训练病害模型
        :param data: 训练数据
        :return: 训练后的模型
        """
        try:
            model = self.models['disease']
            feature_cols = ['ph', 'dissolved_oxygen', 'temperature', 'ammonia_nitrogen']
            model.train(data, feature_cols, 'disease_label')
            logger.info("病害模型训练完成")
            return model
        except Exception as e:
            logger.error(f"病害模型训练失败: {e}")
            raise_model_error(str(e))
    
    def train_economic_model(self, data):
        """
        训练经济模型
        :param data: 训练数据
        :return: 训练后的模型
        """
        try:
            model = self.models['economic']
            model.train(data)
            logger.info("经济模型训练完成")
            return model
        except Exception as e:
            logger.error(f"经济模型训练失败: {e}")
            raise_model_error(str(e))
    
    def train_all_models(self, environment_data, growth_data, disease_data, economic_data):
        """
        训练所有模型
        :param environment_data: 环境数据
        :param growth_data: 生长数据
        :param disease_data: 病害数据
        :param economic_data: 经济数据
        :return: 训练结果
        """
        try:
            results = {}
            
            if environment_data is not None:
                results['environment'] = self.train_environment_model(environment_data)
            if growth_data is not None:
                results['growth'] = self.train_growth_model(growth_data)
            if disease_data is not None:
                results['disease'] = self.train_disease_model(disease_data)
            if economic_data is not None:
                results['economic'] = self.train_economic_model(economic_data)
            
            logger.info("所有模型训练完成")
            return results
        except Exception as e:
            logger.error(f"训练所有模型失败: {e}")
            raise_model_error(str(e))
    
    def get_model(self, model_type):
        """
        获取模型
        :param model_type: 模型类型
        :return: 模型实例
        """
        try:
            model = self.models.get(model_type)
            if not model:
                logger.error(f"模型类型不存在: {model_type}")
                raise_model_error(f"模型类型不存在: {model_type}")
            return model
        except Exception as e:
            logger.error(f"获取模型失败: {e}")
            raise_model_error(str(e))
    
    def evaluate_model(self, model_type, data):
        """
        评估模型
        :param model_type: 模型类型
        :param data: 评估数据
        :return: 评估结果
        """
        try:
            model = self.get_model(model_type)
            if model_type == 'environment':
                return model.evaluate(data)
            elif model_type == 'growth':
                # 生长模型评估
                feature_cols = ['temperature', 'dissolved_oxygen', 'feed_amount', 'fish_density']
                X = data[feature_cols].values
                y = data['growth_rate'].values
                y_pred = model.predict(X)
                mse = np.mean((y - y_pred) ** 2)
                rmse = np.sqrt(mse)
                return {'rmse': rmse}
            elif model_type == 'disease':
                # 病害模型评估
                feature_cols = ['ph', 'dissolved_oxygen', 'temperature', 'ammonia_nitrogen']
                X = data[feature_cols].values
                y = data['disease_label'].values
                y_pred = np.array([model.predict(x)[0] for x in X])
                accuracy = np.mean(y == y_pred)
                return {'accuracy': accuracy}
            elif model_type == 'economic':
                # 经济模型评估
                feature_cols = ['feed_cost', 'energy_cost', 'labor_cost', 'yield']
                X = data[feature_cols].values
                y = data['profit'].values
                y_pred = model.predict(X)
                mse = np.mean((y - y_pred) ** 2)
                rmse = np.sqrt(mse)
                r2 = 1 - (np.sum((y - y_pred) ** 2) / np.sum((y - np.mean(y)) ** 2))
                return {'rmse': rmse, 'r2': r2}
            else:
                logger.error(f"不支持的模型类型: {model_type}")
                raise_model_error(f"不支持的模型类型: {model_type}")
        except Exception as e:
            logger.error(f"评估模型失败: {e}")
            raise_model_error(str(e))
    
    def optimize_model(self, model_type, data):
        """
        优化模型
        :param model_type: 模型类型
        :param data: 训练数据
        :return: 优化后的模型
        """
        try:
            # 这里可以实现超参数优化
            logger.info(f"优化模型: {model_type}")
            # 重新训练模型
            if model_type == 'environment':
                return self.train_environment_model(data)
            elif model_type == 'growth':
                return self.train_growth_model(data)
            elif model_type == 'disease':
                return self.train_disease_model(data)
            elif model_type == 'economic':
                return self.train_economic_model(data)
            else:
                logger.error(f"不支持的模型类型: {model_type}")
                raise_model_error(f"不支持的模型类型: {model_type}")
        except Exception as e:
            logger.error(f"优化模型失败: {e}")
            raise_model_error(str(e))

# 工具函数
def create_model_trainer():
    """
    创建模型训练器
    :return: ModelTrainer实例
    """
    return ModelTrainer()

# 示例使用
if __name__ == "__main__":
    # 生成模拟数据
    import random
    from datetime import datetime, timedelta
    
    # 环境数据
    env_data = []
    start_time = datetime.now()
    for i in range(1000):
        timestamp = start_time + timedelta(hours=i)
        temperature = 25 + 5 * random.sin(i/24)
        dissolved_oxygen = 8 - 2 * random.sin(i/12) + 0.5 * random.random()
        ph = 7.5 + 0.5 * random.random()
        ammonia_nitrogen = 0.3 + 0.2 * random.random()
        turbidity = 20 + 10 * random.random()
        
        env_data.append({
            'timestamp': timestamp,
            'ph': ph,
            'dissolved_oxygen': dissolved_oxygen,
            'temperature': temperature,
            'ammonia_nitrogen': ammonia_nitrogen,
            'turbidity': turbidity
        })
    
    env_df = pd.DataFrame(env_data)
    
    # 生长数据
    growth_data = []
    for i in range(1000):
        temperature = 20 + 10 * random.random()
        dissolved_oxygen = 5 + 5 * random.random()
        feed_amount = 1 + 4 * random.random()
        fish_density = 5 + 15 * random.random()
        growth_rate = 0.1 + 0.5 * (temperature/30) * (dissolved_oxygen/10) * (feed_amount/5) / (fish_density/20)
        
        growth_data.append({
            'temperature': temperature,
            'dissolved_oxygen': dissolved_oxygen,
            'feed_amount': feed_amount,
            'fish_density': fish_density,
            'growth_rate': growth_rate
        })
    
    growth_df = pd.DataFrame(growth_data)
    
    # 病害数据
    disease_data = []
    for i in range(1000):
        ph = 6 + 3 * random.random()
        dissolved_oxygen = 3 + 7 * random.random()
        temperature = 15 + 15 * random.random()
        ammonia_nitrogen = 0.1 + 1.0 * random.random()
        
        if (ph < 6.5 or ph > 8.5) or dissolved_oxygen < 5 or temperature > 30 or ammonia_nitrogen > 0.5:
            label = 1
        else:
            label = 0
        
        disease_data.append({
            'ph': ph,
            'dissolved_oxygen': dissolved_oxygen,
            'temperature': temperature,
            'ammonia_nitrogen': ammonia_nitrogen,
            'disease_label': label
        })
    
    disease_df = pd.DataFrame(disease_data)
    
    # 经济数据
    economic_data = []
    for i in range(1000):
        feed_cost = 10000 + 40000 * random.random()
        energy_cost = 5000 + 15000 * random.random()
        labor_cost = 8000 + 20000 * random.random()
        yield_amount = 5000 + 15000 * random.random()
        profit = yield_amount * 10 - (feed_cost + energy_cost + labor_cost)
        
        economic_data.append({
            'feed_cost': feed_cost,
            'energy_cost': energy_cost,
            'labor_cost': labor_cost,
            'yield': yield_amount,
            'profit': profit
        })
    
    economic_df = pd.DataFrame(economic_data)
    
    # 创建训练器
    trainer = create_model_trainer()
    
    # 训练所有模型
    trainer.train_all_models(env_df, growth_df, disease_df, economic_df)
    
    # 评估模型
    env_eval = trainer.evaluate_model('environment', env_df.tail(200))
    print(f"环境模型评估结果: {env_eval}")
    
    growth_eval = trainer.evaluate_model('growth', growth_df.tail(200))
    print(f"生长模型评估结果: {growth_eval}")
    
    disease_eval = trainer.evaluate_model('disease', disease_df.tail(200))
    print(f"病害模型评估结果: {disease_eval}")
    
    economic_eval = trainer.evaluate_model('economic', economic_df.tail(200))
    print(f"经济模型评估结果: {economic_eval}")
