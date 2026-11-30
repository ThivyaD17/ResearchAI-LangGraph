
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from tools import web_search, document_retrieval


# 1. Define the agent state
class ResearchState(TypedDict):
    topic: str
    needs_research: bool
    web_result: dict
    document_result: dict
    answer: str


# 2. Planner node
def planner(state: ResearchState):

    print("Planner: Analysing user input...")

    topic = state["topic"].strip()

    greetings = ["hello", "hi", "hey", "good morning"]

    # Decide whether research is necessary
    if not topic or topic.lower() in greetings:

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


# 3. Conditional routing function
def route_decision(state: ResearchState):

    if state["needs_research"]:
        return "researcher"

    return "responder"


# 4. Researcher node
def researcher(state: ResearchState):

    print("Researcher: Collecting information...")

    topic = state["topic"]

    web_result = web_search(topic)
    document_result = document_retrieval(topic)

    return {
        "web_result": web_result,
        "document_result": document_result
    }


# 5. Responder node
def responder(state: ResearchState):

    print("Responder: Preparing the answer...")

    # Handle inputs that do not require research
    if not state["needs_research"]:

        if not state["topic"]:
            return {
                "answer": "Please enter a valid research topic."
            }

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

    return {"answer": answer}


# 6. Create the LangGraph workflow
workflow = StateGraph(ResearchState)


# 7. Register the nodes
workflow.add_node("planner", planner)
workflow.add_node("researcher", researcher)
workflow.add_node("responder", responder)


# 8. Connect the nodes
workflow.add_edge(START, "planner")


# 9. Add conditional edges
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


# 10. Compile the graph
agent = workflow.compile()


# 11. Run the research assistant
if __name__ == "__main__":

    topic = input("Enter your research topic: ")

    result = agent.invoke({
        "topic": topic,
        "needs_research": False,
        "web_result": {},
        "document_result": {},
        "answer": ""
    })

    print("\nFinal Answer:")
    print(result["answer"])
