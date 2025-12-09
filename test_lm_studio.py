import asyncio
import os
from orchestrator.llm.factory import get_llm_provider

async def test_lm_studio():
    print("Testing connection to LM Studio...")
    
    # Force provider to LM Studio
    os.environ["LLM_PROVIDER"] = "lm_studio"
    
    provider = get_llm_provider()
    print(f"Provider initialized: {type(provider).__name__}")
    print(f"Base URL: {provider.client.base_url}")
    
    try:
        response = await provider.generate_text("Hello, are you working?", system_instruction="Respond with 'Yes, I am working'.")
        print("\n[SUCCESS] LM Studio Response:")
        print(response)
    except Exception as e:
        print(f"\n[FAILURE] Connection failed or Model not found.")
        print(f"Error: {e}")
        if "404" in str(e):
            print("\n[TIP] It looks like the requested model was not found.")
            print("Ensure a model is loaded in LM Studio.")
            print("Try setting the model name explicitly:")
            print("  $env:LLM_MODEL='model-identifier-in-lm-studio'")
            print("  python test_lm_studio.py")

if __name__ == "__main__":
    asyncio.run(test_lm_studio())
