import os

from fastapi import Depends
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.messages import HumanMessage, AIMessage

from app.resources import get_agent_repository

from .models import Agent


class AgentService:
    def __init__(self, agent_repo, model: str, api_key: str, base_url: str):
        self.repo = agent_repo

    @staticmethod
    async def get_agents():
        # 获取所有智能体
        return await Agent.all()

    @staticmethod
    async def get_agent_by_id(uid: str) -> Agent:
        # 根据uid获取智能体模型
        return await Agent.get(uid=uid)

    async def create_agent(self, name: str, prompt: str, description=None, **kwargs):
        # 模型创建Agent
        print("创建智能体...", name)
        return await Agent.create(name=name, prompt=prompt, description=description, **kwargs)

    async def create_chat(self, agent_id: str, content: str):
        agent_int = await self.get_agent(agent_id)
        chat_model = init_chat_model("deepseek:deepseek-chat")
        # OpenAI( api_key=os.getenv("DASHSCOPE_API_KEY"),   base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",)

        HumanMessage(content=content)
        agent = create_agent(chat_model, system_prompt=agent_int.prompt)
        res = agent.invoke(HumanMessage(content=content))
        print(res.get("messages")[0])

    async def get_agent_model_config(self, agent_id: str) -> dict:
        """
        获取智能体的模型配置信息
        """
        agent_instance = await self.get_agent_by_id(agent_id)

        # 假设 AgentModel 有一个存储模型配置的 JSON 字段
        model_config = {
            "model_name": agent_instance.llm_config.model_name,
            "api_key": agent_instance.llm_config.api_key,  # ⚠️ 注意安全存储和检索
            "base_url": agent_instance.base_url
        }
        return model_config


def get_agent_service():
    return AgentService(repo=Depends(get_agent_repository))
