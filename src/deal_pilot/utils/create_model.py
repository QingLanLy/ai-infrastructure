from langchain.chat_models import init_chat_model
from langchain_core.language_models.chat_models import BaseChatModel

from deal_pilot.config.nacos.nacos_schemas import AgentModelConfig
from deal_pilot.config.openai_settings import openai_settings
from deal_pilot.utils.shared import get_thread_id


def create_model(
    model_config: AgentModelConfig | None = None, **kwargs
) -> BaseChatModel:
    """根据 Agent 配置创建模型，也支持评分器传入参数覆盖。"""
    if model_config is None:
        model_config = AgentModelConfig()
    thinking = kwargs.pop("thinking", model_config.thinking)
    name = kwargs.pop("name", model_config.name)
    kwargs.pop("model_provider", None)
    extra_body = {"enable_thinking": thinking}
    extra_body.update(kwargs.pop("extra_body", None) or {})
    config = {
        "model": name,
        "api_key": openai_settings.api_key,
        "base_url": openai_settings.base_url,
        "model_provider": "openai_reasoning",
        "use_responses_api": True,
        "reasoning_effort": model_config.reasoning_effort,
        "extra_body": extra_body,
    }
    if model_config.temperature is not None:
        config["temperature"] = model_config.temperature
    if model_config.top_p is not None:
        config["top_p"] = model_config.top_p

    config.update(kwargs)

    try:
        thread_id = get_thread_id()
    except RuntimeError:
        # 独立脚本或评分器可能没有 LangGraph 运行上下文。
        thread_id = None
    if thread_id:
        headers = dict(config.get("default_headers") or {})
        headers["x-litellm-session-id"] = thread_id
        config["default_headers"] = headers

    return init_chat_model(**config)
