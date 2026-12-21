from langchain.chat_models import init_chat_model
from deal_pilot.config.openai_settings import openai_settings


def create_model(**kwargs):
    config = {
        "model": openai_settings.default_model,
        "api_key": openai_settings.api_key,
        "base_url": openai_settings.base_url,
        "model_provider": "openai",
    }
    config.update(kwargs)

    model = init_chat_model(**config)
    return model
