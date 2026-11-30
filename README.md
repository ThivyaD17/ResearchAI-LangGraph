# ResearchAI - LangGraph

A research assistant agent built using Python
and LangGraph.

## Project Objective

Develop a stateful research assistant that
integrates research tools, conditional routing,
conversation memory and error handling.

## Development Status

Project setup in progress.

## System Architecture

```mermaid
flowchart TD
    A[User Input] --> B[Planner Node]
    B --> C{Research Required?}

    C -->|Yes| D[Researcher Node]
    C -->|No| G[Responder Node]

    D --> E[Simulated Web Search]
    D --> F[Local Document Retrieval]

    E --> G
    F --> G

    G -.-> H[Optional Gemini LLM]
    H -.-> G

    I[(SQLite Checkpoint Memory)] -.-> B
    I -.-> G

    G --> J[Final Answer]
```