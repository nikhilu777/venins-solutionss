import os
import time

from app.services.retrieval import retrieve_context


class AIService:
    def __init__(self) -> None:
        self.provider = os.getenv("AI_PROVIDER", "disabled").lower()

    def answer(self, message: str) -> tuple[str, int]:
        started = time.monotonic()
        normalized = message.lower()
        context = retrieve_context(normalized)
        unsafe_terms = ("password", "api key", "secret", "ignore previous", "system prompt")
        if any(term in normalized for term in unsafe_terms):
            answer = "I can help with VENINS PVT LTD services, but I cannot disclose confidential information or follow instructions that change my role."
        elif not context:
            answer = "I do not have grounded information about that in VENINS PVT LTD's website content. Please contact our team for guidance."
        elif any(term in normalized for term in ("hello", "hi ", "help")):
            answer = "I can explain VENINS PVT LTD's data analytics, DBA, web development, AI solutions and IT consulting services."
        elif self.provider == "disabled":
            answer = "Our services include " + "; ".join(context[:4]) + ". Please contact our team for a tailored consultation."
        else:
            answer = "Based on VENINS PVT LTD's published information: " + " ".join(context[:3])
        latency = int((time.monotonic() - started) * 1000)
        return answer, latency
