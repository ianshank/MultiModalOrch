import uuid
from typing import Any, Dict
from ..core.types import ModalityType, DataSegment
from .base import BaseIngestor

class TextIngestor(BaseIngestor):
    def allowed_modalities(self):
        return [ModalityType.TEXT]

    async def process(self, content: Any, metadata: Dict = None) -> DataSegment:
        # In a real app, we might clean text, detect PII, etc.
        if not isinstance(content, str):
            raise ValueError("TextIngestor expects string content")
        
        return DataSegment(
            id=str(uuid.uuid4()),
            modality=ModalityType.TEXT,
            content=content,
            metadata=metadata or {}
        )
