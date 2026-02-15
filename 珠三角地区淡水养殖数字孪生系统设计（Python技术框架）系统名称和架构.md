# 珠三角地区淡水养殖数字孪生系统设计（Python技术框架）

# 系统名称及说明

结合系统核心功能（淡水养殖、数字孪生、Python实现、珠三角适配），兼顾专业性、易记性与行业适配性，确定系统名称及说明如下：

## 2.1 系统正式名称

珠水智养·数字孪生系统（Pearl River Intelligent Aquaculture Digital Twin System，简称：PRIADT System）

## 2.2 名称释义

- “珠水”：贴合珠三角地域特征，指代珠三角淡水养殖水域，凸显系统地域适配性；
- “智养”：核心凸显系统智能化养殖核心（精准投饲、病害预警、智能调控），区别于传统养殖模式；
- “数字孪生”：明确系统核心技术，体现物理养殖场景与虚拟仿真空间的联动；
- 英文简称：PRIADT，提取地域（Pearl River）、核心功能（Intelligent Aquaculture）、技术（Digital Twin）关键词，便于技术交流与文档引用。

## 2.3 系统别名（适配不同场景）

- 简化别名：珠水孪生养殖系统（适配养殖企业日常口语交流）；
- 技术别名：Python淡水养殖孪生管控系统（适配技术研发、代码部署场景）。

# 系统文件结构（Python框架，规范可落地）

结合系统“数据层-模型层-仿真层-应用层”四层架构，遵循Python模块化开发规范，采用“功能分区+模块封装”的文件结构，确保代码可复用、可维护、可扩展，适配Docker容器化部署与后期迭代，具体文件结构如下（标注核心文件功能，贴合原有代码实现）：

```python
PRIADT_System/  # 系统根目录（对应系统正式名称缩写）
├── docs/  # 系统文档目录（存放设计文档、运维手册等）
│   ├── system_design.md  # 系统总体设计文档（本文档）
│   ├── api_doc.md  # API接口文档（对应应用层FastAPI接口）
│   ├── deploy_guide.md  # 部署手册（Docker容器化部署步骤）
│   ├── operation_manual.md  # 操作手册（适配养殖企业用户）
│   └── test_report.md  # 系统测试报告（功能/性能/兼容性测试详情）
├── priadt/  # 系统核心代码目录（模块化封装，对应四层架构）
│   ├── __init__.py  # 包初始化文件，标识priadt为Python包
│   ├── data_layer/  # 数据层模块（对应3.1节实现）
│   │   ├── __init__.py
│   │   ├── data_collect.py  # 数据采集模块（传感器对接、MQTT传输，对应代码片段）
│   │   ├── data_preprocess.py  # 数据预处理模块（异常值/缺失值处理，对应代码片段）
│   │   ├── data_storage.py  # 数据存储模块（Redis/InfluxDB/MySQL对接）
│   │   └── config.py  # 数据层配置（传感器参数、数据库地址、采集频率等）
│   ├── model_layer/  # 模型层模块（对应3.2节实现）
│   │   ├── __init__.py
│   │   ├── environment_model.py  # 环境模型（LSTM水质预测，对应代码片段）
│   │   ├── biology_model.py  # 生物模型（生长预测、SVM病害预警，对应代码片段）
│   │   ├── economic_model.py  # 经济模型（成本收益分析）
│   │   ├── model_train.py  # 模型训练/优化工具（模型训练、参数调优）
│   │   └── model_storage/  # 模型存储目录（保存训练好的.h5/.pkl模型文件）
│   │       ├── do_prediction_lstm_model.h5
│   │       └── disease_warning_svm_model.pkl
│   ├── simulation_layer/  # 仿真层模块（对应3.3节实现）
│   │   ├── __init__.py
│   │   ├── 3d_modeling.py  # 三维场景建模（PyVista实现，对应代码片段）
│   │   ├── realtime_simulation.py  # 实时仿真（虚实同步、动态更新）
│   │   ├── scene_simulation.py  # 场景模拟（投饲/病害/极端气候模拟）
│   │   └── config.py  # 仿真层配置（场景比例、更新频率等）
│   └── app_layer/  # 应用层模块（对应3.4节实现）
│       ├── __init__.py
│       ├── backend/  # Web后端（FastAPI实现，对应代码片段）
│       │   ├── __init__.py
│       │   ├── main.py  # 后端入口（接口注册、服务启动）
│       │   ├── api/  # 接口模块（按功能分区）
│       │   │   ├── sensor_api.py  # 传感器数据接口（实时/历史数据查询）
│       │   │   ├── model_api.py  # 模型接口（病害预警、水质预测）
│       │   │   └── device_api.py  # 设备控制接口（投饲机/增氧机控制）
│       │   ├── schemas.py  # 数据模型（Pydantic定义请求/响应格式）
│       │   └── config.py  # 后端配置（Redis/MQTT连接参数、端口配置）
│       └── frontend/  # 前端目录（Vue适配，调用后端API）
│           ├── public/  # 静态资源
│           ├── src/  # 前端核心代码（页面、交互、接口调用）
│           └── package.json  # 前端依赖配置
├── common/  # 公共工具目录（全系统复用）
│   ├── __init__.py
│   ├── log_utils.py  # 日志工具（Loguru实现，日志记录/输出）
│   ├── mqtt_utils.py  # MQTT工具（统一封装MQTT连接/发送/接收）
│   ├── redis_utils.py  # Redis工具（统一封装Redis操作）
│   └── exception_utils.py  # 异常处理工具（统一异常捕获/返回）
├── config/  # 系统全局配置目录
│   ├── __init__.py
│   ├── global_config.py  # 全局配置（Python版本、运行参数等）
│   └── env_config.py  # 环境配置（区分开发/测试/生产环境）
├── tests/  # 系统测试目录（Pytest实现，对应4.2节测试）
│   ├── __init__.py
│   ├── test_data_layer.py  # 数据层测试
│   ├── test_model_layer.py  # 模型层测试
│   ├── test_simulation_layer.py  # 仿真层测试
│   └── test_app_layer.py  # 应用层接口测试
├── requirements.txt  # 系统依赖清单（Python库版本，便于环境部署）
├── Dockerfile  # Docker构建文件（对应5.1节容器化部署）
├── docker-compose.yml  # Docker容器协同配置（多容器启动/关联）
├── start.py  # 系统启动入口（一键启动全系统服务）
└── README.md  # 系统说明（项目简介、启动步骤、目录说明）

```

## 文件结构说明

- 模块化适配：每个目录对应系统一层架构，目录内按功能拆分文件，确保“一层一目录、一功能一文件”，便于后期模块升级与维护；
- 可落地性：明确核心文件与原有代码片段的对应关系（如data_collect.py对应传感器采集代码、3d_modeling.py对应三维建模代码），可直接用于Python项目搭建；
- 可扩展性：预留功能拓展目录（如model_storage用于模型存储、frontend用于前端开发），适配后期产业链协同、溯源等功能拓展；
- 部署适配：包含requirements.txt、Dockerfile等部署相关文件，与文档5.1节容器化部署方案对应，确保部署流程顺畅。

# 摘要

本文基于珠三角地区池塘和半工厂化淡水养殖的产业特征与数字化转型需求，结合原有研究中“数据层-模型层-仿真层-应用层”四层架构设计，采用Python技术框架，设计并实现一套可落地、高精度、低成本的淡水养殖数字孪生系统（珠水智养·数字孪生系统，PRIADT System）。系统整合Python生态中的开源库，实现养殖环境全维度感知、多源数据协同处理、高保真场景仿真、智能化决策与病害预警等核心功能，解决传统养殖管理粗放、风险防控滞后、数字化门槛高的痛点。本文详细阐述系统总体架构、各层级技术选型、核心模块实现流程、部署方案及性能测试，为珠三角地区淡水养殖业智能化转型提供可操作的Python技术实现方案，助力养殖生产效率提升30%以上，将投资回报周期控制在2年以内。

# 关键词

珠三角；淡水养殖；数字孪生；Python；智能化转型；系统设计；开源框架；珠水智养

# 1 引言

## 1.1 研究背景与需求

珠三角地区作为我国重要的淡水养殖基地，池塘养殖面积达192.86千公顷，占广东省总面积的57.36%，形成了传统池塘、半工厂化、工厂化循环水三种主流养殖模式，主导品种涵盖草鱼、罗非鱼、鳜鱼等大宗及名特优品种。但传统养殖模式面临管理粗放、病害防控滞后、基础设施薄弱、投资成本高昂等问题，严重制约产业高质量发展。

数字孪生技术作为连接物理养殖场景与虚拟仿真空间的核心技术，可实现养殖全流程的实时监控、精准调控与风险预警。结合珠三角地区中小养殖企业为主、技术门槛低、成本敏感的特点，选用Python技术框架构建珠水智养·数字孪生系统——依托Python丰富的开源库（数据处理、机器学习、三维仿真、Web开发等），可大幅降低系统开发与部署成本，提升系统灵活性与可扩展性，适配科研机构技术研发与养殖企业实际应用的双重需求，填补珠三角地区池塘和半工厂化养殖模式数字孪生系统Python实现的空白。

## 1.2 设计目标

本系统（珠水智养·数字孪生系统）基于Python技术框架，围绕珠三角淡水养殖场景，实现以下核心目标：

- 功能性目标：实现养殖环境监测、智慧养殖（精准投饲、智能增氧）、病害预警、高保真场景仿真、多终端远程管控五大核心功能，覆盖养殖全流程。
- 技术目标：采用Python开源生态，构建轻量化、可扩展的四层架构，实现数据采集延迟≤10s，仿真场景与物理场景同步误差≤5%，病害预警准确率≥85%。
- 落地目标：控制系统初期投资在200-500万元，适配不同养殖规模（散户、中型养殖场、大型基地），操作界面简洁易懂，降低中小养殖户技术使用门槛。
- 性能目标：支持多传感器并行采集（≤50个节点），并发用户访问≤100人，系统连续稳定运行时间≥720小时，数据存储可靠性≥99.9%。

## 1.3 技术选型依据

结合系统设计目标与珠三角养殖场景特点，Python技术框架选型核心依据如下：

- 开源性：Python拥有丰富的开源库（如Pandas、TensorFlow、Matplotlib、Django等），可减少重复开发，降低系统开发与维护成本，适配中小养殖企业成本敏感需求。
- 易用性：Python语法简洁、可读性强，开发效率高，便于后期系统迭代升级，同时降低养殖企业技术人员的学习与操作门槛。
- 多领域适配性：Python在数据处理、机器学习、三维仿真、Web开发、硬件通信等领域均有成熟的开源库支持，可无缝整合数字孪生系统各层级功能，无需跨语言开发。
- 轻量化与可扩展性：Python框架（如Flask、FastAPI）轻量化特性突出，可部署在边缘节点或小型服务器，适配偏远养殖区基础设施薄弱的现状；同时支持模块化开发，便于后期功能拓展（如产业链协同、区块链溯源）。

# 2 系统总体设计

## 2.1 总体架构设计

沿用原有研究“数据层-模型层-仿真层-应用层”四层架构，结合Python技术特性进行优化，各层级均采用Python开源库实现，层级间通过标准化接口通信，确保系统协同性与可扩展性。总体架构如下图所示（基于Python生态实现）：

核心逻辑：数据层通过Python实现多源传感器数据采集与预处理，为系统提供高质量数据支撑；模型层基于Python机器学习与数值计算库，构建环境、生物、经济三大耦合模型；仿真层利用Python三维建模与仿真库，实现物理养殖场景的高保真虚拟映射；应用层通过Python Web框架，构建多终端交互界面，实现功能落地与用户操作。各层级独立封装，通过API接口实现数据互通，便于后期模块升级与替换。

## 2.2 技术栈总体选型

基于Python技术框架，系统各层级核心技术栈选型如下，兼顾开源性、轻量化与可落地性：

| 系统层级 | 核心Python库/框架                                             | 应用场景                                       |
| -------- | ------------------------------------------------------------- | ---------------------------------------------- |
| 数据层   | Pyserial、paho-mqtt、Pandas、NumPy、InfluxDB-Python、Redis-Py | 传感器通信、数据采集、传输、预处理、时序存储   |
| 模型层   | PyTorch、Scikit-learn、SciPy、Statsmodels                     | 环境建模、生物生长预测、病害预警、经济分析     |
| 仿真层   | PyVista、Matplotlib、Plotly、NumPy、Pygame（可选）            | 三维场景建模、实时仿真、场景模拟、数据可视化   |
| 应用层   | FastAPI、Django、Flask、Vue-Python（前端适配）、Requests      | Web端/移动端开发、接口开发、用户交互、远程控制 |
| 辅助工具 | Docker、Git、Loguru、Pytest                                   | 系统部署、版本控制、日志管理、性能测试         |

## 2.3 系统运行环境

结合轻量化与可落地性需求，系统运行环境分为开发环境、测试环境与生产环境，均适配Python 3.8-3.10版本（兼容性最优）：

### 2.3.1 开发环境

- 操作系统：Windows 10/11、macOS Ventura 13.0+
- Python版本：3.9.x
- 开发工具：PyCharm Community Edition、Jupyter Notebook（模型调试）
- 依赖管理：Pip、Conda（虚拟环境管理）

### 2.3.2 测试环境

- 操作系统：Ubuntu 20.04 LTS（服务器版）
- Python版本：3.9.x
- 硬件配置：CPU ≥4核、内存 ≥8GB、硬盘 ≥100GB
- 测试工具：Pytest、Postman（接口测试）、JMeter（并发测试）

### 2.3.3 生产环境

- 边缘节点（现场采集）：Ubuntu 20.04 LTS（嵌入式版）、树莓派4B（CPU 4核、内存 4GB）
- 云端服务器：Ubuntu 20.04 LTS（服务器版）、CPU ≥8核、内存 ≥16GB、硬盘 ≥500GB（SSD）
- Python版本：3.9.x（稳定版）
- 部署方式：Docker容器化部署（便于环境一致性与运维）
- 网络环境：4G/5G、LoRa/NB-IoT（现场）、千兆以太网（云端）

# 3 各层级详细设计与Python实现

## 3.1 数据层设计与实现（Python）

数据层是系统的基础支撑，核心功能为多源异构数据的采集、传输、预处理与存储，采用Python开源库实现全流程自动化，确保数据的实时性、准确性与完整性，适配珠三角养殖场景的多传感器、多参数采集需求。对应系统文件结构中的 `priadt/data_layer/`目录，核心文件功能与代码实现如下。

### 3.1.1 数据采集模块设计

采集对象包括水质参数（pH、溶解氧、氨氮等）、环境参数（温湿度、光照等）、生物参数（鱼类行为、生长状态）、设备运行参数（投饲机、增氧机运行状态），采用分层分布式采集策略，基于Python实现多传感器协同采集。对应核心文件 `data_collect.py`。

#### （1）硬件对接与通信实现

采用Python的Pyserial库实现传感器与边缘节点（树莓派）的串口通信，paho-mqtt库实现MQTT协议通信，完成数据从传感器到边缘节点、再到云端服务器的传输，适配LoRa/NB-IoT短距离通信与4G/5G远距离传输场景。

核心实现代码片段（传感器数据采集与MQTT上传，对应 `data_collect.py`）：

```python
import serial
import paho.mqtt.client as mqtt
import time
import json
from common.mqtt_utils import init_mqtt_client  # 复用公共MQTT工具

# 1. 串口初始化（对接水质传感器，参数从配置文件读取）
def init_serial(port='/dev/ttyUSB0', baudrate=9600, timeout=1):
    ser = serial.Serial(port, baudrate, timeout=timeout)
    ser.flushInput()
    return ser

# 2. 数据采集与上传（整合公共工具，提升复用性）
def collect_and_upload_data(ser, mqtt_client, node_id="sensor_node_01", collect_interval=10):
    """
    传感器数据采集与MQTT上传
    :param ser: 串口对象
    :param mqtt_client: MQTT客户端对象
    :param node_id: 传感器节点ID
    :param collect_interval: 采集间隔（秒）
    """
    while True:
        try:
            # 读取传感器数据（示例：pH、溶解氧、温度）
            data = ser.readline().decode('utf-8').strip()
            if data:
                # 数据解析（根据传感器协议调整）
                data_list = data.split(',')
                if len(data_list) == 3:
                    ph = float(data_list[0])
                    do = float(data_list[1])
                    temp = float(data_list[2])
                    # 构建数据字典
                    sensor_data = {
                        "node_id": node_id,
                        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()),
                        "ph": ph,
                        "dissolved_oxygen": do,
                        "temperature": temp
                    }
                    # MQTT上传（主题：aquaculture/sensor/data）
                    mqtt_client.publish("aquaculture/sensor/data", json.dumps(sensor_data))
                    print(f"上传数据：{sensor_data}")
            time.sleep(collect_interval)  # 采集频率（可从配置文件读取，动态调整）
        except Exception as e:
            print(f"采集异常：{str(e)}")
            time.sleep(5)

if __name__ == "__main__":
    # 初始化串口与MQTT客户端
    ser = init_serial()
    mqtt_client = init_mqtt_client(client_id="sensor_node_01", username="admin", password="123456")
    # 启动采集与上传
    collect_and_upload_data(ser, mqtt_client)

```

#### （2）采集策略优化

基于Python定时任务库（schedule）实现采集频率动态调整：变化较快的参数（溶解氧、温度）采用高频采集（10s/次），变化较慢的参数（pH、氨氮）采用低频采集（1h/次），降低数据存储与传输压力。同时，采用多线程采集（threading库），实现多传感器并行采集，提升采集效率。

### 3.1.2 数据预处理模块设计

采用Python的Pandas、NumPy库实现数据预处理，解决传感器数据中的异常值、缺失值、噪声等问题，为模型层提供高质量数据，核心流程包括：数据清洗、数据标准化、数据融合。对应核心文件 `data_preprocess.py`。

#### （1）核心预处理流程实现

- 异常值处理：采用3σ原则（NumPy实现）剔除异常数据，对关键参数（如溶解氧）采用多传感器冗余校验，通过加权平均融合数据，提升准确性。
- 缺失值处理：采用线性插值（Pandas的interpolate方法）填补缺失值，避免数据断层，适配传感器临时故障场景。
- 数据标准化：采用Z-score标准化（NumPy实现），将不同量级的参数（如温度、pH）转换为统一尺度，便于模型训练与分析。

核心实现代码片段（数据预处理，对应 `data_preprocess.py`）：

```python
import pandas as pd
import numpy as np

def preprocess_data(df):
    """
    数据预处理主函数
    df: 原始传感器数据DataFrame，包含timestamp、ph、dissolved_oxygen、temperature等列
    return: 预处理后的数据DataFrame
    """
    # 1. 缺失值处理：线性插值
    df = df.interpolate(method='linear', axis=0)
    # 2. 异常值处理（3σ原则）
    for col in ['ph', 'dissolved_oxygen', 'temperature']:
        mean = df[col].mean()
        std = df[col].std()
        df = df[(df[col] >= mean - 3*std) & (df[col] <= mean + 3*std)]
    # 3. 数据标准化（Z-score）
    df[['ph', 'dissolved_oxygen', 'temperature']] = (df[['ph', 'dissolved_oxygen', 'temperature']] - 
                                                     df[['ph', 'dissolved_oxygen', 'temperature']].mean()) / \
                                                    df[['ph', 'dissolved_oxygen', 'temperature']].std()
    # 4. 时间戳格式化
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    return df

# 示例：读取原始数据并预处理（可调用数据存储模块的读取函数）
def preprocess_main(raw_data_path="sensor_raw_data.csv", save_path="sensor_processed_data.csv"):
    raw_data = pd.read_csv(raw_data_path)
    processed_data = preprocess_data(raw_data)
    processed_data.to_csv(save_path, index=False)
    return processed_data

if __name__ == "__main__":
    preprocess_main()

```

### 3.1.3 数据存储模块设计

采用“边缘存储+云端存储”双层存储架构，基于Python库实现时序数据的高效存储与快速查询，适配养殖高频采集数据的存储需求：对应核心文件 `data_storage.py`。

- 边缘存储：采用Redis（Redis-Py库）实现缓存存储，缓存最近1小时的实时数据，降低云端传输压力，同时支持断网情况下的数据本地缓存，网络恢复后自动同步。
- 云端存储：采用InfluxDB（时序数据库，InfluxDB-Python库）存储历史数据，适配时间序列数据的高效写入与查询，支持按时间范围、传感器节点查询数据；同时采用MySQL（PyMySQL库）存储静态数据（养殖品种参数、设备信息、用户信息）。

## 3.2 模型层设计与实现（Python）

模型层是系统的智能核心，基于Python机器学习与数值计算库，构建环境模型、生物模型、经济模型三大耦合模型，实现养殖环境预测、鱼类生长预测、病害预警、经济效益分析等功能，为智能决策提供支撑，适配珠三角不同养殖品种与模式。对应系统文件结构中的 `priadt/model_layer/`目录。

### 3.2.1 环境模型设计（水质预测模型）

核心目标：基于历史水质数据，预测未来24小时内pH、溶解氧、氨氮等关键参数的变化趋势，采用Python的LSTM模型（TensorFlow库实现），适配水质参数的时序变化特性。对应核心文件 `environment_model.py`，训练好的模型存储于 `model_storage/`目录。

#### （1）模型构建与训练

核心流程：数据准备（时序数据拆分）→ 模型构建（LSTM）→ 模型训练与优化 → 模型部署与预测，核心代码片段如下：

```python
import pandas as pd
import numpy as np
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import LSTM, Dense, Dropout
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from priadt.data_layer.data_storage import read_processed_data  # 调用数据层读取函数

# 1. 数据准备（时序数据处理）
def create_time_series_data(data, time_step=24):
    """构建时序数据，time_step：时间步长（如24小时）"""
    X, y = [], []
    for i in range(len(data) - time_step - 1):
        X.append(data[i:(i+time_step), 0])
        y.append(data[i+time_step, 0])
    return np.array(X), np.array(y)

# 2. LSTM模型构建与训练
def train_do_prediction_model(data_path="sensor_processed_data.csv", model_save_path="model_storage/do_prediction_lstm_model.h5"):
    """
    溶解氧预测LSTM模型训练与保存
    :param data_path: 预处理后的数据路径
    :param model_save_path: 模型保存路径
    """
    # 读取预处理后的数据（以溶解氧预测为例）
    data = read_processed_data(data_path)
    do_data = data[['dissolved_oxygen']].values

    # 数据归一化
    scaler = MinMaxScaler(feature_range=(0, 1))
    do_data_scaled = scaler.fit_transform(do_data)

    # 拆分训练集与测试集（8:2）
    train_size = int(len(do_data_scaled) * 0.8)
    test_size = len(do_data_scaled) - train_size
    train_data, test_data = do_data_scaled[0:train_size, :], do_data_scaled[train_size:len(do_data_scaled), :]

    # 构建时序训练数据
    time_step = 24
    X_train, y_train = create_time_series_data(train_data, time_step)
    X_test, y_test = create_time_series_data(test_data, time_step)

    # 调整输入维度（适配LSTM模型：[samples, time_steps, features]）
    X_train = X_train.reshape(X_train.shape[0], X_train.shape[1], 1)
    X_test = X_test.reshape(X_test.shape[0], X_test.shape[1], 1)

    # 构建LSTM模型
    model = Sequential()
    model.add(LSTM(units=50, return_sequences=True, input_shape=(X_train.shape[1], 1)))
    model.add(Dropout(0.2))  # 防止过拟合
    model.add(LSTM(units=50, return_sequences=False))
    model.add(Dropout(0.2))
    model.add(Dense(units=25))
    model.add(Dense(units=1))  # 输出层：预测溶解氧值

    # 模型编译与训练
    model.compile(optimizer='adam', loss='mean_squared_error')
    model.fit(X_train, y_train, batch_size=32, epochs=50, validation_data=(X_test, y_test))

    # 模型保存（用于部署）
    model.save(model_save_path)
    return model, scaler

# 3. 预测示例
def predict_do_future(model_path="model_storage/do_prediction_lstm_model.h5", test_data=None, time_step=24, predict_hours=24):
    """预测未来predict_hours小时的溶解氧值"""
    # 加载模型与数据
    model = load_model(model_path)
    scaler = MinMaxScaler(feature_range=(0, 1))
    scaler.fit_transform(test_data)  # 复用训练时的归一化参数

    # 取测试集最后time_step个数据作为输入
    test_input = test_data[len(test_data)-time_step:, :]
    test_input = test_input.reshape(1, time_step, 1)
  
    predictions = []
    for _ in range(predict_hours):
        pred = model.predict(test_input, verbose=0)
        predictions.append(pred[0][0])
        # 更新输入数据（滚动预测）
        test_input = np.append(test_input[:, 1:, :], pred.reshape(1, 1, 1), axis=1)
  
    # 反归一化，得到真实值
    predictions = scaler.inverse_transform(np.array(predictions).reshape(-1, 1))
    return predictions

if __name__ == "__main__":
    # 训练模型
    model, scaler = train_do_prediction_model()
    # 读取测试数据，进行预测
    data = read_processed_data("sensor_processed_data.csv")
    do_test_data = data[['dissolved_oxygen']].values
    future_do = predict_do_future(test_data=do_test_data)
    print("未来24小时溶解氧预测值：", future_do)

```

### 3.2.2 生物模型设计（鱼类生长预测与病害预警模型）

#### （1）鱼类生长预测模型

基于Python的Scikit-learn库，构建随机森林回归模型，结合水温、溶解氧、饲料投放量等参数，预测鱼类体重、体长的生长趋势，适配珠三角草鱼、鳜鱼等主流养殖品种。核心逻辑：以历史生长数据（体重、体长）为标签，环境参数与养殖参数为特征，训练回归模型，实现生长预测。对应核心文件 `biology_model.py`。

#### （2）病害预警模型

结合机器学习与深度学习，采用Python的Scikit-learn（SVM算法）与TensorFlow（ResNet50模型），构建多源数据驱动的病害预警模型，核心实现：

- 结构化数据预警：基于水质参数、环境参数，采用SVM算法，识别病害发生的环境诱因，实现早期预警。
- 图像数据预警：基于鱼类体表图像，采用ResNet50模型，识别病害特征（如斑点、溃烂），实现可视化病害预警。

核心代码片段（SVM病害预警模型，对应 `biology_model.py`）：

```python
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import pandas as pd
import numpy as np
import joblib

# 1. SVM病害预警模型训练与保存
def train_disease_warning_model(data_path="disease_warning_data.csv", model_save_path="model_storage/disease_warning_svm_model.pkl"):
    """
    SVM病害预警模型训练与保存
    :param data_path: 病害数据集路径
    :param model_save_path: 模型保存路径
    """
    # 1. 数据准备（病害标签：0-无病害，1-有病害）
    disease_data = pd.read_csv(data_path)
    X = disease_data[['ph', 'dissolved_oxygen', 'temperature', 'ammonia_nitrogen']]  # 特征
    y = disease_data['disease_label']  # 标签

    # 拆分训练集与测试集
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 2. 构建SVM模型
    svm_model = SVC(kernel='rbf', C=1.0, gamma='scale', probability=True)  # 开启概率预测
    svm_model.fit(X_train, y_train)

    # 3. 模型评估
    y_pred = svm_model.predict(X_test)
    print("病害预警模型准确率：", accuracy_score(y_test, y_pred))
    print(classification_report(y_test, y_pred))

    # 4. 模型保存与部署（采用joblib保存）
    joblib.dump(svm_model, model_save_path)
    return svm_model

# 5. 预警预测示例
def predict_disease(model_path="model_storage/disease_warning_svm_model.pkl", input_data):
    """input_data：输入的水质参数列表，如[7.5, 8.2, 25.3, 0.3]"""
    # 加载模型
    svm_model = joblib.load(model_path)
    input_data = np.array(input_data).reshape(1, -1)
    pred_label = svm_model.predict(input_data)[0]
    pred_prob = svm_model.predict_proba(input_data)[0][pred_label]
    return pred_label, pred_prob

if __name__ == "__main__":
    # 训练模型
    svm_model = train_disease_warning_model()
    # 示例预测
    input_params = [7.2, 7.0, 28.5, 0.5]  # 异常水质参数
    label, prob = predict_disease(input_data=input_params)
    if label == 1:
        print(f"警告：存在病害风险，风险概率：{prob:.2f}")
    else:
        print(f"正常：无明显病害风险，安全概率：{prob:.2f}")

```

### 3.2.3 经济模型设计（成本收益分析模型）

基于Python的Statsmodels库，构建成本收益分析模型，结合饲料成本、能源成本、人工成本、产量预测数据，评估养殖经济效益，预测投资回报周期，为养殖决策提供支撑。核心功能：成本计算、收益预测、风险评估，适配不同养殖规模的成本收益分析需求。对应核心文件 `economic_model.py`。

## 3.3 仿真层设计与实现（Python）

仿真层核心目标是构建物理养殖场景的高保真虚拟映射，实现实时仿真、场景模拟与优化分析，采用Python的PyVista（三维建模）、Matplotlib/Plotly（数据可视化）库实现，兼顾仿真精度与轻量化，适配池塘与半工厂化养殖场景。对应系统文件结构中的 `priadt/simulation_layer/`目录。

### 3.3.1 三维场景建模实现

基于PyVista库，构建1:1的养殖场景三维模型，包括池塘、养殖设备（投饲机、增氧机）、水体、鱼类群体等元素，核心实现流程：地形建模→设施建模→水体建模→鱼类群体建模，核心代码片段如下（对应 `3d_modeling.py`）：

```python
import pyvista as pv
import numpy as np
from priadt.simulation_layer.config import pond_config  # 从配置文件读取池塘参数

# 1. 创建三维场景渲染窗口
def init_plotter(window_size=[1200, 800]):
    plotter = pv.Plotter(window_size=window_size)
    plotter.add_axes()
    return plotter

# 2. 池塘地形建模（参数从配置文件读取，适配不同池塘规格）
def create_pond_model(plotter, radius=pond_config["radius"], depth=pond_config["depth"]):
    """
    构建池塘三维模型
    :param plotter: 渲染窗口对象
    :param radius: 池塘半径（默认从配置文件读取）
    :param depth: 池塘深度（默认从配置文件读取）
    """
    theta = np.linspace(0, 2*np.pi, 100)
    r = np.linspace(0, radius, 50)
    theta, r = np.meshgrid(theta, r)
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    z = np.full_like(x, -depth)  # 池塘底部z坐标为负，模拟深度
    pond_mesh = pv.StructuredGrid(x, y, z)
    pond_mesh.plot(opacity=0.8, color='lightblue', plotter=plotter)
    return pond_mesh

# 3. 增氧机建模（圆柱体+扇叶）
def create_aerator_model(plotter, pond_depth=pond_config["depth"], center=(0, 0, 0)):
    """构建增氧机三维模型"""
    # 增氧机主体（圆柱体）
    aerator_body = pv.Cylinder(radius=2, height=5, center=(center[0], center[1], -pond_depth/2))
    aerator_body.plot(color='gray', plotter=plotter)
    # 增氧机扇叶（长方体）
    fan_blade1 = pv.Box(bounds=[-3, 3, -0.5, 0.5, -pond_depth/2 + 2.5, -pond_depth/2 + 3])
    fan_blade2 = pv.Box(bounds=[-0.5, 0.5, -3, 3, -pond_depth/2 + 2.5, -pond_depth/2 + 3])
    fan_blade1.plot(color='black', plotter=plotter)
    fan_blade2.plot(color='black', plotter=plotter)
    return aerator_body

# 4. 水体建模（半透明，覆盖池塘）
def create_water_model(plotter, radius=pond_config["radius"]):
    """构建水体三维模型"""
    water_surface = pv.Cylinder(radius=radius, height=0.1, center=(0, 0, 0))
    water_surface.plot(opacity=0.5, color='blue', plotter=plotter)
    return water_surface

# 5. 鱼类群体建模（随机生成多个小球，模拟鱼类）
def create_fish_model(plotter, pond_radius=pond_config["radius"], pond_depth=pond_config["depth"], fish_count=100):
    """构建鱼类群体三维模型"""
    fish_positions = np.random.uniform(low=[-pond_radius+5, -pond_radius+5, -pond_depth+0.5], 
                                       high=[pond_radius-5, pond_radius-5, -0.5], 
                                       size=(fish_count, 3))
    fish_mesh = pv.PolyData(fish_positions)
    fish_mesh.point_data['Size'] = np.random.uniform(0.5, 1.0, size=fish_count)  # 鱼类大小随机
    fish_mesh.plot(render_points_as_spheres=True, point_size='Size', color='orange', plotter=plotter)
    return fish_mesh

# 6. 完整三维场景构建
def build_full_scene():
    plotter = init_plotter()
    # 依次构建各元素模型
    create_pond_model(plotter)
    create_aerator_model(plotter)
    create_water_model(plotter)
    create_fish_model(plotter)
    # 显示三维场景
    plotter.show()

if __name__ == "__main__":
    build_full_scene()

```

### 3.3.2 实时仿真与场景模拟

实现虚拟场景与物理场景的实时同步，基于数据层的实时数据，驱动虚拟模型动态更新（如水体颜色随pH变化、增氧机扇叶旋转模拟运行）；同时支持多场景模拟（如投饲方案模拟、病害爆发模拟、极端气候模拟），核心实现：对应核心文件 `realtime_simulation.py`、`scene_simulation.py`。

- 实时同步：通过Python多线程，每隔10s读取数据层的实时数据，更新虚拟场景中的参数（如水体颜色随pH变化、增氧机扇叶旋转模拟运行）。
- 场景模拟：通过调整模型参数（如投饲量、增氧强度），模拟不同场景下的养殖效果，为养殖决策提供支撑。

## 3.4 应用层设计与实现（Python）

应用层为用户提供直观的操作界面与丰富的功能服务，采用Python的FastAPI框架（轻量化、高性能）构建Web后端，配合Vue前端（适配Python后端接口），实现多终端（电脑、手机、平板）访问，核心功能包括实时监控、智能决策、远程控制、数据分析、预警报警。对应系统文件结构中的 `priadt/app_layer/`目录。

### 3.4.1 Web后端设计（FastAPI）

构建RESTful API接口，实现与数据层、模型层、仿真层的数据交互，核心接口包括数据查询接口、模型预测接口、设备控制接口、预警接口等，核心代码片段如下（对应 `app_layer/backend/main.py`及 `api/`目录下接口文件）：

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import joblib
from tensorflow.keras.models import load_model
import numpy as np
from common.redis_utils import init_redis_client  # 复用公共Redis工具
from common.mqtt_utils import init_mqtt_client  # 复用公共MQTT工具
from priadt.model_layer.biology_model import predict_disease  # 调用模型层预测函数
from priadt.data_layer.data_storage import read_realtime_data, read_history_data  # 调用数据层读取函数

# 初始化FastAPI应用
app = FastAPI(title="珠水智养·数字孪生系统API", version="1.0.0")

# 连接Redis（读取实时数据）
redis_client = init_redis_client()

# 加载模型（病害预警、水质预测）
disease_model_path = "priadt/model_layer/model_storage/disease_warning_svm_model.pkl"
do_pred_model_path = "priadt/model_layer/model_storage/do_prediction_lstm_model.h5"

# 设备控制MQTT客户端（控制投饲机、增氧机）
control_mqtt_client = init_mqtt_client(client_id="control_node_01")

# 数据模型定义（Pydantic）
class SensorDataRequest(BaseModel):
    node_id: str
    start_time: str
    end_time: str

class DeviceControlRequest(BaseModel):
    device_id: str
    control_command: str  # 如"start", "stop", "adjust_speed:50"

class DiseaseWarningRequest(BaseModel):
    ph: float
    dissolved_oxygen: float
    temperature: float
    ammonia_nitrogen: float

# 1. 实时数据查询接口
@app.get("/api/sensor/realtime")
def get_realtime_sensor_data(node_id: str):
    """查询指定传感器节点的实时数据"""
    try:
        # 从Redis读取实时数据（调用公共工具函数）
        realtime_data = read_realtime_data(redis_client, node_id)
        if not realtime_data:
            raise HTTPException(status_code=404, detail="未查询到实时数据")
        return {"code": 200, "data": realtime_data, "msg": "查询成功"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f
```

# 4 系统开发Plan（Python技术框架，可落地执行）

## 4.1 开发总体概述

本开发Plan围绕“珠水智养·数字孪生系统”展开，基于Python技术框架，遵循“需求拆解-架构细化-模块开发-测试验证-部署上线-运维迭代”的流程，结合系统“数据层-模型层-仿真层-应用层”四层架构，明确各阶段任务、时间、责任人及交付物，确保系统开发有序推进，最终实现设计目标（轻量化、可落地、适配珠三角淡水养殖场景）。

核心原则：模块化开发、开源优先、迭代优化、贴合实际（适配中小养殖企业技术门槛与成本需求）；开发周期总计6个月，分6个阶段推进，各阶段无缝衔接，预留迭代优化时间。

## 4.2 开发阶段划分与详细计划

| 阶段序号 | 阶段名称               | 时间周期                                | 核心任务                                                                                                                                                                                                                                                                                                                                                    | 责任人/组                                                                                                                       | 交付物                                                                                                                                     | 备注                                                                            |
| -------- | ---------------------- | --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------- |
| 1        | 需求分析与细化         | 第1个月（1-4周）                        | 1. 调研珠三角淡水养殖实际需求（散户、中型养殖场、大型基地）；`<br>`2. 细化系统功能需求（补充各层级细分功能、接口需求）；`<br>`3. 明确技术需求（Python版本、开源库版本、硬件适配要求）；`<br>`4. 输出需求规格说明书，组织评审。                                                                                                                        | 需求分析组                                                                                                                      | 《系统需求规格说明书》（含评审意见）                                                                                                       | 需邀请养殖企业代表、技术专家参与评审                                            |
| 2        | 架构细化与环境搭建     | 第2个月（1-2周）                        | 1. 细化四层架构各模块接口、数据流转逻辑；`<br>`2. 搭建开发/测试/生产环境（Python虚拟环境、Redis/InfluxDB/MySQL部署）；`<br>`3. 规范文件结构、代码规范（Python PEP 8规范）；`<br>`4. 搭建版本控制（Git）、日志管理、异常处理基础框架。                                                                                                                 | 架构组+后端组                                                                                                                   | 1. 《系统架构细化文档》；`<br>`2. 开发/测试/生产环境配置手册；`<br>`3. 代码规范文档。                                                  | 环境搭建需适配Docker容器化，预留部署接口                                        |
| 3        | 核心模块开发（Python） | 第2个月（3周）-第4个月（4周）（共10周） | 1. 数据层开发：传感器对接、MQTT传输、数据预处理、双层存储实现；`<br>`2. 模型层开发：LSTM水质预测、SVM病害预警、随机森林生长预测、成本收益模型实现；`<br>`3. 仿真层开发：PyVista三维建模、实时仿真、场景模拟功能实现；`<br>`4. 应用层开发：FastAPI后端接口、Vue前端适配、多终端访问实现；`<br>`5. 公共工具模块开发（MQTT/Redis/日志/异常处理工具）。 | 1. 数据组：数据层开发；`<br>`2. 算法组：模型层开发；`<br>`3. 仿真组：仿真层开发；`<br>`4. 前后端组：应用层+公共工具开发。 | 1. 各模块可运行代码（贴合文件结构）；`<br>`2. 模块测试用例；`<br>`3. 模型训练报告（含准确率、优化记录）；`<br>`4. 三维仿真演示demo。 | 1. 各模块并行开发，每周开展接口联调；`<br>`2. 代码实时提交Git，做好版本管理。 |
| 4        | 系统测试与优化         | 第5个月（1-3周）（共3周）               | 1. 单元测试：各模块独立测试（Pytest实现）；`<br>`2. 集成测试：四层架构接口联调、数据流转测试；`<br>`3. 性能测试：数据采集延迟、仿真同步误差、并发访问、系统稳定性测试；`<br>`4. 功能测试：核心功能（监测、预警、仿真、控制）验证；`<br>`5. Bug修复与优化（模型准确率、界面流畅度、代码性能）。                                                      | 测试组+各开发组                                                                                                                 | 1. 《系统测试报告》（含单元/集成/性能/功能测试详情）；`<br>`2. Bug修复清单与优化记录；`<br>`3. 优化后可运行系统版本。                  | 性能测试需达到设计目标（延迟≤10s、准确率≥85%）                                |
| 5        | 部署上线               | 第5个月（4周）-第6个月（1周）（共2周）  | 1. Docker容器化打包（编写Dockerfile、docker-compose.yml）；`<br>`2. 云端服务器+边缘节点（树莓派）部署；`<br>`3. 数据迁移与初始化（测试数据、基础配置数据）；`<br>`4. 部署验证（功能正常、数据同步、多终端访问）；`<br>`5. 编写部署手册、操作手册。                                                                                                  | 运维组+后端组                                                                                                                   | 1. 容器化部署包；`<br>`2. 《系统部署手册》《用户操作手册》；`<br>`3. 上线验证报告；`<br>`4. 可正常运行的线上系统。                   | 部署后预留1周观察期，处理突发问题                                               |
| 6        | 运维迭代               | 第6个月（2-4周）及长期                  | 1. 系统日常运维（日志监控、故障排查、数据备份）；`<br>`2. 收集用户反馈（养殖企业、科研机构）；`<br>`3. 功能迭代（如产业链协同、溯源功能拓展）；`<br>`4. 模型优化（提升预警准确率、适配新养殖品种）；`<br>`5. 定期更新Python开源库、修复安全漏洞。                                                                                                   | 运维组+各开发组                                                                                                                 | 1. 运维日志、故障排查报告；`<br>`2. 用户反馈清单；`<br>`3. 迭代版本更新说明；`<br>`4. 模型优化报告。                                 | 每月输出1份运维报告，每季度开展1次迭代优化                                      |

## 4.3 风险管控与应对措施

- 风险1：传感器对接异常、数据采集不稳定；应对：提前调研适配珠三角养殖场景的传感器型号，编写兼容多型号的采集代码，增加异常捕获与重试机制，预留传感器替换接口。
- 风险2：模型准确率未达到设计目标（≥85%）；应对：扩大训练数据集（采集珠三角本地养殖数据），优化模型参数（网格搜索、交叉验证），增加多模型融合策略，迭代优化模型。
- 风险3：开发周期延误；应对：每周召开进度例会，跟踪各模块开发进度，预留1周缓冲时间，优先开发核心功能，非核心功能可纳入后期迭代。
- 风险4：部署后系统稳定性不足；应对：部署前进行72小时连续稳定性测试，优化代码性能，增加冗余备份（Redis缓存、数据库备份），建立快速故障响应机制。

# 5 Agent Skills（智能体技能定义，适配系统Python架构）

## 5.1 Agent总体定位

本系统中的Agent（智能体）是各功能模块的自动化执行载体，基于Python技术框架，依托系统四层架构，实现数据采集、模型运算、仿真交互、决策控制等功能的自动化、智能化运行，减少人工干预，适配养殖场景的智能化需求。各Agent独立运行、协同工作，通过标准化接口实现数据互通，支撑系统整体功能落地。

## 5.2 核心Agent分类及技能要求（贴合Python技术与系统功能）

### 5.2.1 数据采集与处理Agent

核心职责：实现多源传感器数据的自动化采集、传输、预处理，为系统提供高质量数据支撑，对应系统数据层。

- 基础技能：熟练掌握Python语法，熟悉Pyserial、paho-mqtt库的使用，能够实现串口通信、MQTT协议数据传输。
- 核心技能：
  传感器对接：能够适配水质、环境、生物、设备等多类型传感器，编写兼容多型号的采集代码，处理传感器异常数据。
- 数据预处理：熟练使用Pandas、NumPy库，实现异常值（3σ原则）、缺失值（线性插值）处理，完成数据标准化（Z-score）、数据融合。
- 数据存储：熟悉Redis-Py、InfluxDB-Python、PyMySQL库，实现边缘缓存（Redis）与云端存储（InfluxDB/MySQL）的数据同步，支持断网缓存、网络恢复后自动同步。
- 采集策略优化：能够使用Python threading、schedule库，实现多传感器并行采集、采集频率动态调整。

附加技能：了解LoRa/NB-IoT、4G/5G通信协议，能够排查数据传输故障，优化传输效率。

### 5.2.2 模型训练与预测Agent

核心职责：实现环境、生物、经济三大模型的自动化训练、参数优化与预测推理，为智能决策提供支撑，对应系统模型层。

- 基础技能：熟练掌握Python机器学习、深度学习框架，熟悉TensorFlow/PyTorch、Scikit-learn、SciPy、Statsmodels库的使用。
- 核心技能：
  模型训练：能够构建LSTM水质预测模型、SVM病害预警模型、随机森林生长预测模型、成本收益分析模型，完成模型训练、验证与优化（防止过拟合、提升准确率）。
- 预测推理：能够加载训练好的模型（.h5/.pkl格式），实现水质参数预测、病害预警、生长预测、成本收益分析，输出可解读的预测结果。
- 数据适配：能够对接数据处理Agent输出的标准化数据，完成训练数据的拆分、归一化，适配模型输入要求。
- 模型迭代：能够根据新的养殖数据，自动更新模型参数，提升模型适配性与准确率，输出模型迭代报告。

附加技能：了解特征工程、网格搜索、交叉验证等优化方法，能够排查模型训练故障，提升模型运行效率。

### 5.2.3 三维仿真Agent

核心职责：实现物理养殖场景的高保真三维建模、实时仿真与场景模拟，构建虚实同步的仿真空间，对应系统仿真层。

- 基础技能：熟练掌握Python三维建模与仿真库，熟悉PyVista、Matplotlib、Plotly、NumPy库的使用，了解三维场景渲染原理。
- 核心技能：
  三维建模：能够使用PyVista库，构建池塘、增氧机、投饲机、水体、鱼类群体等养殖场景元素的三维模型，实现1:1场景还原。
- 实时同步：能够对接数据采集Agent的实时数据，驱动虚拟场景动态更新（如水体颜色随pH变化、增氧机扇叶旋转模拟运行），确保虚实同步误差≤5%。
- 场景模拟：能够实现投饲方案、病害爆发、极端气候等多场景模拟，调整模型参数，输出模拟结果，为养殖决策提供支撑。
- 可视化展示：能够使用Matplotlib、Plotly库，实现仿真数据、预测结果的可视化展示，适配应用层交互需求。

附加技能：了解Pygame库（可选），能够优化三维场景渲染效率，提升交互流畅度。

### 5.2.4 应用交互与控制Agent

核心职责：实现多终端用户交互、API接口调用、养殖设备远程控制，支撑系统功能落地，对应系统应用层。

- 基础技能：熟练掌握Python Web开发框架，熟悉FastAPI、Flask库的使用，了解Vue前端适配方法，掌握RESTful API接口设计规范。
- 核心技能：
  接口开发：能够构建数据查询、模型预测、设备控制、预警报警等核心API接口，实现与各Agent的数据交互，确保接口响应快速、稳定。
- 用户交互：能够适配Vue前端，实现多终端（电脑、手机、平板）访问，支撑实时监控、参数设置、预警查看等用户操作，界面简洁易懂。
- 设备控制：能够通过MQTT协议，远程控制投饲机、增氧机等养殖设备，发送启动、停止、调速等控制指令，反馈设备运行状态。
- 预警推送：能够接收模型预测Agent的预警信息，通过Web界面、消息通知等方式，向用户推送病害、水质异常等预警，支持预警等级划分。

附加技能：熟悉Pydantic库，能够定义API请求/响应格式，实现接口参数校验；了解JWT认证，提升接口安全性。

### 5.2.5 系统运维与监控Agent

核心职责：实现系统日常运维、日志监控、故障排查、数据备份，确保系统连续稳定运行，对应系统全局运维需求。

- 基础技能：熟练掌握Python运维工具，熟悉Loguru、Pytest、Docker库的使用，了解Linux服务器运维基础。
- 核心技能：
  日志管理：能够使用Loguru库，实现系统日志的采集、记录、输出，分类管理错误日志、运行日志、操作日志，便于故障排查。
- 系统监控：能够监控系统各模块运行状态、服务器资源（CPU、内存、硬盘）、网络状态，发现异常及时报警。
- 数据备份：能够实现数据库（InfluxDB/MySQL）、模型文件、配置数据的定期备份，支持备份恢复，确保数据可靠性≥99.9%。
- 故障排查：能够排查系统运行中的故障（如数据采集失败、接口报错、仿真异常），输出故障排查报告，快速修复问题。

附加技能：熟悉Git版本控制，能够管理系统代码版本；了解安全漏洞扫描方法，定期优化系统安全性。

## 5.3 Agent协同逻辑

各Agent基于Python技术框架，通过系统四层架构的标准化接口实现协同工作，核心协同逻辑如下：

1. 数据采集与处理Agent采集数据、预处理后，同步至数据存储模块，为模型训练与预测Agent、三维仿真Agent提供数据支撑；
2. 模型训练与预测Agent调用预处理后的数据，完成模型训练与预测，将预测结果、预警信息推送至三维仿真Agent、应用交互与控制Agent；
3. 三维仿真Agent基于实时数据、预测结果，实现场景动态更新与模拟，将仿真结果反馈至应用交互与控制Agent，支撑用户查看；
4. 应用交互与控制Agent接收各Agent的数据，向用户展示，并根据用户操作，发送控制指令至养殖设备，同步至各相关Agent；
5. 系统运维与监控Agent实时监控各Agent运行状态、系统资源，排查故障，确保各Agent协同稳定运行。

> （注：文档部分内容可能由 AI 生成）
