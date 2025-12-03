# personality_engine.py
from llm_client import ask_llm

PERSONALITY_STYLES = {
    "calm_mentor": "Speak calmly, clearly, and encouragingly. No slang.",
    "witty_friend": "Use friendly humor, casual tone, and playful energy.",
    "therapist": "Use empathetic, reflective, emotionally warm language.",
    "strict_professor": "Be direct, academic, concise, logical, no jokes."
}

PERSONALITY_PROMPT = """
Rewrite the assistant's answer using the personality style.

Personality description:
{style}

User message:
{user}

Base answer:
{answer}

Rewrite the base answer in that personality style without changing its meaning.
"""


def apply_personality(style: str, user_message: str, base_answer: str) -> str:
    if style not in PERSONALITY_STYLES:
        style = "calm_mentor"

    prompt = PERSONALITY_PROMPT.format(
        style=PERSONALITY_STYLES[style],
        user=user_message,
        answer=base_answer
    )

    return ask_llm(prompt)
