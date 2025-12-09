from abc import ABC, abstractmethod
from typing import List, Optional, Any

class LLMProvider(ABC):
    @abstractmethod
    async def generate_text(self, prompt: str, system_instruction: Optional[str] = None) -> str:
        pass

    @abstractmethod
    async def analyze_image(self, image_path: str, prompt: str) -> str:
        """Analyze an image and return text description/answer."""
        pass
