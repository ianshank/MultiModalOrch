import pytest
from orchestrator.core.engine import OrchestrationEngine
from orchestrator.core.types import ModalityType

@pytest.mark.asyncio
async def test_engine_flow():
    engine = OrchestrationEngine()
    
    # Test Ingest
    sid = await engine.ingest(ModalityType.TEXT, "Hello world")
    assert sid is not None
    assert len(engine.context.segments) == 1
    
    # Test Dispatch
    response = await engine.dispatch("Analyze this")
    assert response.agent_name == "MasterOrchestrator"
    assert response.action == "respond"
    assert "Hello world" in str(engine.context.segments[0].content)
