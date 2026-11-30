import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()


# Generate a research summary using an optional LLM
def generate_summary(topic, research_text):

    api_key = os.getenv("GOOGLE_API_KEY")
    model_name = os.getenv("GEMINI_MODEL")

    # Fallback when LLM configuration is unavailable
    if not api_key or not model_name:
        print("[LLM] Not configured. Using original research.")
        return research_text

    try:
        print("[LLM] Generating research summary...")

        llm = ChatGoogleGenerativeAI(
            model=model_name,
            google_api_key=api_key,
            temperature=0.2
        )

        prompt = f"""
        You are a professional research assistant.

        Research topic:
        {topic}

        Collected research:
        {research_text}

        Summarise the collected information clearly.

        Requirements:
        - Use only the provided research information.
        - Highlight important findings.
        - Preserve source references.
        - Do not invent information.
        - Mention missing information when necessary.
        """

        response = llm.invoke(prompt)

        return (
            f"Research Summary:\n{response.text}\n\n"
            f"Original Research and Sources:\n{research_text}"
        )

    except Exception:
        print("[LLM Error] Summary generation failed.")
        print("[LLM] Using original research.")

        return research_text