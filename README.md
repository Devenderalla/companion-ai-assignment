# Companion AI Assignment  
### Memory Extraction Module + Personality Engine  
**Built with FastAPI, Python, and modular system design**

---

## 📌 Overview  
This project implements a **Companion AI backend** that:

1. Extracts long-term user memory from a set of chat messages  
2. Applies different **personality styles** to AI responses  
3. Shows **before & after** personality transformation  
4. Uses structured output + reasoning-based prompts  
5. Is deployed & accessible through REST APIs (`/chat` and `/extract-memory`)  
6. Demonstrates modular AI system design (core requirement)

This project matches the assignment given in the prompt.

---

## 🧠 **1. Memory Extraction Module**

### ✔️ Goal  
Given 30 (or fewer) chat messages from a user, identify:

- **User Preferences**  
- **User Emotional Patterns**  
- **Facts Worth Remembering**

### ✔️ Endpoint  
`POST /extract-memory`

### ✔️ Example Request
```json
{
  "messages": [
    "I prefer short explanations.",
    "I'm preparing for AI interviews.",
    "I get stressed when answers are too long.",
    "I like friendly tone."
  ]
}
