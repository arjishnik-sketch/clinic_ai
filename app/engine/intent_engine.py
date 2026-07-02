"""
Central AI pipeline.

Everything eventually flows through this engine.

Audio
    ↓
Whisper
    ↓
Context Builder
    ↓
LLM
    ↓
Conversation Manager
    ↓
Intent Router
"""

from app.context import build_context
from app.conversation import ConversationManager
from app.llm.qwen_client import QwenClient
from app.actions.intent_router import handle_intent


class IntentEngine:

    def __init__(self):

        self.llm = QwenClient()
        self.manager = ConversationManager()

    async def process_text(self, transcript: str):

        # -----------------------------
        # Build deterministic context
        # -----------------------------
        context = build_context(transcript)

        # -----------------------------
        # Ask the LLM for intent only
        # -----------------------------
        intent = await self.llm.extract_intent(
            context["clean_transcript"]
        )

        # -----------------------------
        # Fill missing fields using
        # deterministic parsers
        # -----------------------------
        if context["doctor"]:
            intent["doctor"] = context["doctor"]

        if context["phone"]:
            intent["phone"] = context["phone"]

        if context["date"]:
            intent["date"] = context["date"]

        if context["time"]:
            intent["time"] = context["time"]

        # -----------------------------
        # Update conversation state
        # -----------------------------
        self.manager.update(intent)

        # -----------------------------
        # Missing information?
        # -----------------------------
        question = self.manager.next_question()

        if question:
            return {
                "status": "needs_information",
                "question": question,
                "intent": intent,
            }

        # -----------------------------
        # Execute booking/query/etc
        # -----------------------------
        response = await handle_intent(intent)

        return {
            "status": "completed",
            "response": response,
            "intent": intent,
        }