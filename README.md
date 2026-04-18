# QuickRouter API Examples

国内直连调用 GPT、Claude、Gemini、DeepSeek、GLM、Grok 的完整代码示例。

QuickRouter API 面向国内开发者，兼容 OpenAI 接口协议，一个 Key 接入 300+ 主流 AI 模型。

## 快速开始

```bash
pip install openai
```

```python
from openai import OpenAI

client = OpenAI(
    api_key="你的API_KEY",
    base_url="https://api.quickrouter.ai/"
)

response = client.chat.completions.create(
    model="claude-opus-4-5",
    messages=[
        {"role": "system", "content": "你是一个简洁的中文助手。"},
        {"role": "user", "content": "你好，介绍一下 QuickRouter API。"}
    ]
)

print(response.choices[0].message.content)
```

## 示例目录

- `examples/python/claude_chat.py`
- `examples/python/gpt_chat.py`
- `examples/python/gemini_chat.py`
- `examples/python/deepseek_chat.py`

## 支持模型

- OpenAI GPT-4o
- Anthropic Claude
- Google Gemini
- DeepSeek
- GLM
- Grok
- 300+ 更多模型

## 特点

- 国内开发者友好
- 兼容 OpenAI SDK
- 一个 Key 调用多模型
- 按量付费，无月费

## 官方链接

- 官网：[https://quickrouter.ai](https://quickrouter.ai)
- API 地址：`https://api.quickrouter.ai/`
