# models/schemas.py
from pydantic import BaseModel
from typing import List, Dict, Any

# 定义前端传递过来的用户问题结构
class UserQuestion(BaseModel):
    question: str

# 定义千问API的输入结构 (根据千问API文档调整)
class QianwenMessage(BaseModel):
    role: str # e.g., "user", "system"
    content: str

class QianwenPrompt(BaseModel):
    messages: List[QianwenMessage]

class QianwenRequest(BaseModel):
    model: str
    input: QianwenPrompt
    parameters: Dict[str, Any] = {} # 如temperature, top_p等

# 定义从千问API返回的响应结构 (根据千问API文档调整)
class QianwenResponse(BaseModel):
    status_code: int
    request_id: str
    code: str
    message: str
    output: Dict[str, Any] | None = None
    usage: Dict[str, Any] | None = None

# 定义后端返回给前端的响应结构
class AnswerResponse(BaseModel):
    answer: str
    request_id: str | None = None
    usage: Dict[str, Any] | None = None