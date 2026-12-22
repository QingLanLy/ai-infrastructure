from langchain.chat_models import init_chat_model
from deal_pilot.config.openai_settings import openai_settings


def create_model(**kwargs):
    kwargs.pop("model_provider", None)  # 删除 model_provider 字段
    kwargs.pop("thinking", None)
    config = {
        "model": openai_settings.default_model,
        "api_key": openai_settings.api_key,
        "base_url": openai_settings.base_url,
        "model_provider": "openai_reasoning",
        "use_responses_api": True,
    }
    config.update(kwargs)

    model = init_chat_model(**config)
    return model
