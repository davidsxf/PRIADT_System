@echo off

REM PRIADT System 启动脚本

echo ====================================
echo 珠三角地区淡水养殖数字孪生系统启动脚本
echo ====================================

REM 检查Python版本
echo 检查Python版本...
python --version

REM 创建虚拟环境（如果不存在）
if not exist "venv" (
    echo 创建虚拟环境...
    python -m venv venv
)

REM 激活虚拟环境
echo 激活虚拟环境...
call venv\Scripts\activate

REM 安装依赖
echo 安装依赖...
pip install -r requirements.txt

REM 启动后端服务
echo 启动后端服务...
cd priadt\app_layer\backend
start "PRIADT Backend" uvicorn api:app --host 0.0.0.0 --port 8000 --reload

REM 等待后端服务启动
timeout /t 3

REM 启动前端开发服务器
echo 启动前端开发服务器...
cd ..\..\frontend
npm install
start "PRIADT Frontend" npm run dev

echo ====================================
echo 系统启动完成！
echo 后端API地址: http://localhost:8000/api
echo 前端访问地址: http://localhost:3000
echo API文档地址: http://localhost:8000/api/docs
echo ====================================

echo 按任意键停止服务...
pause > nul

REM 停止服务
echo 停止服务...
taskkill /IM "python.exe" /F 2> nul
taskkill /IM "node.exe" /F 2> nul

echo 服务已停止。
echo 按任意键退出...
pause > nul