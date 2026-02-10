# services/qianwen_service.py

import os
from openai import OpenAI
from typing import Dict, Any, Optional

# 导入 Pydantic 模型
from models.schemas import AnswerResponse, QianwenMessage, QianwenPrompt, QianwenRequest # QianwenRequest 和 QianwenPrompt 在这里用不上，但保留作为参考
# 导入配置
from config import QIANWEN_API_KEY, QIANWEN_MODEL_NAME, QIANWEN_API_URL

# --- OpenAI Client 配置 ---
# 确保 QIANWEN_API_KEY 是你的阿里云百炼 API Key (sk-xxx)
# 确保 QIANWEN_API_URL 是 https://dashscope.aliyuncs.com/compatible-mode/v1
try:
    client = OpenAI(
        api_key=QIANWEN_API_KEY,
        base_url=QIANWEN_API_URL,
    )
except Exception as e:
    print(f"Error initializing OpenAI client: {e}")
    # 在实际应用中，可以考虑让 FastAPI 在启动时就抛出错误，而不是运行时
    client = None # 设置为 None，以便后续函数能够检测到客户端未初始化

# --- 服务函数 ---
def call_qianwen_api_with_sdk(user_question: str, system_prompt: str) -> AnswerResponse:
    """
    调用千问API，获取回答，使用 OpenAI SDK。

    Args:
        user_question: 用户提出的问题。
        system_prompt: 系统预设的提示词。

    Returns:
        AnswerResponse (后端返回给前端的响应模型)。
    """
    if client is None:
        return AnswerResponse(
            answer="AI service is not initialized properly. Please check server logs.",
            request_id=None,
            usage=None
        )

    try:
        # 1. 调用 OpenAI SDK 的 chat.completions.create 方法
        completion = client.chat.completions.create(
            model=QIANWEN_MODEL_NAME,
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': user_question},
            ],
            # 参数可以根据需要从 config 或其他地方传递，这里直接硬编码示例
            temperature=0.7,
            top_p=0.9,
            max_tokens=1024
        )

        # 2. 从 SDK 返回的 completion 对象中提取信息
        ai_answer = completion.choices[0].message.content
        request_id = completion.id if completion.id else None # SDK 返回的 completion 对象有 id 字段
        
        # usage 对象可能为 None, 需要安全访问
        usage_dict: Optional[Dict[str, Any]] = None
        if completion.usage:
            try:
                usage_dict = completion.usage.model_dump()
            except Exception as e:
                print(f"Error converting usage object to dict: {e}")
                usage_dict = None # 如果转换失败，则设为 None

        return AnswerResponse(
            answer=ai_answer,
            request_id=request_id,
            usage=usage_dict
        )

    except Exception as e:
        print(f"Error calling Qianwen API with SDK: {e}")
        # 返回一个符合 AnswerResponse 格式的错误响应
        return AnswerResponse(
            answer=f"Error communicating with AI service: {str(e)}",
            request_id=None,
            usage=None
        )
