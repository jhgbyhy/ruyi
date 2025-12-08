import uuid
from typing import Optional
from pydantic import BaseModel, Field



class AgentItem(BaseModel):
    uid: uuid.UUID = Field(title="智能体ID")
    name: str = Field(title="智能体名称")
    description: Optional[str] = Field(None, title="描述", max_length=300)
    prompt : str = Field(title="提示语")
    crete_time : str = Field(title="创建时间")
    update_time : str = Field(title="更新时间")
    status : int = Field(title="状态")
    creator  : str = Field(title="创建者")
    Large_model : str = Field(title="模型配置")


class AgentCreateItem(BaseModel):
    name: str = Field(title="智能体名称")
    description: Optional[str] = Field(None, title="描述", max_length=300)
    prompt : str = Field(title="提示语")
    Large_model : str = Field(title="模型配置")


class ChatItem(BaseModel):
    content: str