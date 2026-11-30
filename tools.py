
# Tool 1: Simulated web search
def web_search(topic):

    print("[Tool 1] Searching web data...")

    if "simulate error" in topic.lower():
        raise ConnectionError("Simulated network failure")

    if "artificial intelligence" in topic.lower():

        return {
            "content": "Artificial intelligence enables machines to perform tasks that normally require human intelligence.",
            "source": "https://www.ibm.com/think/topics/artificial-intelligence"
        }

    return {
        "content": "No matching web information found.",
        "source": "Unavailable"
    }


# Tool 2: Document retrieval
def document_retrieval(topic):

    print("[Tool 2] Retrieving documents...")

    if "artificial intelligence" in topic.lower():

        return {
            "content": "AI is used in automation, healthcare, manufacturing and business decision-making.",
            "source": "Local sample research collection"
        }

    return {
        "content": "No matching document found.",
        "source": "Unavailable"
    }
