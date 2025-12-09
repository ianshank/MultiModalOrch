from abc import ABC, abstractmethod
from typing import Any, Dict
from ..core.types import ModalityType, DataSegment

class BaseIngestor(ABC):
    @abstractmethod
    def allowed_modalities(self) -> list[ModalityType]:
        pass

    @abstractmethod
    async def process(self, content: Any, metadata: Dict = None) -> DataSegment:
        pass
