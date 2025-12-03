# llm_client.py
import os
from openai import OpenAI

# Load API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

DEFAULT_MODEL = "gpt-4.1-mini"  # or "gpt-4o-mini" / "gpt-4o" if available


def ask_llm(prompt: str) -> str:
    """
    Simple, safe wrapper around OpenAI Chat Completions API.
    Returns plain text, and never crashes the server.
    """
    if not api_key:
        return "LLM_ERROR: OPENAI_API_KEY is not set."

    try:
        response = client.chat.completions.create(
            model=DEFAULT_MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ],
        )

        # Get the assistant's reply text
        return response.choices[0].message.content

    except Exception as e:
        # Print error on server and return a readable message instead of crashing
        print("LLM ERROR:", repr(e))
        return f"LLM_ERROR: {e}"
