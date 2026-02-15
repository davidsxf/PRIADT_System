# 经济模型模块

import numpy as np
import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from common.log_utils import get_logger
from common.exception_utils import raise_model_error
from priadt.model_layer.config import (
    ECONOMIC_MODEL_CONFIG, get_economic_model_config
)

logger = get_logger()

class EconomicModel:
    """经济模型"""
    
    def __init__(self, model_type="cost_benefit"):
        """
        初始化经济模型
        :param model_type: 模型类型
        """
        self.model_type = model_type
        self.config = get_economic_model_config(model_type)
        self.model = None
    
    def prepare_data(self, data, feature_cols, target_col):
        """
        准备训练数据
        :param data: 输入数据
        :param feature_cols: 特征列
        :param target_col: 目标列
        :return: X_train, X_test, y_train, y_test
        """
        try:
            # 提取特征和目标
            X = data[feature_cols].values
            y = data[target_col].values
            
            # 分割训练集和测试集
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
            
            logger.debug(f"数据准备完成，训练集大小: {len(X_train)}, 测试集大小: {len(X_test)}")
            return X_train, X_test, y_train, y_test
        except Exception as e:
            logger.error(f"数据准备失败: {e}")
            raise_model_error(str(e))
    
    def build_model(self):
        """
        构建线性回归模型
        :return: 模型
        """
        try:
            model = LinearRegression()
            logger.debug("线性回归模型构建完成")
            return model
        except Exception as e:
            logger.error(f"模型构建失败: {e}")
            raise_model_error(str(e))
    
    def train(self, data, feature_cols=None, target_col=None):
        """
        训练模型
        :param data: 训练数据
        :param feature_cols: 特征列
        :param target_col: 目标列
        :return: 训练后的模型
        """
        try:
            if feature_cols is None:
                feature_cols = self.config['features']
            if target_col is None:
                target_col = self.config['target']
            
            # 准备数据
            X_train, X_test, y_train, y_test = self.prepare_data(data, feature_cols, target_col)
            
            # 构建模型
            self.model = self.build_model()
            
            # 训练模型
            self.model.fit(X_train, y_train)
            
            # 评估模型
            y_pred = self.model.predict(X_test)
            mse = mean_squared_error(y_test, y_pred)
            rmse = np.sqrt(mse)
            r2 = r2_score(y_test, y_pred)
            
            # 保存模型
            self.save_model()
            
            logger.info(f"模型训练完成，RMSE: {rmse}, R²: {r2}")
            return self.model
        except Exception as e:
            logger.error(f"模型训练失败: {e}")
            raise_model_error(str(e))
    
    def predict(self, input_data):
        """
        预测经济效益
        :param input_data: 输入数据
        :return: 预测值
        """
        try:
            if not self.model:
                self.load_model()
            
            # 转换为numpy数组
            if isinstance(input_data, pd.DataFrame):
                input_array = input_data.values
            elif isinstance(input_data, list):
                input_array = np.array(input_data).reshape(1, -1)
            else:
                input_array = input_data
            
            # 预测
            prediction = self.model.predict(input_array)
            
            logger.debug(f"经济效益预测完成，预测值: {prediction}")
            return prediction
        except Exception as e:
            logger.error(f"模型预测失败: {e}")
            raise_model_error(str(e))
    
    def save_model(self):
        """
        保存模型
        """
        try:
            if self.model:
                model_path = self.config['model_path']
                joblib.dump(self.model, model_path)
                logger.info(f"模型保存成功: {model_path}")
        except Exception as e:
            logger.error(f"模型保存失败: {e}")
            raise_model_error(str(e))
    
    def load_model(self):
        """
        加载模型
        """
        try:
            model_path = self.config['model_path']
            self.model = joblib.load(model_path)
            logger.info(f"模型加载成功: {model_path}")
        except Exception as e:
            logger.error(f"模型加载失败: {e}")
            raise_model_error(str(e))
    
    def calculate_cost_benefit(self, feed_cost, energy_cost, labor_cost, yield_amount):
        """
        计算成本收益
        :param feed_cost: 饲料成本
        :param energy_cost: 能源成本
        :param labor_cost: 人工成本
        :param yield_amount: 产量
        :return: 成本收益分析结果
        """
        try:
            # 总成本
            total_cost = feed_cost + energy_cost + labor_cost
            
            # 预测收益
            input_data = [[feed_cost, energy_cost, labor_cost, yield_amount]]
            profit = self.predict(input_data)[0]
            
            # 计算投资回报率
            roi = (profit - total_cost) / total_cost if total_cost > 0 else 0
            
            # 计算盈亏平衡点
            break_even_point = total_cost / yield_amount if yield_amount > 0 else 0
            
            result = {
                'total_cost': total_cost,
                'profit': profit,
                'roi': roi,
                'break_even_point': break_even_point,
                'yield_amount': yield_amount
            }
            
            logger.debug(f"成本收益分析完成: {result}")
            return result
        except Exception as e:
            logger.error(f"成本收益分析失败: {e}")
            raise_model_error(str(e))

# 工具函数
def create_economic_model(model_type="cost_benefit"):
    """
    创建经济模型
    :param model_type: 模型类型
    :return: EconomicModel实例
    """
    return EconomicModel(model_type)

# 示例使用
if __name__ == "__main__":
    # 生成经济模型模拟数据
    import random
    
    economic_data = []
    for i in range(1000):
        feed_cost = 10000 + 40000 * random.random()
        energy_cost = 5000 + 15000 * random.random()
        labor_cost = 8000 + 20000 * random.random()
        yield_amount = 5000 + 15000 * random.random()
        # 利润 = 产量*价格 - 成本
        # 假设价格为10元/单位
        profit = yield_amount * 10 - (feed_cost + energy_cost + labor_cost)
        
        economic_data.append({
            'feed_cost': feed_cost,
            'energy_cost': energy_cost,
            'labor_cost': labor_cost,
            'yield': yield_amount,
            'profit': profit
        })
    
    # 转换为DataFrame
    economic_df = pd.DataFrame(economic_data)
    
    # 创建经济模型
    economic_model = create_economic_model()
    
    # 训练模型
    economic_model.train(economic_df)
    
    # 计算成本收益
    test_data = {
        'feed_cost': 25000,
        'energy_cost': 10000,
        'labor_cost': 15000,
        'yield_amount': 10000
    }
    result = economic_model.calculate_cost_benefit(
        test_data['feed_cost'],
        test_data['energy_cost'],
        test_data['labor_cost'],
        test_data['yield_amount']
    )
    
    print("成本收益分析结果:")
    print(f"总成本: {result['total_cost']:.2f}")
    print(f"预计利润: {result['profit']:.2f}")
    print(f"投资回报率: {result['roi']:.2f}%")
    print(f"盈亏平衡点: {result['break_even_point']:.2f}")
