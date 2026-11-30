
# ResearchAI - LangGraph

![CI](https://github.com/ThivyaD17/ResearchAI-LangGraph/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-025E73)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-Optional-4285F4)
![Testing](https://img.shields.io/badge/Testing-Unittest-green)

## Project Overview

ResearchAI is a stateful research assistant developed using Python
and LangGraph. The agent analyses user queries, determines whether
research is required, retrieves relevant information from multiple
sources and generates a structured response.

The system supports conditional routing, persistent conversation
memory, tool integration, error handling and optional Gemini LLM
integration.

## Project Objective

The objective of this project is to develop a reliable research
assistant that demonstrates:

- Agent-based workflow orchestration using LangGraph.
- Intelligent decision-making through conditional routing.
- Integration of multiple research tools.
- Persistent state management across conversation turns.
- Graceful error handling and fallback mechanisms.
- Automated software testing and continuous integration.

## Key Features

- Planner, Researcher and Responder nodes.
- Conditional routing based on user input.
- Simulated web search.
- Local document retrieval.
- Keyword-based relevance scoring.
- Source references in research responses.
- Persistent memory using SQLite checkpoints.
- Previous research topic retrieval.
- Optional Gemini LLM summarisation.
- Fallback responses when the LLM is unavailable.
- Error handling for research tool failures.
- Input validation and greeting detection.
- Automated unit testing.
- GitHub Actions CI pipeline.

## System Architecture

```mermaid
flowchart TD
    A["User Input"] --> B["Planner Node"]
    B --> C{"Research Required?"}

    C -->|Yes| D["Researcher Node"]
    C -->|No| G["Responder Node"]

    D --> E["Simulated Web Search"]
    D --> F["Local Document Retrieval"]

    E --> G
    F --> G

    G -.-> H["Optional Gemini LLM"]
    H -.-> G

    I[("SQLite Checkpoint Memory")] -.-> B
    I -.-> G
    G -.-> I

    G --> J["Final Answer"]
```

## Workflow Explanation

### 1. Planner Node

Analyses the user's input and determines whether research is
required. Greetings, empty inputs and memory-related questions
can bypass the research process.

### 2. Researcher Node

Collects relevant information using two research tools:

- Simulated web search.
- Local document retrieval.

The tools use keyword-based relevance scoring to identify
matching information from JSON datasets.

### 3. Responder Node

Processes the collected information and prepares the final
response with source references. When configured, Gemini can
summarise the research findings.

### 4. Persistent Memory

SQLite checkpoints maintain conversation state and allow
the agent to retrieve the previous research topic even
after restarting the application.

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| LangGraph | Agent workflow orchestration |
| LangChain | LLM integration |
| SQLite | Persistent state management |
| Google Gemini | Optional AI summarisation |
| JSON | Research data storage |
| Python-dotenv | Environment configuration |
| Unittest | Automated unit testing |
| GitHub Actions | Continuous integration |
| Git | Version control |

## Project Structure

```text
ResearchAI-LangGraph/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── data/
│   ├── research_documents.json
│   └── web_sources.json
│
├── tests/
│   ├── __init__.py
│   └── test_tools.py
│
├── .env.example
├── .gitignore
├── main.py
├── tools.py
├── llm.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### Prerequisites

- Python
- Git
- Internet connection for dependency installation
- Google Gemini API key (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/ThivyaD17/ResearchAI-LangGraph.git
cd ResearchAI-LangGraph
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Install Dependencies

Windows:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

macOS or Linux:

```bash
./venv/bin/python -m pip install -r requirements.txt
```

## Optional Gemini Configuration

The application can operate without a Gemini API key.

To enable Gemini summarisation, create a `.env` file in the
project root using `.env.example` as a reference.

```env
GOOGLE_API_KEY=your_api_key
GEMINI_MODEL=your_available_gemini_model
```

Replace the placeholders with your own API key and an available
Gemini model ID.

Never commit the `.env` file or API credentials to GitHub.

If Gemini is not configured or becomes unavailable, the
application falls back to the original research information.

## Running the Application

Windows:

```powershell
.\venv\Scripts\python.exe main.py
```

macOS or Linux:

```bash
./venv/bin/python main.py
```

Enter a research topic when prompted.

Type `exit` to close the application.

## Example Queries

### Example 1: Research Query

```text
You: Artificial Intelligence

Planner: Analysing user input...
Decision: Research required.
Researcher: Collecting information...
[Tool 1] Searching simulated web data...
[Tool 2] Retrieving local documents...
Responder: Preparing the answer...
```

The agent returns research findings and source references.

### Example 2: Conditional Routing

```text
You: Hello

Planner: Analysing user input...
Decision: Research not required.
Responder: Preparing the answer...

ResearchAI:
Hello! How can I help with your research?
```

### Example 3: Conversation Memory

```text
You: Artificial Intelligence

You: What was my previous topic?

ResearchAI:
Your previous research topic was Artificial Intelligence.
```

The previous research topic remains available after
restarting the application.

### Example 4: Error Handling

```text
You: Artificial Intelligence simulate error

[Error] Web search failed: Simulated network failure
[Tool 2] Retrieving local documents...
```

The application continues using the available local
document information instead of terminating unexpectedly.

### Example 5: Unknown Topic

```text
You: Unknown Topic

ResearchAI:
Web Research:
No matching information found.
Source: Unavailable

Document Research:
No matching information found.
Source: Unavailable
```

## Automated Testing

The project uses Python Unittest to validate research
tool functionality.

Run the tests on Windows:

```powershell
.\venv\Scripts\python.exe -m unittest discover -s tests -v
```

Test coverage includes:

- Simulated web search.
- Local document retrieval.
- Generative AI queries.
- Warehouse management queries.
- Unknown research topics.
- Simulated web search failures.

The initial test suite successfully passed all six unit tests.

## Continuous Integration

GitHub Actions automatically executes the configured test
suite when changes are pushed to the repository.

The CI pipeline helps identify software defects and maintain
code reliability throughout development.

## Design Decisions and Trade-offs

- LangGraph provides a structured and maintainable agent workflow.
- Conditional routing avoids unnecessary research operations.
- SQLite provides lightweight persistent memory without requiring
  an external database server.
- JSON datasets provide predictable and reproducible research results.
- Optional Gemini integration reduces dependency on external APIs.
- Keyword-based retrieval is lightweight but has limited semantic
  understanding compared with embedding-based retrieval.

## Challenges and Solutions

One challenge was maintaining conversation state after the
application was closed.

This was addressed by integrating SQLite checkpoint memory,
allowing the agent to preserve and retrieve previous research
topics across application restarts.

Another challenge was handling research tool failures.
Exception handling and fallback mechanisms were implemented
to allow the application to continue operating when one
research source becomes unavailable.

## Current Limitations

- Web search uses simulated research data rather than live internet search.
- Research results depend on the available JSON datasets.
- Keyword matching has limited semantic understanding.
- Gemini summarisation requires valid API configuration.
- The application currently uses a command-line interface.

## Future Improvements

- Integrate real-time web search APIs.
- Implement semantic search using vector embeddings.
- Support PDF and document uploads.
- Improve conversation history management.
- Introduce multi-user session support.
- Develop a web-based user interface.
- Expand automated testing and evaluation.

## Development Status

Core research workflow, persistent memory, conditional routing,
research tools, error handling, optional LLM integration and
automated testing have been implemented.

## Author

Thivyasree Sunder

Bachelor of Computer Science (Data Science)

## Conclusion

ResearchAI demonstrates how LangGraph can be used to build
a stateful and modular research assistant with multiple tools,
persistent memory, conditional decision-making and reliable
fallback mechanisms.
