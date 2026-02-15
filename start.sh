#!/bin/bash

# PRIADT System 启动脚本

echo "===================================="
echo "珠三角地区淡水养殖数字孪生系统启动脚本"
echo "===================================="

# 检查Python版本
echo "检查Python版本..."
python --version

# 创建虚拟环境（如果不存在）
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python -m venv venv
fi

# 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "安装依赖..."
pip install -r requirements.txt

# 启动后端服务
echo "启动后端服务..."
cd priadt/app_layer/backend
uvicorn api:app --host 0.0.0.0 --port 8000 --reload &
BACKEND_PID=$!
echo "后端服务启动成功，PID: $BACKEND_PID"

# 等待后端服务启动
sleep 3

# 启动前端开发服务器
echo "启动前端开发服务器..."
cd ../../frontend
npm install
npm run dev &
FRONTEND_PID=$!
echo "前端开发服务器启动成功，PID: $FRONTEND_PID"

echo "===================================="
echo "系统启动完成！"
echo "后端API地址: http://localhost:8000/api"
echo "前端访问地址: http://localhost:3000"
echo "API文档地址: http://localhost:8000/api/docs"
echo "===================================="

# 等待用户输入以停止服务
echo "按 Ctrl+C 停止服务..."
trap "kill $BACKEND_PID $FRONTEND_PID; echo '服务已停止'; exit 0" SIGINT

# 无限循环，直到用户按下Ctrl+C
while true; do
    sleep 1
done