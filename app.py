"""
AI 伴侣助手 - 主应用入口
========================
基于 Flask 的微信公众号消息处理服务器
部署到微信云托管（CloudBase）运行
"""

import os
import sys

# 将项目根目录加入 sys.path（微信云托管需要）
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, request, make_response
import config

from wechat.handler import verify_signature, parse_xml, handle_message

app = Flask(__name__)


@app.route("/", methods=["GET"])
def wechat_verify():
    """
    微信服务器配置验证
    当你在公众号后台配置服务器地址时，微信会用 GET 请求验证
    """
    signature = request.args.get("signature", "")
    timestamp = request.args.get("timestamp", "")
    nonce = request.args.get("nonce", "")
    echostr = request.args.get("echostr", "")

    print(f"[验证] signature={signature}, timestamp={timestamp}, nonce={nonce}")

    if verify_signature(signature, timestamp, nonce):
        print("[验证] 成功！返回 echostr")
        return make_response(echostr)
    else:
        print("[验证] 失败！签名不匹配")
        return make_response("验证失败", 403)


@app.route("/", methods=["POST"])
def wechat_message():
    """
    处理微信公众号的消息
    用户给公众号发消息，微信会 POST 到这里
    """
    xml_data = request.data.decode("utf-8")
    print(f"[消息] 收到 XML: {xml_data[:500]}")

    try:
        msg = parse_xml(xml_data)
        reply_xml = handle_message(msg)
        print(f"[回复] XML: {reply_xml[:500]}")
        return make_response(reply_xml)
    except Exception as e:
        print(f"[错误] 处理消息时出错: {e}")
        # 返回空串表示成功但不回复
        return make_response("success")


@app.route("/health", methods=["GET"])
def health_check():
    """健康检查接口（微信云托管会定期检查）"""
    return make_response("OK")


@app.route("/debug", methods=["GET"])
def debug_info():
    """调试信息页面"""
    from core.memory import get_memory
    mem = get_memory()
    users = mem.get_all_users()
    info = f"""
    <h1>AI 伴侣助手 - 运行状态</h1>
    <p>AI 提供商: {config.AI_PROVIDER}</p>
    <p>AI 名称: {config.AI_NAME}</p>
    <p>关系设定: {config.AI_RELATION}</p>
    <p>用户昵称: {config.USER_NICKNAME}</p>
    <p>已记忆用户数: {len(users)}</p>
    <p>记忆存储位置: {config.MEMORY_FILE}</p>
    <h2>已记忆用户</h2>
    <ul>
    """
    for uid in users:
        history = mem.get_recent_history(uid, 3)
        recent = history[-1]["content"] if history else "无"
        info += f"<li><b>{uid}</b> (最后消息: {recent[:30]})</li>"
    info += "</ul>"
    info += f"""
    <h2>环境变量检查</h2>
    <ul>
        <li>WECHAT_TOKEN: {'✅ 已配置' if config.WECHAT_TOKEN and config.WECHAT_TOKEN != 'your_wechat_token_here' else '❌ 未配置'}</li>
        <li>OPENAI_API_KEY: {'✅ 已配置' if config.OPENAI_API_KEY and 'your-api' not in config.OPENAI_API_KEY else '❌ 未配置'}</li>
        <li>CLAUDE_API_KEY: {'✅ 已配置' if config.CLAUDE_API_KEY and 'your-api' not in config.CLAUDE_API_KEY else '❌ 未配置'}</li>
    </ul>
    """
    return info


@app.route("/forget", methods=["GET"])
def forget_user():
    """调试接口：忘记某个用户（通过 query 参数 ?user_id=xxx）"""
    from core.memory import get_memory
    user_id = request.args.get("user_id", "")
    if user_id:
        get_memory().forget_user(user_id)
        return f"已忘记用户 {user_id} 的所有记忆"
    return "请提供 user_id 参数"


if __name__ == "__main__":
    print("=" * 50)
    print("  AI 伴侣助手 v1.0")
    print("  公众号 AI 聊天机器人")
    print("=" * 50)
    print(f"  AI 名称: {config.AI_NAME}")
    print(f"  关系设定: {config.AI_RELATION}")
    print(f"  用户昵称: {config.USER_NICKNAME}")
    print(f"  AI 提供商: {config.AI_PROVIDER}")
    print(f"  Flask 端口: {config.FLASK_PORT}")
    print("=" * 50)
    print("  启动服务器...")

    app.run(
        host=config.FLASK_HOST,
        port=config.FLASK_PORT,
        debug=True,
    )
