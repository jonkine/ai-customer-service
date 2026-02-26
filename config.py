import os
from dotenv import load_dotenv

load_dotenv()

ZHIPU_API_KEY = os.getenv("ZHIPU_API_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")

if not ZHIPU_API_KEY:
    raise ValueError("ZHIPU_API_KEY 未设置，请检查 .env 文件")

# 智谱 API 配置（使用 OpenAI 兼容模式）
ZHIPU_BASE_URL = "https://open.bigmodel.cn/api/paas/v4"
ZHIPU_MODEL = "glm-4-flash"
