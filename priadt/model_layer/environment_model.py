# 环境模型模块

import numpy as np
import pandas as pd
import joblib
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.preprocessing import MinMaxScaler
from common.log_utils import get_logger
from common.exception_utils import raise_model_error
from priadt.model_layer.config import (
    ENVIRONMENT_MODEL_CONFIG, DATA_CONFIG, get_environment_model_config
)

logger = get_logger()

class LSTMModel(nn.Module):
    """PyTorch LSTM模型"""
    
    def __init__(self, input_size, hidden_units, dropout):
        super(LSTMModel, self).__init__()
        self.lstm1 = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_units,
            batch_first=True,
            bidirectional=False,
            num_layers=1
        )
        self.dropout1 = nn.Dropout(dropout)
        self.lstm2 = nn.LSTM(
            input_size=hidden_units,
            hidden_size=hidden_units,
            batch_first=True,
            bidirectional=False,
            num_layers=1
        )
        self.dropout2 = nn.Dropout(dropout)
        self.fc1 = nn.Linear(hidden_units, 25)
        self.fc2 = nn.Linear(25, 1)
    
    def forward(self, x):
        # 第一层LSTM
        out, _ = self.lstm1(x)
        out = self.dropout1(out)
        # 第二层LSTM
        out, _ = self.lstm2(out)
        out = self.dropout2(out)
        # 取最后一个时间步的输出
        out = out[:, -1, :]
        # 全连接层
        out = self.fc1(out)
        out = self.fc2(out)
        return out

class EnvironmentModel:
    """环境模型"""
    
    def __init__(self, model_type="lstm"):
        """
        初始化环境模型
        :param model_type: 模型类型
        """
        self.model_type = model_type
        self.config = get_environment_model_config(model_type)
        self.model = None
        self.scaler = None
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    
    def prepare_data(self, data, feature_cols, target_col, window_size=24):
        """
        准备训练数据
        :param data: 输入数据
        :param feature_cols: 特征列
        :param target_col: 目标列
        :param window_size: 时间窗口大小
        :return: X_train, y_train
        """
        try:
            # 提取特征和目标
            features = data[feature_cols].values
            target = data[target_col].values
            
            # 数据归一化
            self.scaler = MinMaxScaler(feature_range=(0, 1))
            scaled_features = self.scaler.fit_transform(features)
            
            # 构建时间序列数据
            X, y = [], []
            for i in range(len(scaled_features) - window_size):
                X.append(scaled_features[i:i+window_size])
                y.append(target[i+window_size])
            
            X = np.array(X)
            y = np.array(y)
            
            logger.debug(f"数据准备完成，X形状: {X.shape}, y形状: {y.shape}")
            return X, y
        except Exception as e:
            logger.error(f"数据准备失败: {e}")
            raise_model_error(str(e))
    
    def build_model(self, input_shape):
        """
        构建LSTM模型
        :param input_shape: 输入形状
        :return: 模型
        """
        try:
            input_size = input_shape[1]
            hidden_units = self.config['hidden_units']
            dropout = self.config['dropout']
            
            model = LSTMModel(input_size, hidden_units, dropout)
            model.to(self.device)
            
            logger.debug("LSTM模型构建完成")
            return model
        except Exception as e:
            logger.error(f"模型构建失败: {e}")
            raise_model_error(str(e))
    
    def train(self, data, feature_cols=None, target_col="dissolved_oxygen"):
        """
        训练模型
        :param data: 训练数据
        :param feature_cols: 特征列
        :param target_col: 目标列
        :return: 训练后的模型
        """
        try:
            if feature_cols is None:
                feature_cols = DATA_CONFIG['feature_columns']
            
            # 准备数据
            window_size = DATA_CONFIG['window_size']
            X_train, y_train = self.prepare_data(data, feature_cols, target_col, window_size)
            
            # 构建模型
            input_shape = (X_train.shape[1], X_train.shape[2])
            self.model = self.build_model(input_shape)
            
            # 转换为PyTorch张量
            X_train_tensor = torch.tensor(X_train, dtype=torch.float32).to(self.device)
            y_train_tensor = torch.tensor(y_train, dtype=torch.float32).to(self.device).unsqueeze(1)
            
            # 划分验证集
            val_split = int(len(X_train_tensor) * (1 - self.config['validation_split']))
            X_val_tensor = X_train_tensor[val_split:]
            y_val_tensor = y_train_tensor[val_split:]
            X_train_tensor = X_train_tensor[:val_split]
            y_train_tensor = y_train_tensor[:val_split]
            
            # 定义损失函数和优化器
            criterion = nn.MSELoss()
            optimizer = optim.Adam(self.model.parameters(), lr=self.config.get('learning_rate', 0.001))
            
            # 训练模型
            history = {'loss': [], 'val_loss': []}
            
            for epoch in range(self.config['epochs']):
                # 训练模式
                self.model.train()
                
                # 前向传播
                outputs = self.model(X_train_tensor)
                loss = criterion(outputs, y_train_tensor)
                
                # 反向传播
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()
                
                # 验证模式
                self.model.eval()
                with torch.no_grad():
                    val_outputs = self.model(X_val_tensor)
                    val_loss = criterion(val_outputs, y_val_tensor)
                
                # 记录损失
                history['loss'].append(loss.item())
                history['val_loss'].append(val_loss.item())
                
                if (epoch + 1) % 10 == 0:
                    logger.info(f"Epoch [{epoch+1}/{self.config['epochs']}], Loss: {loss.item():.4f}, Val Loss: {val_loss.item():.4f}")
            
            # 保存模型和scaler
            self.save_model()
            
            logger.info(f"模型训练完成，验证损失: {history['val_loss'][-1]}")
            return self.model
        except Exception as e:
            logger.error(f"模型训练失败: {e}")
            raise_model_error(str(e))
    
    def predict(self, data, feature_cols=None, forecast_horizon=24):
        """
        预测未来值
        :param data: 输入数据
        :param feature_cols: 特征列
        :param forecast_horizon: 预测 horizon
        :return: 预测值
        """
        try:
            if not self.model:
                self.load_model()
            
            if feature_cols is None:
                feature_cols = DATA_CONFIG['feature_columns']
            
            window_size = DATA_CONFIG['window_size']
            
            # 提取特征
            features = data[feature_cols].values
            
            # 归一化
            if not self.scaler:
                self.load_scaler()
            scaled_features = self.scaler.transform(features)
            
            # 获取最后一个窗口的数据
            last_window = scaled_features[-window_size:]
            last_window = np.reshape(last_window, (1, window_size, len(feature_cols)))
            
            # 转换为PyTorch张量
            current_window = torch.tensor(last_window, dtype=torch.float32).to(self.device)
            
            # 滚动预测
            predictions = []
            
            # 预测模式
            self.model.eval()
            with torch.no_grad():
                for _ in range(forecast_horizon):
                    # 预测下一个值
                    pred = self.model(current_window).item()
                    predictions.append(pred)
                    
                    # 更新窗口 - 只预测溶解氧，其他特征保持不变
                    # 获取当前窗口的最后一个时间步的特征
                    last_features = current_window[:, -1, :].cpu().numpy()
                    # 更新溶解氧特征（假设溶解氧是第一个特征）
                    last_features[0, 0] = pred
                    # 创建新的特征向量
                    next_feature = last_features
                    next_feature_tensor = torch.tensor(next_feature, dtype=torch.float32).to(self.device).unsqueeze(0)
                    # 移除第一个时间步，添加新的时间步
                    current_window = torch.cat([current_window[:, 1:, :], next_feature_tensor], dim=1)
            
            logger.debug(f"预测完成，预测长度: {len(predictions)}")
            return np.array(predictions)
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
                # 保存模型状态
                torch.save({
                    'model_state_dict': self.model.state_dict(),
                    'config': self.config
                }, model_path)
                logger.info(f"模型保存成功: {model_path}")
            
            if self.scaler:
                scaler_path = self.config['scaler_path']
                joblib.dump(self.scaler, scaler_path)
                logger.info(f"Scaler保存成功: {scaler_path}")
        except Exception as e:
            logger.error(f"模型保存失败: {e}")
            raise_model_error(str(e))
    
    def load_model(self):
        """
        加载模型
        """
        try:
            model_path = self.config['model_path']
            # 加载模型状态
            checkpoint = torch.load(model_path, map_location=self.device)
            
            # 构建模型
            input_size = len(DATA_CONFIG['feature_columns'])
            hidden_units = self.config['hidden_units']
            dropout = self.config['dropout']
            
            self.model = LSTMModel(input_size, hidden_units, dropout)
            self.model.load_state_dict(checkpoint['model_state_dict'])
            self.model.to(self.device)
            self.model.eval()
            
            logger.info(f"模型加载成功: {model_path}")
        except Exception as e:
            logger.error(f"模型加载失败: {e}")
            raise_model_error(str(e))
    
    def load_scaler(self):
        """
        加载scaler
        """
        try:
            scaler_path = self.config['scaler_path']
            self.scaler = joblib.load(scaler_path)
            logger.info(f"Scaler加载成功: {scaler_path}")
        except Exception as e:
            logger.error(f"Scaler加载失败: {e}")
            raise_model_error(str(e))
    
    def evaluate(self, data, feature_cols=None, target_col="dissolved_oxygen"):
        """
        评估模型
        :param data: 评估数据
        :param feature_cols: 特征列
        :param target_col: 目标列
        :return: 评估指标
        """
        try:
            if not self.model:
                self.load_model()
            
            if feature_cols is None:
                feature_cols = DATA_CONFIG['feature_columns']
            
            # 准备数据
            window_size = DATA_CONFIG['window_size']
            X_test, y_test = self.prepare_data(data, feature_cols, target_col, window_size)
            
            # 转换为PyTorch张量
            X_test_tensor = torch.tensor(X_test, dtype=torch.float32).to(self.device)
            y_test_tensor = torch.tensor(y_test, dtype=torch.float32).to(self.device).unsqueeze(1)
            
            # 评估模型
            criterion = nn.MSELoss()
            self.model.eval()
            with torch.no_grad():
                outputs = self.model(X_test_tensor)
                loss = criterion(outputs, y_test_tensor).item()
            
            logger.info(f"模型评估完成，损失: {loss}")
            return loss
        except Exception as e:
            logger.error(f"模型评估失败: {e}")
            raise_model_error(str(e))

# 工具函数
def create_environment_model(model_type="lstm"):
    """
    创建环境模型
    :param model_type: 模型类型
    :return: EnvironmentModel实例
    """
    return EnvironmentModel(model_type)

# 示例使用
if __name__ == "__main__":
    # 生成模拟数据
    import random
    from datetime import datetime, timedelta
    
    # 生成模拟数据
    data = []
    start_time = datetime.now()
    
    for i in range(1000):
        timestamp = start_time + timedelta(hours=i)
        
        # 生成相关数据
        temperature = 25 + 5 * random.sin(i/24)
        dissolved_oxygen = 8 - 2 * random.sin(i/12) + 0.5 * random.random()
        ph = 7.5 + 0.5 * random.random()
        ammonia_nitrogen = 0.3 + 0.2 * random.random()
        turbidity = 20 + 10 * random.random()
        
        data.append({
            'timestamp': timestamp,
            'ph': ph,
            'dissolved_oxygen': dissolved_oxygen,
            'temperature': temperature,
            'ammonia_nitrogen': ammonia_nitrogen,
            'turbidity': turbidity
        })
    
    # 转换为DataFrame
    df = pd.DataFrame(data)
    df.set_index('timestamp', inplace=True)
    
    # 创建模型
    model = create_environment_model()
    
    # 训练模型
    model.train(df)
    
    # 预测
    predictions = model.predict(df.tail(48))
    print(f"未来24小时溶解氧预测值: {predictions}")
    
    # 评估模型
    loss = model.evaluate(df.tail(200))
    print(f"模型损失: {loss}")
