
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite import SqliteSaver
from tools import web_search, document_retrieval
from llm import generate_summary


# 1. Define the agent state
class ResearchState(TypedDict, total=False):
    topic: str
    previous_topic: str
    needs_research: bool
    web_result: dict
    document_result: dict
    answer: str


# 2. Planner node
def planner(state: ResearchState):

    print("Planner: Analysing user input...")

    topic = state["topic"].strip()
    normalized = topic.lower()

    greetings = ["hello", "hi", "hey", "good morning"]

    memory_questions = [
        "what was my previous topic?",
        "what was my previous topic",
        "previous topic",
        "what did we research?"
    ]

    # Skip research for greetings, empty input
    # and questions about previous topics
    if (
        not topic
        or normalized in greetings
        or normalized in memory_questions
    ):

        print("Decision: Research not required.")

        return {
            "topic": topic,
            "needs_research": False
        }

    print("Decision: Research required.")

    return {
        "topic": topic,
        "needs_research": True
    }


# 3. Conditional routing
def route_decision(state: ResearchState):

    if state["needs_research"]:
        return "researcher"

    return "responder"



# 4. Researcher node with error handling
def researcher(state: ResearchState):

    print("Researcher: Collecting information...")

    topic = state["topic"]

    # Handle web search failure
    try:
        web_result = web_search(topic)

    except Exception as error:
        print(f"[Error] Web search failed: {error}")

        web_result = {
            "content": "Web search is temporarily unavailable.",
            "source": "Unavailable"
        }

    # Handle document retrieval failure
    try:
        document_result = document_retrieval(topic)

    except Exception as error:
        print(f"[Error] Document retrieval failed: {error}")

        document_result = {
            "content": "Document retrieval is temporarily unavailable.",
            "source": "Unavailable"
        }

    return {
        "web_result": web_result,
        "document_result": document_result,
        "previous_topic": topic
    }



# 5. Responder node
def responder(state: ResearchState):

    print("Responder: Preparing the answer...")

    topic = state["topic"].lower()

    memory_questions = [
        "what was my previous topic?",
        "what was my previous topic",
        "previous topic",
        "what did we research?"
    ]

    # Handle empty input
    if not topic:
        return {
            "answer": "Please enter a valid research topic."
        }

    # Retrieve previous research topic
    if topic in memory_questions:

        previous = state.get("previous_topic")

        if previous:
            return {
                "answer": f"Your previous research topic was {previous}."
            }

        return {
            "answer": "No previous research topic found."
        }

    # Handle greetings
    if not state["needs_research"]:

        return {
            "answer": "Hello! How can I help with your research?"
        }

    # Prepare research results
    web = state["web_result"]
    document = state["document_result"]

    answer = (
        f"Web Research:\n"
        f"{web['content']}\n"
        f"Source: {web['source']}\n\n"
        f"Document Research:\n"
        f"{document['content']}\n"
        f"Source: {document['source']}"
    )

    # Generate AI-powered research summary
    answer = generate_summary(state["topic"], answer)

    return {"answer": answer}


# 6. Create the LangGraph workflow
workflow = StateGraph(ResearchState)


# 7. Register nodes
workflow.add_node("planner", planner)
workflow.add_node("researcher", researcher)
workflow.add_node("responder", responder)


# 8. Connect nodes
workflow.add_edge(START, "planner")

workflow.add_conditional_edges(
    "planner",
    route_decision,
    {
        "researcher": "researcher",
        "responder": "responder"
    }
)

workflow.add_edge("researcher", "responder")
workflow.add_edge("responder", END)


# 9. Run the agent with persistent memory
def main():

    print("\nWelcome to ResearchAI!")
    print("Type 'exit' to close the program.\n")

    # Identify the conversation thread
    config = {
        "configurable": {
            "thread_id": "research_session_1"
        }
    }

    # Store LangGraph checkpoints in SQLite
    with SqliteSaver.from_conn_string(
        "research_memory.db"
    ) as memory:

        agent = workflow.compile(checkpointer=memory)

        # Continuous conversation
        while True:

            topic = input("\nYou: ").strip()

            if topic.lower() == "exit":

                print("ResearchAI: Goodbye!")
                break

            result = agent.invoke(
                {"topic": topic},
                config=config
            )

            print("\nResearchAI:")
            print(result["answer"])


if __name__ == "__main__":
    main()
