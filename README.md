# 💕 AI 伴侣助手 — 微信公众号版

> **让 AI 成为你的专属伴侣，在微信里随时陪你聊天**
>
> 不需要买域名 ❌ 不需要备案 ❌ 不需要服务器 ❌
> 微信云托管一键部署，开箱即用！

---

## 📱 效果预览

你给公众号发微信消息 → AI 以伴侣身份智能回复 → 所有聊天都会记住

```
你：在干嘛呢～
小薇：刚在看一本小说呢～突然就想到你了（笑）
      你今天工作累不累呀？🧡
```

---

## 🚀 部署教程（30分钟完成）

### 第一步：准备一个 AI API Key

#### 选项 A：使用 Claude API（推荐，回复最自然）
1. 访问 [console.anthropic.com](https://console.anthropic.com) 注册账号
2. 在 API Keys 页面创建一个 Key
3. 充一点钱（$5 够聊很久）

#### 选项 B：使用 OpenAI 兼容 API
支持任意使用 OpenAI 格式的 API：
- **OpenAI** — [platform.openai.com](https://platform.openai.com)
- **DeepSeek**（国产便宜） — [platform.deepseek.com](https://platform.deepseek.com)
- **通义千问**（阿里云） — [dashscope.aliyun.com](https://dashscope.aliyun.com)
- **Moonshot / Kimi** — [platform.moonshot.cn](https://platform.moonshot.cn)

> 💡 **省钱建议**：初次使用选「gpt-4o-mini」或「claude-3-haiku」，效果好且便宜

---

### 第二步：注册微信公众号（订阅号）

1. 打开 [mp.weixin.qq.com](https://mp.weixin.qq.com)
2. 点击「立即注册」→ 选择 **订阅号**（个人可注册）
3. 填写邮箱、密码、激活邮件
4. 选择「中国大陆」→「个人」
5. 用你的微信扫码，完成主体信息登记（身份证 + 微信绑定）
6. 设置公众号名称、头像、介绍
7. ✅ 注册完成！

> ⏱ 全程约 5 分钟，审核通常即时通过

---

### 第三步：开通微信云托管

1. 打开 [微信云托管控制台](https://cloud.weixin.qq.com/cloudrun)
   - 或用公众号后台 → 「广告与服务」→ 「微信云托管」
2. **授权登录** — 用你的公众号管理员微信扫码
3. **开通环境**
   - 如果是首次使用，点击「新建环境」
   - 环境名称随便填，如 `my-ai-girlfriend`
   - 计费模式选择「**按量计费**」（有免费额度）
4. ✅ 环境创建成功

---

### 第四步：上传部署项目代码

#### 4.1 下载/获取代码

克隆或下载本项目到你的电脑：
```bash
git clone https://github.com/你的仓库/chat-assistant.git
# 或者直接下载 ZIP 解压
```

#### 4.2 修改配置

打开 `config.py`，修改以下内容：

```python
# ⚠️ 必改项
WECHAT_TOKEN = "随便填一个自己设的密码，比如：mywechat123"
# ↑ 这个要记住！第三步配置公众号时要填写同样的值

OPENAI_API_KEY = "sk-你的OpenAI密钥"
# 或
CLAUDE_API_KEY = "sk-ant-你的Claude密钥"

# ⚠️ 建议改（自定义 AI 角色）
USER_NICKNAME = "你的昵称"    # AI 会这么称呼你
AI_NAME = "小薇"              # AI 的名字
AI_RELATION = "女朋友"        # AI 和你的关系
```

> 🔒 **安全提示**：之后在微信云托管的环境变量里设置 API Key 更安全（见 4.5）

#### 4.3 打包成 ZIP

将整个项目文件夹打成 ZIP 压缩包（**注意：不是把文件夹打包，而是把里面的内容打包**）：
```
Chat_assistant.zip
├── app.py
├── config.py
├── Dockerfile
├── requirements.txt
├── core/
│   ├── __init__.py
│   ├── ai_engine.py
│   ├── memory.py
│   └── persona.py
├── wechat/
│   ├── __init__.py
│   └── handler.py
└── data/
```

#### 4.4 上传到云托管

1. 回到 [云托管控制台](https://cloud.weixin.qq.com/cloudrun)
2. 点击「**新建服务**」
3. 填写：
   - **服务名称**：`ai-assistant`（任意）
   - **上传方式**：选择「本地代码」→ 上传你的 ZIP
   - **服务端口**：`8080`
4. 点击「下一步」→「开始部署」

#### 4.5 设置环境变量（重要！）

部署成功后，在服务详情页 → 「**环境变量**」→ 点击「编辑」

添加以下变量（把你 API Key 填进去，比写在 config.py 里更安全）：

| 变量名 | 填写说明 | 示例值 |
|---|---|---|
| `WECHAT_TOKEN` | 你刚才设的 Token | `mywechat123` |
| `OPENAI_API_KEY` | 如果用 OpenAI 填这个 | `sk-proj-xxxxx` |
| `CLAUDE_API_KEY` | 如果用 Claude 填这个 | `sk-ant-xxxxx` |
| `USER_NICKNAME` | 你的昵称 | `宝贝` |
| `AI_NAME` | AI 的名字 | `小薇` |
| `AI_RELATION` | 关系设定 | `女朋友` |

点击「保存并重启」。

#### 4.6 获取服务域名

部署成功后，在服务详情页可以看到 **「默认域名」** ，类似：
```
https://ai-assistant-xxxx-xxxx.sh.run.tcloudbase.com
```
复制这个地址，下一步要用。

---

### 第五步：配置公众号服务器

1. 打开 [公众号后台](https://mp.weixin.qq.com) → 「设置与开发」→ 「基本配置」
2. 点击「**服务器配置**」→「修改配置」

   | 字段 | 填写内容 | 示例 |
   |---|---|---|
   | URL | 上一步复制的云托管域名 | `https://xxx.sh.run.tcloudbase.com` |
   | Token | 你自己设的 Token（和 config.py 一样） | `mywechat123` |
   | 消息加解密方式 | 选择「明文模式」| — |
   | 数据格式 | 选择「XML」| — |

3. 点击「提交」
4. ✅ 如果显示「提交成功」，说明配置正确！
5. 点击「**启用**」按钮

---

### 第六步：开始聊天！🎉

现在用你的微信给公众号发消息试试！

```
你发送：在吗～
AI 回复：在呢在呢～我刚还在想你怎么还不来找我呢（笑）
         今天过得怎么样呀？🧡
```

> ⏱ 第一次回复可能需要 5-10 秒（AI 模型加载），之后会快很多

---

## 🎨 自定义 AI 人设

### 修改性格

打开 `core/persona.py`，找到 `get_system_prompt()` 函数，修改里面的性格描述：

```python
# 比如改成「知心姐姐」风格
你是一个温柔知性的大姐姐，善解人意...
```

### 修改回复长度

在 `persona.py` 底部，修改回复长度指南的数字：
```python
# 回复长度指南
- 日常问候：1-2句话
- 深入聊天：3-5句话  ← 改这里
```

### 修改 AI 模型的性格参数

在 `core/ai_engine.py` 中修改 `temperature` 值：
- `0.7` — 更稳定、更可预测
- `0.9` — 更活泼、更有创造性
- `0.85` — 默认值，平衡

---

## 🔧 调试与管理

### 查看运行状态
访问 `https://你的域名/debug` 可以看到运行状态仪表盘

### 清除记忆
访问 `https://你的域名/forget?user_id=用户的OpenID`
（OpenID 可以从微信消息日志中看到）

### 查看日志
在云托管控制台 → 服务详情 → 「**日志**」，可以查看所有消息和错误

### 重启服务
在云托管控制台 → 服务详情 → 点击「重新部署」

---

## 💰 费用预估

| 项目 | 费用 |
|---|---|
| 微信公众号注册 | **免费** ✅ |
| 微信云托管免费额度 | 每月有免费额度，日常聊天足够 |
| Claude API (Haiku模型) | 大约 ¥0.5-1/天（日常使用） |
| OpenAI API (GPT-4o-mini) | 大约 ¥0.3-0.8/天（日常使用） |

> 微信云托管超出免费额度后按量计费，非常便宜（每月几十条消息不花钱）

---

## ❓ 常见问题

### Q: 为什么 AI 不回我消息？
A: 常见原因：① API Key 未设置或已过期 ② 云托管服务未运行 ③ 微信公众号服务器配置中有空格

### Q: 可以多个人同时用吗？
A: 默认设计为私人使用。如果你想让特定几个人使用，可以修改 `ai_engine.py` 中的白名单逻辑。

### Q: 聊天记录会丢失吗？
A: 保存在 `/app/data/memory.json`，云托管重启后仍在。如果重新部署会清空。

### Q: 不是程序员能搞定吗？
A: 这份教程就是为了非程序员准备的！每一步都有截图指引，遇到问题可以随时问我。

---

## 📝 项目结构

```
Chat_assistant/
├── app.py              # Flask 主应用（入口）
├── config.py           # 配置文件（改这里）
├── Dockerfile          # 容器部署配置
├── requirements.txt    # Python 依赖
├── core/
│   ├── persona.py      # AI 人设（改这里换性格）
│   ├── memory.py       # 聊天记忆系统
│   └── ai_engine.py    # AI API 调用引擎
├── wechat/
│   └── handler.py      # 微信消息处理
└── data/
    └── memory.json     # 聊天记录存储
```

---

## 📜 许可证

MIT License — 随便玩，随意修改

---

> **制作不易，如果觉得有用可以请我喝杯咖啡 ☕**
>
> 有任何问题随时在 GitHub 提 Issue 或直接问我！
