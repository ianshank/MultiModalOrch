import os
import pytest
from orchestrator.llm.factory import get_llm_provider
from orchestrator.llm.gemini import GeminiProvider
from orchestrator.llm.openai_provider import OpenAIProvider

def test_factory_default():
    # Default should be Gemini
    if "LLM_PROVIDER" in os.environ:
        del os.environ["LLM_PROVIDER"]
    provider = get_llm_provider()
    assert isinstance(provider, GeminiProvider)

def test_factory_openai():
    os.environ["LLM_PROVIDER"] = "openai"
    try:
        provider = get_llm_provider()
        assert isinstance(provider, OpenAIProvider)
    finally:
        del os.environ["LLM_PROVIDER"]

@pytest.mark.asyncio
async def test_gemini_mock():
    # Ensure no API key triggers mock mode
    if "GEMINI_API_KEY" in os.environ:
        del os.environ["GEMINI_API_KEY"]
    
    provider = GeminiProvider()
    assert provider.mock_mode is True
    
    resp = await provider.generate_text("Hello")
    assert "[MOCK Gemini]" in resp
