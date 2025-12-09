# Enterprise Multimodal Orchestrator

A robust, enterprise-grade Multimodal Orchestrator designed to ingest various data types (text, images), fuse them, and utilize specialized agents and LLM providers to generate intelligent responses.

## Architecture

```mermaid
graph TD
    User[User/Client] -->|API Request| API[FastAPI Server]
    API -->|Dispatch| Engine[Orchestration Engine]
    
    subgraph Ingestion Layer
        Text[Text Ingestor]
        Image[Image Ingestor]
    end
    
    Engine -->|Ingest Data| Ingestion Layer
    
    subgraph Fusion Layer
        Fusion[Context Fusion]
    end
    
    Ingestion Layer -->|Raw Data| Fusion
    Fusion -->|Unified Context| Engine
    
    subgraph Intelligent Layer
        Agents[Specialized Agents]
        LLM[LLM Router/Provider]
    end
    
    Engine -->|Route Query| Intelligent Layer
    LLM -->|OpenAI/Gemini| ExternalLLM[External LLM APIs]
    
    Intelligent Layer -->|Response| Engine
    Engine -->|Final Result| API
    API -->|Response| User
```

## Features

- **Multimodal Ingestion**: Supports text and image data ingestion.
- **Context Fusion**: Merges data from different modalities into a unified context.
- **Pluggable LLM Providers**: Integration with OpenAI and Gemini.
- **Specialized Agents**: Extensible agent architecture for specific tasks.
- **FastAPI Interface**: high-performance REST API.

## Project Structure

- `orchestrator/`: Core logic
  - `api/`: REST API endpoints
  - `core/`: Orchestration engine and types
  - `ingestion/`: Modules for different data types
  - `fusion/`: Context merging logic
  - `llm/`: LLM provider integrations
  - `agents/`: Specialized agent implementations
- `ui/`: Frontend interface
- `tests/`: Comprehensive test suite

## Getting Started

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Server**
   ```bash
   uvicorn orchestrator.api.server:app --reload
   ```

3. **Run the CLI Demo**
   ```bash
   python main.py
   ```
