from fleet.config import AI_MODEL


# =========================
# LLM CLIENT CLASS
# Sends a question to Gemini
# and returns the answer
# =========================
class LLMClient:
    def __init__(self, gemini) -> None:
        self._gemini = gemini

    # Send the prompt to the AI and return its text
    def ask(self, prompt: str) -> str:
        answer = self._gemini.interactions.create(model=AI_MODEL, input=prompt)
        return answer.output_text
