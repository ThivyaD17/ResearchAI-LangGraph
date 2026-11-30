
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. Define the agent state
class ResearchState(TypedDict):
    topic: str
    research: str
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

    research = f"Research information about {state['topic']}"

    return {"research": research}


# 4. Responder node
def responder(state: ResearchState):

    print("Responder: Preparing the answer...")

    return {"answer": state["research"]}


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
        "research": "",
        "answer": ""
    })

    print("\nFinal Answer:")
    print(result["answer"])
