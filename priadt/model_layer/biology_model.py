# 生物模型模块

import numpy as np
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, mean_squared_error
from common.log_utils import get_logger
from common.exception_utils import raise_model_error
from priadt.model_layer.config import (
    BIOLOGY_MODEL_CONFIG, get_biology_model_config
)

logger = get_logger()

class GrowthModel:
    """生长预测模型"""
    
    def __init__(self, model_type="growth"):
        """
        初始化生长模型
        :param model_type: 模型类型
        """
        self.model_type = model_type
        self.config = get_biology_model_config(model_type)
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
        构建随机森林回归模型
        :return: 模型
        """
        try:
            model = RandomForestRegressor(
                n_estimators=self.config['n_estimators'],
                max_depth=self.config['max_depth'],
                min_samples_split=self.config['min_samples_split'],
                random_state=42
            )
            logger.debug("随机森林回归模型构建完成")
            return model
        except Exception as e:
            logger.error(f"模型构建失败: {e}")
            raise_model_error(str(e))
    
    def train(self, data, feature_cols, target_col):
        """
        训练模型
        :param data: 训练数据
        :param feature_cols: 特征列
        :param target_col: 目标列
        :return: 训练后的模型
        """
        try:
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
            
            # 保存模型
            self.save_model()
            
            logger.info(f"模型训练完成，RMSE: {rmse}")
            return self.model
        except Exception as e:
            logger.error(f"模型训练失败: {e}")
            raise_model_error(str(e))
    
    def predict(self, input_data):
        """
        预测生长情况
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
            
            logger.debug(f"生长预测完成，预测值: {prediction}")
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

class DiseaseModel:
    """病害预警模型"""
    
    def __init__(self, model_type="disease"):
        """
        初始化病害模型
        :param model_type: 模型类型
        """
        self.model_type = model_type
        self.config = get_biology_model_config(model_type)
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
        构建SVM分类模型
        :return: 模型
        """
        try:
            model = SVC(
                kernel=self.config['kernel'],
                C=self.config['C'],
                gamma=self.config['gamma'],
                probability=True,
                random_state=42
            )
            logger.debug("SVM分类模型构建完成")
            return model
        except Exception as e:
            logger.error(f"模型构建失败: {e}")
            raise_model_error(str(e))
    
    def train(self, data, feature_cols, target_col):
        """
        训练模型
        :param data: 训练数据
        :param feature_cols: 特征列
        :param target_col: 目标列
        :return: 训练后的模型
        """
        try:
            # 准备数据
            X_train, X_test, y_train, y_test = self.prepare_data(data, feature_cols, target_col)
            
            # 构建模型
            self.model = self.build_model()
            
            # 训练模型
            self.model.fit(X_train, y_train)
            
            # 评估模型
            y_pred = self.model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            report = classification_report(y_test, y_pred)
            
            # 保存模型
            self.save_model()
            
            logger.info(f"模型训练完成，准确率: {accuracy}")
            logger.debug(f"分类报告:\n{report}")
            return self.model
        except Exception as e:
            logger.error(f"模型训练失败: {e}")
            raise_model_error(str(e))
    
    def predict(self, input_data):
        """
        预测病害风险
        :param input_data: 输入数据
        :return: 预测标签和概率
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
            pred_label = self.model.predict(input_array)[0]
            pred_prob = self.model.predict_proba(input_array)[0][pred_label]
            
            logger.debug(f"病害预警完成，标签: {pred_label}, 概率: {pred_prob}")
            return pred_label, pred_prob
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

# 工具函数
def create_growth_model():
    """
    创建生长预测模型
    :return: GrowthModel实例
    """
    return GrowthModel()

def create_disease_model():
    """
    创建病害预警模型
    :return: DiseaseModel实例
    """
    return DiseaseModel()

# 示例使用
if __name__ == "__main__":
    # 生成生长预测模拟数据
    import random
    
    # 生长预测数据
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
    
    # 转换为DataFrame
    growth_df = pd.DataFrame(growth_data)
    
    # 创建生长模型
    growth_model = create_growth_model()
    
    # 训练模型
    feature_cols = ['temperature', 'dissolved_oxygen', 'feed_amount', 'fish_density']
    growth_model.train(growth_df, feature_cols, 'growth_rate')
    
    # 预测
    test_data = [[25, 8, 3, 10]]
    prediction = growth_model.predict(test_data)
    print(f"生长率预测值: {prediction}")
    
    # 病害预警数据
    disease_data = []
    for i in range(1000):
        ph = 6 + 3 * random.random()
        dissolved_oxygen = 3 + 7 * random.random()
        temperature = 15 + 15 * random.random()
        ammonia_nitrogen = 0.1 + 1.0 * random.random()
        
        # 生成标签：0-正常，1-病害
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
    
    # 转换为DataFrame
    disease_df = pd.DataFrame(disease_data)
    
    # 创建病害模型
    disease_model = create_disease_model()
    
    # 训练模型
    feature_cols = ['ph', 'dissolved_oxygen', 'temperature', 'ammonia_nitrogen']
    disease_model.train(disease_df, feature_cols, 'disease_label')
    
    # 预测
    test_data = [[7.5, 7.0, 28.5, 0.5]]
    label, prob = disease_model.predict(test_data)
    print(f"病害预警结果: 标签={label}, 概率={prob}")
