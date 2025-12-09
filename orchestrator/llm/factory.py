import os
from .base import LLMProvider
from .gemini import GeminiProvider
from .openai_provider import OpenAIProvider

def get_llm_provider() -> LLMProvider:
    provider_type = os.getenv("LLM_PROVIDER", "gemini").lower()
    
    if provider_type == "openai":
        return OpenAIProvider()
    elif provider_type == "lm_studio":
        return OpenAIProvider(base_url="http://localhost:1234/v1", api_key="lm-studio")
    else:
        return GeminiProvider()
