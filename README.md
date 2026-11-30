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
![CI](https://github.com/ThivyaD17/ResearchAI-LangGraph/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-025E73)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-Optional-4285F4)
![Testing](https://img.shields.io/badge/Testing-Unittest-green)