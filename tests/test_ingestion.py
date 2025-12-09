import pytest
import shutil
import os
from orchestrator.core.types import ModalityType, DataSegment
from orchestrator.ingestion.text import TextIngestor
from orchestrator.ingestion.image import ImageIngestor

@pytest.mark.asyncio
async def test_text_ingestion():
    ingestor = TextIngestor()
    content = "Test content"
    segment = await ingestor.process(content, {"source": "test"})
    
    assert segment.modality == ModalityType.TEXT
    assert segment.content == content
    assert segment.metadata["source"] == "test"
    assert segment.id is not None

@pytest.mark.asyncio
async def test_image_ingestion():
    ingestor = ImageIngestor()
    # Create a dummy file
    os.makedirs("temp_test", exist_ok=True)
    dummy_path = "temp_test/test_image.png"
    with open(dummy_path, "w") as f:
        f.write("dummy image content")
        
    try:
        segment = await ingestor.process(dummy_path)
        assert segment.modality == ModalityType.IMAGE
        assert segment.content == dummy_path
    finally:
        shutil.rmtree("temp_test")
