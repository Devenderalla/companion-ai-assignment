# memory_extractor.py
import json
from typing import List, Dict, Any
from llm_client import ask_llm

MEMORY_PROMPT = """
You are a Memory Extraction Engine for a companion AI.

Given the following user messages:

{messages}

Extract ONLY long-lasting information useful for future conversations.

Return JSON in this schema:
{
  "user_preferences": [
    { "preference": "string", "evidence": "string" }
  ],
  "emotional_patterns": [
    { "pattern": "string", "evidence": "string" }
  ],
  "facts_worth_remembering": [
    { "fact": "string", "evidence": "string" }
  ]
}

IMPORTANT:
- Focus on long-term facts and stable preferences.
- Ignore short-term states like hunger, tiredness, or momentary events.
- Return VALID JSON ONLY.
"""


def extract_memory(messages: List[str]) -> Dict[str, Any]:
    user_text = "\n".join(f"- {m}" for m in messages)

    prompt = MEMORY_PROMPT.format(messages=user_text)
    output = ask_llm(prompt)

    try:
        return json.loads(output)
    except:
        return {
            "error": "Invalid JSON returned by LLM",
            "raw_output": output
        }
