from typing import List

from fastapi import APIRouter, Depends

from .schemas import ChatItem, AgentItem, AgentCreateItem
from .services import get_agent_service

router = APIRouter()


@router.get("/agents", tags=["agents"], response_model=List[AgentItem])
async def read_agents(agent_service=Depends(get_agent_service)):
    return await agent_service.get_agents()


@router.post("/agents", tags=["创建agent"], response_model=AgentItem)
async def create_agent(agent_data: AgentCreateItem, agent_service=Depends(get_agent_service)):
    return await agent_service.create_agent(**agent_data.model_dump())


@router.get("/agents/{agent_id}", tags=["查询Agent详情"], response_model=AgentItem)
async def read_agent_detail(agent_id: str, agent_service=Depends(get_agent_service)):
    return await agent_service.get_agent(agent_id)

@router.post("/agents/{agent_id}/chat", )
async def create_agent_chat(agent_id: str, chat: ChatItem, agent_service=Depends(get_agent_service)):
    await agent_service.create_chat(agent_id, chat.content)
    return {"username": "Rick"}


@router.get("/info", )
async def get_info():
    return {"username": "Rick"}