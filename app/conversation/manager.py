"""
Simple conversation manager.

Later this will support multiple simultaneous calls.
"""

from .state import ConversationState


class ConversationManager:

    def __init__(self):

        self.state = ConversationState()

    def update(self, intent: dict):

        if intent.get("patient_name"):
            self.state.patient_name = intent["patient_name"]

        if intent.get("phone"):
            self.state.phone = intent["phone"]

        if intent.get("doctor"):
            self.state.doctor = intent["doctor"]

        if intent.get("date"):
            self.state.date = intent["date"]

        if intent.get("time"):
            self.state.time = intent["time"]

        if intent.get("intent"):
            self.state.intent = intent["intent"]

    def next_question(self):

        if not self.state.doctor:
            return "Which doctor would you like to see?"

        if not self.state.date:
            return "Which date would you prefer?"

        if not self.state.time:
            return "What time would you prefer?"

        if not self.state.patient_name:
            return "May I know your name?"

        return None

    def ready(self):

        return self.state.is_booking_complete()