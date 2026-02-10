# config.py

import os
from dotenv import load_dotenv

load_dotenv() # 加载 .env 文件中的变量

# 阿里云百炼 API Key (例如: sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx)
QIANWEN_API_KEY = os.getenv("QIANWEN_API_KEY")
# QIANWEN_SECRET_KEY = os.getenv("QIANWEN_SECRET_KEY") # 在使用 OpenAI SDK 时，通常不需要 Secret Key
QIANWEN_MODEL_NAME = os.getenv("QIANWEN_MODEL_NAME", "qwen-turbo") # 默认模型
QIANWEN_API_URL = os.getenv("QIANWEN_API_URL", "https://dashscope.aliyuncs.com/compatible-mode/v1") # 阿里云千问兼容模式 API URL

# 验证必要配置
if not QIANWEN_API_KEY:
    raise ValueError("QIANWEN_API_KEY must be set in the .env file or environment variables.")
if not QIANWEN_API_URL:
    raise ValueError("QIANWEN_API_URL must be set in the .env file or environment variables.")
if not QIANWEN_MODEL_NAME:
    raise ValueError("QIANWEN_MODEL_NAME must be set in the .env file or environment variables.")