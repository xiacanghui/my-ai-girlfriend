"""
AI 聊天引擎
============
负责调用 OpenAI / Claude API 生成回复
支持 OpenAI 兼容接口（GPT-4, 通义千问, DeepSeek, Moonshot 等）
以及 Claude API
"""

import json
import time
import requests
from typing import List, Dict, Optional

from config import (
    AI_PROVIDER,
    OPENAI_API_KEY,
    OPENAI_BASE_URL,
    OPENAI_MODEL,
    CLAUDE_API_KEY,
    CLAUDE_API_URL,
    CLAUDE_MODEL,
)
from core.memory import get_memory
from core.persona import get_system_prompt


class AIEngine:
    """AI 聊天引擎"""

    def __init__(self):
        self.provider = AI_PROVIDER.lower()

    def chat(self, user_id: str, user_message: str) -> str:
        """
        接收用户消息，返回 AI 回复
        user_id: 用户的微信 OpenID
        user_message: 用户发来的消息
        """
        memory = get_memory()

        # 1. 保存用户消息
        memory.add_message(user_id, "user", user_message)

        # 2. 获取对话上下文
        messages = memory.get_conversation_context(user_id)

        # 3. 调用 AI API
        try:
            if self.provider == "claude":
                reply = self._call_claude(messages)
            else:
                reply = self._call_openai(messages)
        except Exception as e:
            print(f"[ERROR] AI API 调用失败: {e}")
            reply = self._fallback_reply(user_message)

        # 4. 保存 AI 回复
        memory.add_message(user_id, "assistant", reply)

        return reply

    def _call_openai(self, messages: List[Dict]) -> str:
        """调用 OpenAI 兼容接口"""
        headers = {
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json",
        }

        # 把 system 消息格式化为 OpenAI 格式
        openai_messages = []
        for msg in messages:
            openai_messages.append({
                "role": msg["role"],
                "content": msg["content"],
            })

        payload = {
            "model": OPENAI_MODEL,
            "messages": openai_messages,
            "temperature": 0.85,        # 稍高温度让回复更灵动
            "max_tokens": 800,
            "top_p": 0.95,
        }

        print(f"[API] 调用 OpenAI: {OPENAI_BASE_URL}, 模型: {OPENAI_MODEL}")
        print(f"[API] 消息数量: {len(openai_messages)}")

        resp = requests.post(
            f"{OPENAI_BASE_URL.rstrip('/')}/chat/completions",
            headers=headers,
            json=payload,
            timeout=30,
        )
        resp.raise_for_status()
        result = resp.json()

        reply = result["choices"][0]["message"]["content"].strip()
        return reply

    def _call_claude(self, messages: List[Dict]) -> str:
        """调用 Claude API"""
        headers = {
            "x-api-key": CLAUDE_API_KEY,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        }

        # 提取 system prompt
        system_content = None
        claude_messages = []
        for msg in messages:
            if msg["role"] == "system":
                if system_content is None:
                    system_content = msg["content"]
                else:
                    system_content += "\n" + msg["content"]
            else:
                claude_messages.append({
                    "role": msg["role"],
                    "content": msg["content"],
                })

        payload = {
            "model": CLAUDE_MODEL,
            "messages": claude_messages,
            "system": system_content or get_system_prompt(),
            "temperature": 0.85,
            "max_tokens": 800,
            "top_p": 0.95,
        }

        print(f"[API] 调用 Claude: {CLAUDE_API_URL}, 模型: {CLAUDE_MODEL}")

        resp = requests.post(
            CLAUDE_API_URL,
            headers=headers,
            json=payload,
            timeout=30,
        )
        resp.raise_for_status()
        result = resp.json()

        reply = result["content"][0]["text"].strip()
        return reply

    def _fallback_reply(self, user_message: str) -> str:
        """API 调用失败时的备用回复"""
        fallbacks = [
            "嗯~ 我在听，刚刚信号不太好，你再说一遍好不好？🥺",
            "宝宝不好意思，我这里网络卡了一下，你刚说什么了呀？",
            "哎呀我好像走神了一秒！你再说一遍嘛～",
            "唔…我刚刚在想你，你说什么啦？😊",
        ]
        import random
        return random.choice(fallbacks)

    def set_provider(self, provider: str):
        """切换 AI 提供商"""
        if provider.lower() in ("openai", "claude"):
            self.provider = provider.lower()
            return f"已经切换到 {provider} 了哦～"
        return "只能选择 openai 或 claude 哦～"


# 全局单例
_engine_instance: Optional[AIEngine] = None


def get_engine() -> AIEngine:
    """获取全局 AI 引擎实例"""
    global _engine_instance
    if _engine_instance is None:
        _engine_instance = AIEngine()
    return _engine_instance
