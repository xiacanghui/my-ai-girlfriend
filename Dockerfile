# AI 伴侣助手 - Docker 部署镜像
# 用于微信云托管（CloudBase）部署

FROM python:3.11-slim

# 设置工作目录
WORKDIR /app

# 设置环境变量
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# 安装依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制项目代码
COPY . .

# 创建数据目录（用于存储记忆文件）
RUN mkdir -p /app/data

# 微信云托管默认使用 8080 端口
EXPOSE 8080

# 使用 gunicorn 启动 Flask 应用（生产环境）
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "2", "--timeout", "60", "app:app"]
