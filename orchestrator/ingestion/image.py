import uuid
from typing import Any, Dict
from ..core.types import ModalityType, DataSegment
from .base import BaseIngestor

class ImageIngestor(BaseIngestor):
    def allowed_modalities(self):
        return [ModalityType.IMAGE]

    async def process(self, content: Any, metadata: Dict = None) -> DataSegment:
        # In a real app, 'content' might be a path or bytes.
        # We would run OCR, Object Detection here.
        
        return DataSegment(
            id=str(uuid.uuid4()),
            modality=ModalityType.IMAGE,
            content=content, # Assuming path for now
            metadata=metadata or {"processed": False, "dims": "1024x1024"}
        )
