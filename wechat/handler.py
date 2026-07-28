"""
微信消息处理模块
================
处理微信公众号的消息收发，包括：
- 验证服务器地址
- 解析微信发来的 XML 消息
- 返回文本回复的 XML
"""

import hashlib
import time
import xml.etree.ElementTree as ET
from typing import Tuple, Optional

from config import WECHAT_TOKEN
from core.ai_engine import get_engine


def verify_signature(signature: str, timestamp: str, nonce: str) -> bool:
    """
    验证微信服务器发来的签名
    这是微信服务器配置时需要的验证流程
    """
    if not WECHAT_TOKEN or WECHAT_TOKEN == "your_wechat_token_here":
        print("[WARN] 微信 Token 未配置，跳过签名验证")
        return True  # 开发模式放行

    token = WECHAT_TOKEN
    tmp_list = sorted([token, timestamp, nonce])
    tmp_str = "".join(tmp_list)
    tmp_hash = hashlib.sha1(tmp_str.encode("utf-8")).hexdigest()
    return tmp_hash == signature


def parse_xml(xml_data: str) -> dict:
    """
    解析微信发来的 XML 消息
    返回消息字典
    """
    root = ET.fromstring(xml_data)
    msg = {}
    for child in root:
        msg[child.tag] = child.text
    return msg


def build_text_reply(from_user: str, to_user: str, content: str) -> str:
    """
    构造文本回复的 XML
    from_user: 发送者（用户）
    to_user: 接收者（公众号）
    content: 回复内容
    """
    timestamp = str(int(time.time()))
    xml = f"""<xml>
<ToUserName><![CDATA[{from_user}]]></ToUserName>
<FromUserName><![CDATA[{to_user}]]></FromUserName>
<CreateTime>{timestamp}</CreateTime>
<MsgType><![CDATA[text]]></MsgType>
<Content><![CDATA[{content}]]></Content>
</xml>"""
    return xml


def handle_message(msg: dict) -> str:
    """
    处理微信消息，返回回复 XML
    msg: 解析后的消息字典
    """
    from_user = msg.get("FromUserName", "")    # 谁发的
    to_user = msg.get("ToUserName", "")        # 发给谁（公众号）
    msg_type = msg.get("MsgType", "")           # 消息类型
    content = msg.get("Content", "")            # 消息内容

    print(f"[微信消息] 来自: {from_user}")
    print(f"[微信消息] 类型: {msg_type}")
    print(f"[微信消息] 内容: {content}")

    # 只处理文本消息
    if msg_type != "text":
        return build_text_reply(
            from_user, to_user,
            "我现在只能看文字消息哦～你打字跟我聊天吧😊"
        )

    # 交给 AI 引擎处理
    try:
        engine = get_engine()
        reply = engine.chat(from_user, content)
        print(f"[AI回复] {reply}")
    except Exception as e:
        print(f"[错误] AI 回复出错: {e}")
        reply = "唔…我刚刚走神了，你再说一遍好不好？🥺"

    return build_text_reply(from_user, to_user, reply)
