import os
import google.generativeai as genai
from .base import LLMProvider

class GeminiProvider(LLMProvider):
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            print("Warning: GEMINI_API_KEY not set. Utils will mock responses.")
            self.mock_mode = True
        else:
            self.mock_mode = False
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-1.5-flash')

    async def generate_text(self, prompt: str, system_instruction: str = None) -> str:
        if self.mock_mode:
            return f"[MOCK Gemini] Processed: {prompt[:50]}..."
        
        # Note: 'system_instruction' handling depends on specific model capability or wrapper
        # For simplicity in '1.5-flash', we prepend.
        full_prompt = prompt
        if system_instruction:
            full_prompt = f"System: {system_instruction}\nUser: {full_prompt}"
            
        response = self.model.generate_content(full_prompt)
        return response.text

    async def analyze_image(self, image_path: str, prompt: str) -> str:
        if self.mock_mode:
            return f"[MOCK Gemini Image] Analyzed {image_path}"
            
        # Load image (assuming path is accessible)
        # Real implementation would need to handle efficient file loading/MIME types
        # For prototype: simple integration
        try:
            # Note: This requires the Pillow library usually
            import PIL.Image
            img = PIL.Image.open(image_path)
            response = self.model.generate_content([prompt, img])
            return response.text
        except ImportError:
            return "Error: Pillow (PIL) not installed for image processing."
        except Exception as e:
            return f"Gemini Error: {str(e)}"
