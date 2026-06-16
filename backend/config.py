"""全局配置"""
import os
from dotenv import load_dotenv

load_dotenv()  # 加载 .env 文件中的环境变量

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Flask
DEBUG = True
HOST = "0.0.0.0"
PORT = 5000
UPLOAD_FOLDER = os.path.join(BASE_DIR, "data", "uploads")
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

# LLM API (DeepSeek, OpenAI 兼容协议)
LLM_API_KEY = os.environ.get("LLM_API_KEY", "your-api-key-here")
LLM_BASE_URL = os.environ.get("LLM_BASE_URL", "https://api.deepseek.com/v1")
LLM_MODEL = os.environ.get("LLM_MODEL", "deepseek-chat")

# Embedding (使用 TF-IDF 本地方案，无需 API)
# 如需切换为 API embedding，设置 EMBEDDING_MODE=api

# Mock 岗位库
JOBS_FILE = os.path.join(BASE_DIR, "data", "jobs.json")
