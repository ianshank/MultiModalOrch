from enum import Enum
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from datetime import datetime

class ModalityType(Enum):
    TEXT = "text"
    IMAGE = "image"
    AUDIO = "audio"
    VIDEO = "video"

class DataSegment(BaseModel):
    id: str
    modality: ModalityType
    content: Any  # Raw content or path
    metadata: Dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime = Field(default_factory=datetime.now)

class MultimodalContext(BaseModel):
    """Unified representation of reasoning context."""
    segments: List[DataSegment] = Field(default_factory=list)
    embeddings: Optional[Any] = None  # Placeholder for vector embeddings
    global_metadata: Dict[str, Any] = Field(default_factory=dict)

class AgentResponse(BaseModel):
    agent_name: str
    action: str
    content: str
    confidence: float
    metadata: Dict[str, Any] = Field(default_factory=dict)
