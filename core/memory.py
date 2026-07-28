"""
AI 伴侣记忆系统
===============
记录 AI 和用户的聊天历史，让 AI 能记住之前的对话内容
使用 JSON 文件存储，轻量可靠
"""

import json
import os
import threading
from datetime import datetime
from typing import List, Dict, Optional

from config import MEMORY_FILE, MAX_HISTORY


class MemorySystem:
    """记忆系统：管理聊天历史"""

    def __init__(self, file_path: str = MEMORY_FILE, max_history: int = int(MAX_HISTORY)):
        self.file_path = file_path
        self.max_history = max_history
        self.lock = threading.Lock()
        self._ensure_file()

    def _ensure_file(self):
        """确保记忆文件存在"""
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w", encoding="utf-8") as f:
                json.dump({}, f, ensure_ascii=False, indent=2)

    def _load(self) -> Dict:
        """读取所有记忆"""
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}

    def _save(self, data: Dict):
        """保存所有记忆"""
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def add_message(self, user_id: str, role: str, content: str, summary: str = ""):
        """
        添加一条消息记录
        user_id: 用户的微信 OpenID
        role: "user" 或 "assistant"
        content: 消息内容
        summary: 可选的摘要（用于长期记忆）
        """
        with self.lock:
            data = self._load()
            if user_id not in data:
                data[user_id] = {
                    "history": [],
                    "long_term": [],
                    "first_seen": datetime.now().isoformat(),
                }

            msg = {
                "role": role,
                "content": content,
                "time": datetime.now().isoformat(),
            }
            if summary:
                msg["summary"] = summary

            data[user_id]["history"].append(msg)

            # 保留最新的 N 条消息
            if len(data[user_id]["history"]) > self.max_history:
                # 把最早的历史摘要化存入长期记忆
                oldest = data[user_id]["history"][0]
                if oldest["role"] == "user" and oldest["content"]:
                    data[user_id]["long_term"].append({
                        "summary": f"用户说：{oldest['content'][:50]}",
                        "time": oldest["time"]
                    })
                data[user_id]["history"] = data[user_id]["history"][-self.max_history:]

                # 长期记忆最多保留 100 条
                if len(data[user_id]["long_term"]) > 100:
                    data[user_id]["long_term"] = data[user_id]["long_term"][-100:]

            self._save(data)

    def get_recent_history(self, user_id: str, count: int = 20) -> List[Dict]:
        """获取最近的聊天历史"""
        data = self._load()
        if user_id not in data:
            return []
        return data[user_id]["history"][-count:]

    def get_long_term_memory(self, user_id: str) -> str:
        """获取长期记忆摘要文本"""
        data = self._load()
        if user_id not in data:
            return ""
        memories = data[user_id].get("long_term", [])
        if not memories:
            return ""
        lines = [m["summary"] for m in memories[-20:]]
        return "\n".join(lines)

    def get_conversation_context(self, user_id: str) -> List[Dict]:
        """
        获取用于 AI API 的对话上下文
        返回：messages 列表，包含系统提示 + 长期记忆 + 最近对话
        """
        from core.persona import get_system_prompt

        messages = []

        # 1. 系统提示词（人设）
        messages.append({"role": "system", "content": get_system_prompt()})

        # 2. 长期记忆（如果有的话）
        long_memory = self.get_long_term_memory(user_id)
        if long_memory:
            messages.append({
                "role": "system",
                "content": f"【以下是关于用户的一些历史记忆】\n{long_memory}\n\n注意：这些是早期的记忆摘要，帮助了解用户。"
            })

        # 3. 最近的对话历史
        history = self.get_recent_history(user_id)
        for msg in history:
            if msg["role"] == "user":
                messages.append({"role": "user", "content": msg["content"]})
            else:
                messages.append({"role": "assistant", "content": msg["content"]})

        return messages

    def forget_user(self, user_id: str) -> bool:
        """删除某个用户的所有记忆"""
        with self.lock:
            data = self._load()
            if user_id in data:
                del data[user_id]
                self._save(data)
                return True
            return False

    def get_all_users(self) -> List[str]:
        """获取所有有记忆的用户 ID"""
        data = self._load()
        return list(data.keys())


# 全局单例
_memory_instance: Optional[MemorySystem] = None


def get_memory() -> MemorySystem:
    """获取全局记忆系统实例"""
    global _memory_instance
    if _memory_instance is None:
        _memory_instance = MemorySystem()
    return _memory_instance
