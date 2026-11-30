
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from tools import web_search, document_retrieval


# 1. Define the agent state
class ResearchState(TypedDict):
    topic: str
    web_result: dict
    document_result: dict
    answer: str


# 2. Planner node
def planner(state: ResearchState):

    print("Planner: Understanding the topic...")

    topic = state["topic"].strip()

    print(f"Research topic: {topic}")

    return {"topic": topic}


# 3. Researcher node
def researcher(state: ResearchState):

    print("Researcher: Collecting information...")

    topic = state["topic"]

    # Call both research tools
    web_result = web_search(topic)
    document_result = document_retrieval(topic)

    return {
        "web_result": web_result,
        "document_result": document_result
    }


# 4. Responder node
def responder(state: ResearchState):

    print("Responder: Preparing the answer...")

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


# 5. Create the LangGraph workflow
workflow = StateGraph(ResearchState)


# 6. Register the nodes
workflow.add_node("planner", planner)
workflow.add_node("researcher", researcher)
workflow.add_node("responder", responder)


# 7. Connect the nodes
workflow.add_edge(START, "planner")
workflow.add_edge("planner", "researcher")
workflow.add_edge("researcher", "responder")
workflow.add_edge("responder", END)


# 8. Compile the graph
agent = workflow.compile()


# 9. Run the research assistant
if __name__ == "__main__":

    topic = input("Enter your research topic: ")

    result = agent.invoke({
        "topic": topic,
        "web_result": {},
        "document_result": {},
        "answer": ""
    })

    print("\nFinal Answer:")
    print(result["answer"])
