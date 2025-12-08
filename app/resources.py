from .models import Agent


class AgentRepository:

    @staticmethod
    async def get_agents():
        return await Agent.all()

    @staticmethod
    async def get_agent_by_id(agent_id: str):
        return await Agent.get(uid=agent_id)

    @staticmethod
    async def create_agent(name: str, prompt: str, description: str = None) -> Agent:
        return await Agent.create(name=name, prompt=prompt, description=description)


def get_agent_repository() -> AgentRepository:
    return AgentRepository()