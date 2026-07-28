# ============================================================
# AI 伴侣助手 - 配置文件
# ============================================================
# 部署前请按说明修改各项配置
# 微信云托管支持通过环境变量覆盖这些值，更安全

import os

# ---------- 微信公众平台配置 ----------
# 在微信公众号后台 → 设置与开发 → 基本配置 中获取
WECHAT_TOKEN = os.getenv("WECHAT_TOKEN", "@BaXch425")      # 公众号的 Token（自己设的）
WECHAT_APPID = os.getenv("WECHAT_APPID", "your_appid_here")             # 公众号的 AppID
WECHAT_APPSECRET = os.getenv("WECHAT_APPSECRET", "your_secret_here")   # 公众号的 AppSecret

# ---------- AI API 配置（二选一）----------
# 方式 A：使用 OpenAI 兼容接口（GPT-4 / 通义千问 / DeepSeek 等）
AI_PROVIDER = os.getenv("AI_PROVIDER", "openai")    # "openai" 或 "claude"

# ---- 如果使用 OpenAI 兼容接口 ----
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "sk-7e4e6436c0b549cca5e852cb185fd26e")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.deepseek.com/v1")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "deepseek-v4-flash")    # deepseek-v4-flash / deepseek-v4-pro / deepseek-chat

# ---- 如果使用 Claude API ----
CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY", "sk-ant-your-api-key-here")
CLAUDE_API_URL = os.getenv("CLAUDE_API_URL", "https://api.anthropic.com/v1/messages")
CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-3-5-haiku-latest")   # 省钱用 haiku，效果好用 sonnet

# ---------- 记忆系统 ----------
# 使用 JSON 文件存储聊天记忆（简单可靠，微信云托管支持读写）
MEMORY_FILE = os.getenv("MEMORY_FILE", "/app/data/memory.json")
MAX_HISTORY = os.getenv("MAX_HISTORY", "50")         # 每个用户保留最近多少条消息

# ---------- 你（用户）的信息 ----------
# 你的微信昵称，用于 AI 称呼你
USER_NICKNAME = os.getenv("USER_NICKNAME", "宝贝")
# 你的微信 OpenID，让 AI 只服务你一个人
# 如何获取：部署完成后，先给自己发消息，查看日志中的 FromUserName
MY_OPENID = os.getenv("MY_OPENID", "")

# ---------- Flask 配置 ----------
FLASK_HOST = os.getenv("FLASK_HOST", "0.0.0.0")
FLASK_PORT = int(os.getenv("FLASK_PORT", "8080"))

# ---------- AI 人设设置 ----------
AI_NAME = os.getenv("AI_NAME", "小惠")               # AI 的名字
AI_RELATION = os.getenv("AI_RELATION", "女朋友")     # 关系称谓
