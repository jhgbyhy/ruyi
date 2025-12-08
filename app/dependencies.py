from fastapi import Depends
from app.services import AgentService
from app.resources import AgentRepository

# 初始化 Repository (单例)
def get_agent_repository() -> AgentRepository:
    return AgentRepository()

# 初始化 Service (通过 DI 传入依赖)
def get_agent_service(repo: AgentRepository = Depends(get_agent_repository),) -> AgentService:
    return AgentService(agent_repo=repo)