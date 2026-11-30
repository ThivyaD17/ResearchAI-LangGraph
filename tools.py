
import json
import re
from pathlib import Path


# Define the location of the research data
DATA_DIR = Path(__file__).resolve().parent / "data"


# Load information from a JSON file
def load_data(filename):

    file_path = DATA_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)



# Search and rank records using relevance scoring
def search_data(topic, records):

    normalized_topic = topic.lower().strip()

    # Remove the error simulation command
    normalized_topic = normalized_topic.replace(
        "simulate error", ""
    ).strip()

    best_record = None
    best_score = 0

    # Evaluate every research record
    for record in records:

        score = 0
        record_topic = record["topic"].lower()

        # Exact topic match
        if normalized_topic == record_topic:
            score += 100

        # Full topic appears in the user query
        elif re.search(
            r"\b" + re.escape(record_topic) + r"\b",
            normalized_topic
        ):
            score += 50

        # Calculate keyword relevance
        for keyword in record["keywords"]:

            pattern = r"\b" + re.escape(
                keyword.lower()
            ) + r"\b"

            if re.search(pattern, normalized_topic):
                score += 10 * len(keyword.split())

        # Select the highest-scoring record
        if score > best_score:
            best_score = score
            best_record = record

    # Return the most relevant research result
    if best_record is not None:

        print(
            f"[Match] {best_record['topic']} "
            f"| Relevance score: {best_score}"
        )

        return {
            "content": best_record["content"],
            "source": best_record["source"]
        }

    # Handle queries without matching information
    print("[Match] No relevant information found.")

    return {
        "content": "No matching information found.",
        "source": "Unavailable"
    }



# Tool 1: Simulated web search
def web_search(topic):

    print("[Tool 1] Searching simulated web data...")

    if "simulate error" in topic.lower():
        raise ConnectionError("Simulated network failure")

    records = load_data("web_sources.json")

    return search_data(topic, records)


# Tool 2: Local document retrieval
def document_retrieval(topic):

    print("[Tool 2] Retrieving local documents...")

    records = load_data("research_documents.json")

    return search_data(topic, records)
