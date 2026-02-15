# 数据预处理模块

import pandas as pd
import numpy as np
from common.log_utils import get_logger
from common.exception_utils import raise_data_process_error
from priadt.data_layer.config import DATA_PREPROCESS_CONFIG

logger = get_logger()

class DataPreprocessor:
    """数据预处理器"""
    
    def __init__(self):
        """初始化数据预处理器"""
        self.config = DATA_PREPROCESS_CONFIG
        self.sigma_threshold = self.config['sigma_threshold']
        self.interpolate_method = self.config['interpolate_method']
        self.normalize_method = self.config['normalize_method']
        self.window_size = self.config['window_size']
    
    def preprocess_data(self, data):
        """
        完整数据预处理流程
        :param data: 原始数据（字典或DataFrame）
        :return: 预处理后的数据
        """
        try:
            # 转换为DataFrame
            if isinstance(data, dict):
                df = pd.DataFrame([data])
            else:
                df = pd.DataFrame(data)
            
            # 1. 数据清洗
            df = self.clean_data(df)
            
            # 2. 时间戳处理
            df = self.process_timestamp(df)
            
            # 3. 异常值检测与处理
            df = self.handle_outliers(df)
            
            # 4. 缺失值处理
            df = self.handle_missing_values(df)
            
            # 5. 数据标准化
            df = self.normalize_data(df)
            
            logger.debug("数据预处理完成")
            return df
        except Exception as e:
            logger.error(f"数据预处理失败: {e}")
            raise_data_process_error(str(e))
    
    def clean_data(self, df):
        """
        数据清洗
        :param df: 原始数据
        :return: 清洗后的数据
        """
        try:
            # 删除重复行
            df = df.drop_duplicates()
            
            # 重置索引
            df = df.reset_index(drop=True)
            
            logger.debug(f"数据清洗完成，剩余行数: {len(df)}")
            return df
        except Exception as e:
            logger.error(f"数据清洗失败: {e}")
            return df
    
    def process_timestamp(self, df):
        """
        时间戳处理
        :param df: 数据
        :return: 处理后的数据
        """
        try:
            if 'timestamp' in df.columns:
                # 转换为datetime类型
                df['timestamp'] = pd.to_datetime(df['timestamp'])
                # 设置为索引
                df = df.set_index('timestamp')
            logger.debug("时间戳处理完成")
            return df
        except Exception as e:
            logger.error(f"时间戳处理失败: {e}")
            return df
    
    def handle_outliers(self, df):
        """
        异常值检测与处理
        :param df: 数据
        :return: 处理后的数据
        """
        try:
            # 获取数值列
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            
            for col in numeric_cols:
                if col in ['node_id', 'timestamp']:
                    continue
                
                # 计算均值和标准差
                mean = df[col].mean()
                std = df[col].std()
                
                # 3σ原则检测异常值
                lower_bound = mean - self.sigma_threshold * std
                upper_bound = mean + self.sigma_threshold * std
                
                # 标记异常值
                outliers = (df[col] < lower_bound) | (df[col] > upper_bound)
                outlier_count = outliers.sum()
                
                if outlier_count > 0:
                    logger.debug(f"列 {col} 检测到 {outlier_count} 个异常值")
                    
                    # 用上下限替换异常值
                    df.loc[outliers, col] = np.clip(df.loc[outliers, col], lower_bound, upper_bound)
            
            logger.debug("异常值处理完成")
            return df
        except Exception as e:
            logger.error(f"异常值处理失败: {e}")
            return df
    
    def handle_missing_values(self, df):
        """
        缺失值处理
        :param df: 数据
        :return: 处理后的数据
        """
        try:
            # 检查缺失值
            missing_count = df.isnull().sum().sum()
            
            if missing_count > 0:
                logger.debug(f"检测到 {missing_count} 个缺失值")
                
                # 数值列使用线性插值
                numeric_cols = df.select_dtypes(include=[np.number]).columns
                df[numeric_cols] = df[numeric_cols].interpolate(method=self.interpolate_method)
                
                # 其他列使用向前填充
                df = df.fillna(method='ffill')
                df = df.fillna(method='bfill')
            
            logger.debug("缺失值处理完成")
            return df
        except Exception as e:
            logger.error(f"缺失值处理失败: {e}")
            return df
    
    def normalize_data(self, df):
        """
        数据标准化
        :param df: 数据
        :return: 标准化后的数据
        """
        try:
            if self.normalize_method == 'z-score':
                # Z-score标准化
                numeric_cols = df.select_dtypes(include=[np.number]).columns
                
                for col in numeric_cols:
                    if col in ['node_id']:
                        continue
                    
                    mean = df[col].mean()
                    std = df[col].std()
                    
                    if std > 0:
                        df[col] = (df[col] - mean) / std
            
            logger.debug("数据标准化完成")
            return df
        except Exception as e:
            logger.error(f"数据标准化失败: {e}")
            return df
    
    def denormalize_data(self, df, original_stats):
        """
        数据反标准化
        :param df: 标准化数据
        :param original_stats: 原始统计信息
        :return: 反标准化后的数据
        """
        try:
            if self.normalize_method == 'z-score':
                numeric_cols = df.select_dtypes(include=[np.number]).columns
                
                for col in numeric_cols:
                    if col in ['node_id'] and col in original_stats:
                        mean = original_stats[col]['mean']
                        std = original_stats[col]['std']
                        df[col] = df[col] * std + mean
            
            logger.debug("数据反标准化完成")
            return df
        except Exception as e:
            logger.error(f"数据反标准化失败: {e}")
            return df
    
    def get_original_stats(self, df):
        """
        获取原始数据统计信息
        :param df: 原始数据
        :return: 统计信息
        """
        try:
            stats = {}
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            
            for col in numeric_cols:
                if col in ['node_id']:
                    continue
                
                stats[col] = {
                    'mean': df[col].mean(),
                    'std': df[col].std(),
                    'min': df[col].min(),
                    'max': df[col].max()
                }
            
            logger.debug("获取原始数据统计信息完成")
            return stats
        except Exception as e:
            logger.error(f"获取原始数据统计信息失败: {e}")
            return {}

# 工具函数
def create_preprocessor():
    """
    创建数据预处理器
    :return: DataPreprocessor实例
    """
    return DataPreprocessor()

# 示例使用
if __name__ == "__main__":
    # 生成示例数据
    import random
    from datetime import datetime, timedelta
    
    # 生成模拟数据
    data = []
    start_time = datetime.now()
    
    for i in range(100):
        timestamp = start_time + timedelta(minutes=i)
        
        # 生成正常数据
        ph = round(random.uniform(6.5, 8.5), 2)
        dissolved_oxygen = round(random.uniform(5.0, 10.0), 2)
        temperature = round(random.uniform(20.0, 30.0), 2)
        
        # 偶尔生成异常值
        if i % 20 == 0:
            ph = round(random.uniform(4.0, 11.0), 2)
            dissolved_oxygen = round(random.uniform(1.0, 15.0), 2)
            temperature = round(random.uniform(15.0, 35.0), 2)
        
        # 偶尔生成缺失值
        if i % 25 == 0:
            ph = None
            dissolved_oxygen = None
        
        data.append({
            'timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S'),
            'node_id': 'sensor_001',
            'ph': ph,
            'dissolved_oxygen': dissolved_oxygen,
            'temperature': temperature,
            'ammonia_nitrogen': round(random.uniform(0.1, 1.0), 3),
            'turbidity': round(random.uniform(5.0, 50.0), 2)
        })
    
    # 创建预处理器
    preprocessor = create_preprocessor()
    
    # 预处理数据
    processed_data = preprocessor.preprocess_data(data)
    
    # 打印结果
    print("原始数据预览:")
    print(pd.DataFrame(data).head())
    print("\n预处理后数据预览:")
    print(processed_data.head())
    print(f"\n预处理前后行数: {len(data)} -> {len(processed_data)}")
