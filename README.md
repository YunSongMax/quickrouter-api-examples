# QuickRouter API Examples

用 curl、Python 和 Node.js 调用 [QuickRouter](https://quickrouter.ai)。下面的示例分别演示 Chat Completions、Responses 与 Anthropic Messages，并标出每种接口读取回答的位置。

## 准备环境

通过密钥管理工具把 `QUICKROUTER_API_KEY` 注入当前终端。不要把密钥写进脚本、截图或 Git。先在[模型目录与价格表](https://quickrouter.ai/models)核对接口、计价单位和分组权限。各示例可独立运行，真实请求可能产生费用。

| 协议 | SDK 基址 | 完整请求路径 | 读取文字 |
| --- | --- | --- | --- |
| Chat Completions | `https://api.quickrouter.ai/v1` | `/v1/chat/completions` | `choices[0].message.content` |
| Responses | `https://api.quickrouter.ai/v1` | `/v1/responses` | Python SDK 的 `output_text` |
| Anthropic Messages | `https://api.quickrouter.ai`（不带 `/v1`） | `/v1/messages` | `content` 中的文本块 |

## curl 调用 Chat Completions

在 Bash 中运行。把认证头通过标准输入交给 curl，避免把密钥直接放进命令行参数。

```bash
: "${QUICKROUTER_API_KEY:?请先设置 QUICKROUTER_API_KEY}"
printf 'Authorization: Bearer %s\n' "$QUICKROUTER_API_KEY" |
  curl -sS --fail-with-body --max-time 60 https://api.quickrouter.ai/v1/chat/completions \
    -H @- -H 'Content-Type: application/json' \
    --data '{"model":"deepseek-v4.1-flash","messages":[{"role":"user","content":"只回复 OK"}]}'
```

## Python 调用 Chat Completions

在仓库根目录安装 `python -m pip install -U openai anthropic`。选一个脚本运行，例如 `python examples/python/claude_chat.py`。

| 脚本 | 模型 ID |
| --- | --- |
| [Claude](examples/python/claude_chat.py) | `claude-sonnet-5-5` |
| [GPT](examples/python/gpt_chat.py) | `gpt-6.2-sol` |
| [Gemini](examples/python/gemini_chat.py) | `gemini-4-neon` |
| [DeepSeek](examples/python/deepseek_chat.py) | `deepseek-v4.1-flash` |

## Node.js 调用 Chat Completions

将以下代码保存为 `chat.mjs`，用 Node.js 22 或更新版本运行 `node chat.mjs`。

```js
const key = process.env.QUICKROUTER_API_KEY;
if (!key) throw new Error("Missing QUICKROUTER_API_KEY");

const response = await fetch("https://api.quickrouter.ai/v1/chat/completions", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    Authorization: `Bearer ${key}`,
  },
  body: JSON.stringify({
    model: "grok-4.7",
    messages: [{ role: "user", content: "只回复 OK" }],
  }),
  signal: AbortSignal.timeout(60000),
});
if (!response.ok) throw new Error(`HTTP ${response.status}`);
const data = await response.json();
console.log(data.choices[0].message.content);
```

## Python 调用 Responses

Responses 接收 `input`。示例使用 `gpt-6.2-astra`，如分组已开放 `gpt-6.3-astra`，可以只替换模型 ID 进行对照。下方使用 SDK 提供的 `output_text`，直接处理 HTTP 响应时应检查 `output` 数组中的消息与文本块。

```python
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["QUICKROUTER_API_KEY"],
    base_url="https://api.quickrouter.ai/v1",
    timeout=60,
    max_retries=0,
)
result = client.responses.create(model="gpt-6.2-astra", input="只回复 OK")
print(result.output_text)
```

## Python 调用 Anthropic Messages

Anthropic SDK 会拼接 `/v1/messages`。若看到 `/v1/v1/messages`，请检查基址。

```python
import os

from anthropic import Anthropic

client = Anthropic(
    api_key=os.environ["QUICKROUTER_API_KEY"],
    base_url="https://api.quickrouter.ai",
    timeout=60,
    max_retries=0,
)
result = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=64,
    messages=[{"role": "user", "content": "只回复 OK"}],
)
for block in result.content:
    if block.type == "text":
        print(block.text)
```

## 从脚本迁移到开发工具

- [QuickRouter Switch 配置 19 款客户端](https://doc.quickrouter.ai/docs/tutorial-quickstart-tool.html)
- [多 IDE 共用 API 的配置与验证](https://quickrouter.ai/blog/multi-ide-shared-api-key-proxy-guide)
- [Claude Code 原生 Messages 路径排查](https://quickrouter.ai/blog/claude-code-anthropic-base-url-migration-guide)

---

## Global Live Pricing, Migration & Creation Matrix

- **Live 280+ Model API Pricing (7 Languages):** [English (`/en/pricing`)](https://quickrouter.ai/en/pricing) · [中文 (`/pricing`)](https://quickrouter.ai/pricing) · [日本語 (`/ja/pricing`)](https://quickrouter.ai/ja/pricing) · [한국어 (`/ko/pricing`)](https://quickrouter.ai/ko/pricing) · [Español (`/es/pricing`)](https://quickrouter.ai/es/pricing) · [Русский (`/ru/pricing`)](https://quickrouter.ai/ru/pricing) · [Tiếng Việt (`/vi/pricing`)](https://quickrouter.ai/vi/pricing)
- **Billing-Group & Price History Ledger:** [API Price History Tracker](https://quickrouter.ai/en/pricing/history) · [Open GitHub Dataset (`llm-api-pricing-index`)](https://github.com/YunSongMax/llm-api-pricing-index)
- **400+ Side-by-Side Monthly Cost Calculators:** [GPT-6.3 Astra vs Claude Opus 5.6](https://quickrouter.ai/en/compare/gpt-6-3-astra-vs-claude-opus-5-6) · [DeepSeek V4 Pro vs Claude Sonnet 5.5](https://quickrouter.ai/en/compare/deepseek-v4-pro-vs-claude-sonnet-5-5) · [All Comparisons](https://quickrouter.ai/en/compare)
- **Gateway Cutover & SDK Tools:** [Migrate from OpenRouter](https://quickrouter.ai/en/switch/openrouter) · [cURL to Python/TS SDK Converter](https://quickrouter.ai/en/tools/curl-to-sdk) · [Wholesale & Enterprise API](https://quickrouter.ai/en/wholesale)
- **Desktop 2.0 & 1,200+ No-Login Web Templates:** [Download Desktop 2.0](https://quickrouter.ai/en/download) · [Drama Studio 2.0](https://quickrouter.ai/en/studio) · [Studio 2.0 Template Library](https://studio.quickrouter.ai/templates)
