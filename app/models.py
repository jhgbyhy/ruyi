import uuid
from tortoise.models import Model
from tortoise import fields


class Provider(Model):
    name = fields.CharField(max_length=255, description="名称")
    display_name = fields.CharField(max_length=255, description="显示名称")
    description = fields.TextField(description="描述")
    create_time = fields.DatetimeField(auto_now_add=True, description="创建时间")
    update_time = fields.DatetimeField(auto_now=True, description="更新时间")


class ProviderModel(Model):
    name = fields.CharField(max_length=255, description="名称")
    provider = fields.ForeignKeyField("models.Provider", related_name="configs", description="模型的供应商")
    create_time = fields.DatetimeField(auto_now_add=True, description="创建时间")
    update_time = fields.DatetimeField(auto_now=True, description="更新时间")


class ModelConfig(Model):
    model = fields.ForeignKeyField("models.ProviderModel", related_name="configs", description="关联的模型")
    base_url = fields.CharField(max_length=255, description="Base URL", null=True, default=None)
    api_key = fields.CharField(max_length=255, description="API Key")
    create_time = fields.DatetimeField(auto_now_add=True, description="创建时间")
    update_time = fields.DatetimeField(auto_now=True, description="更新时间")


class Agent(Model):
    uid = fields.UUIDField(unique=True, index=True, default=uuid.uuid4)
    name = fields.CharField(max_length=255)
    description = fields.TextField(description="描述")
    llm_config = fields.OneToOneField("models.ModelConfig", related_name="agent", description="LLM配置", null=True)
    create_time = fields.DatetimeField(auto_now_add=True)
    update_time = fields.DatetimeField(auto_now=True)
