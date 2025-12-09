from typing import List, Dict
from .types import MultimodalContext, AgentResponse, DataSegment, ModalityType
import uuid

class OrchestrationEngine:
    def __init__(self):
        self.context = MultimodalContext()
        self.active_agents = []
        from ..llm.factory import get_llm_provider
        self.llm = get_llm_provider()

    async def ingest(self, modality: ModalityType, content: any, metadata: Dict = None) -> str:
        """Ingest data into the system and return a segment ID."""
        segment_id = str(uuid.uuid4())
        segment = DataSegment(
            id=segment_id,
            modality=modality,
            content=content,
            metadata=metadata or {}
        )
        self.context.segments.append(segment)
        print(f"[Orchestrator] Ingested {modality.value} segment: {segment_id}")
        return segment_id

    async def run_fusion(self):
        """Merge segments into a unified state (mock implementation)."""
        # In a real system, this would align embeddings, run cross-modal attention, etc.
        print(f"[Orchestrator] Fusing {len(self.context.segments)} segments...")
        self.context.global_metadata["fusion_status"] = "completed"
    
    async def dispatch(self, query: str) -> AgentResponse:
        """Dispatch the fusion context to agents and get a response."""
        await self.run_fusion()
        
        print(f"[Orchestrator] Dispatching query: '{query}'")
        
        # Build Context String
        context_str = "Context Items:\n"
        for seg in self.context.segments:
            context_str += f"- [{seg.modality.value}] {seg.content} (Meta: {seg.metadata})\n"
            
        prompt = f"Context:\n{context_str}\n\nQuery: {query}\n\nBased on the context, answer the query."
        
        try:
            llm_response = await self.llm.generate_text(prompt, system_instruction="You are an Enterprise Orchestrator.")
        except Exception as e:
            llm_response = f"LLM Error: {str(e)}"
        
        return AgentResponse(
            agent_name="MasterOrchestrator",
            action="respond",
            content=llm_response,
            confidence=0.95
        )
