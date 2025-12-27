#!/bin/bash
# 待办事项应用快速启动脚本

echo "🚀 启动待办事项管理应用..."
echo ""

# 检查 Python 是否安装
if ! command -v python3 &> /dev/null
then
    echo "❌ 错误：未找到 Python 3"
    echo "请先安装 Python 3: sudo apt install python3"
    exit 1
fi

# 显示 Python 版本
echo "✓ Python 版本: $(python3 --version)"
echo ""

# 运行应用
python3 todo.py
