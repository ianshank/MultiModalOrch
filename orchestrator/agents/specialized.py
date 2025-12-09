from abc import ABC, abstractmethod
from ..core.types import AgentResponse, MultimodalContext

class specializedAgent(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    async def process(self, context: MultimodalContext) -> AgentResponse:
        pass

class VideoAnalysisAgent(specializedAgent):
    @property
    def name(self):
        return "VideoAgent"

    async def process(self, context: MultimodalContext) -> AgentResponse:
        # Check for video/image segments
        image_segments = [s for s in context.segments if s.modality.value == "image"]
        if not image_segments:
            return AgentResponse(
                agent_name=self.name,
                action="skip",
                content="No visual data to analyze.",
                confidence=0.0
            )
        
        return AgentResponse(
            agent_name=self.name,
            action="analyze",
            content=f"Analyzed {len(image_segments)} visual inputs. Found potential objects...",
            confidence=0.85
        )

class ResearchAgent(specializedAgent):
    @property
    def name(self):
        return "ResearchAgent"

    async def process(self, context: MultimodalContext) -> AgentResponse:
        return AgentResponse(
            agent_name=self.name,
            action="rag_search",
            content="Cross-referencing context with enterprise knowledge base...",
            confidence=0.9
        )
