import asyncio
import os
from orchestrator.core.engine import OrchestrationEngine
from orchestrator.core.types import ModalityType
from orchestrator.ingestion.text import TextIngestor
from orchestrator.ingestion.image import ImageIngestor

async def main():
    print("Initializing Enterprise Multimodal Orchestrator...")
    engine = OrchestrationEngine()
    
    # Initialize specific ingestors (in valid implementation these might be registered)
    text_ingestor = TextIngestor()
    image_ingestor = ImageIngestor()

    print("\n--- Ingestion Phase ---")
    # Simulate Text Ingestion
    txt_content = "Annual report Q3 financial results show 15% increase in revenue."
    sid1 = await engine.ingest(ModalityType.TEXT, txt_content, {"source": "email"})
    
    # Simulate Image Ingestion
    img_path = "mock_chart.png"
    sid2 = await engine.ingest(ModalityType.IMAGE, img_path, {"source": "dashboard_screenshot"})

    print("\n--- Reasoning Phase ---")
    query = "Summarize the financial performance based on the report and the chart."
    response = await engine.dispatch(query)

    print(f"\n[FINAL RESPONSE]\nAgent: {response.agent_name}\nAction: {response.action}\nContent: {response.content}")

if __name__ == "__main__":
    asyncio.run(main())
