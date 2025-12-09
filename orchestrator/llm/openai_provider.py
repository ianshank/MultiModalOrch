import os
from .base import LLMProvider

class OpenAIProvider(LLMProvider):
    def __init__(self, api_key: str = None, base_url: str = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY") or "lm-studio" # Fallback for LM Studio
        self.base_url = base_url or os.getenv("OPENAI_BASE_URL")
        
        # If explicitly set to LM Studio via env or other means, default the URL if not provided
        if os.getenv("LLM_PROVIDER") == "lm_studio" and not self.base_url:
            self.base_url = "http://localhost:1234/v1"

        if not self.api_key and not self.base_url:
            print("Warning: OPENAI_API_KEY not set.")
            self.mock_mode = True
        else:
            self.mock_mode = False
            from openai import AsyncOpenAI
            self.client = AsyncOpenAI(api_key=self.api_key, base_url=self.base_url)
            self.model = os.getenv("LLM_MODEL", "gpt-4o") # Allow model override

    async def generate_text(self, prompt: str, system_instruction: str = None) -> str:
        if self.mock_mode:
            return f"[MOCK OpenAI] Processed: {prompt[:50]}..."

        messages = []
        if system_instruction:
            messages.append({"role": "system", "content": system_instruction})
        messages.append({"role": "user", "content": prompt})

        response = await self.client.chat.completions.create(
            model=self.model,
            messages=messages
        )
        return response.choices[0].message.content

    async def analyze_image(self, image_path: str, prompt: str) -> str:
        if self.mock_mode:
            return f"[MOCK OpenAI] Image analysis not fully implemented in prototype."
        
        return "OpenAI Image analysis placeholder"
