from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi import FastAPI, UploadFile, File, Form
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import shutil
import os

from ..core.engine import OrchestrationEngine
from ..core.types import ModalityType

app = FastAPI(title="Enterprise Multimodal Orchestrator")

# Mount Static UI
app.mount("/static", StaticFiles(directory="ui"), name="static")

@app.get("/")
async def read_index():
    return FileResponse('ui/index.html')

engine = OrchestrationEngine()

class TextRequest(BaseModel):
    content: str
    metadata: Optional[dict] = {}

@app.post("/ingest/text")
async def ingest_text(request: TextRequest):
    segment_id = await engine.ingest(ModalityType.TEXT, request.content, request.metadata)
    return {"status": "success", "segment_id": segment_id}

@app.post("/ingest/image")
async def ingest_image(file: UploadFile = File(...)):
    # Save file temporarily
    path = f"temp_{file.filename}"
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    segment_id = await engine.ingest(ModalityType.IMAGE, path, {"filename": file.filename})
    return {"status": "success", "segment_id": segment_id}

@app.post("/dispatch")
async def dispatch(query: str):
    response = await engine.dispatch(query)
    return response

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
