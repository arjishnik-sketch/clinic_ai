import random

from app.speech.fillers import (
    BOOKING_FILLERS,
    QUERY_FILLERS,
    FAQ_FILLERS,
)


class SpeechPlanner:

    def plan(self, intent: str):

        if intent == "book_appointment":

            return random.choice(
                BOOKING_FILLERS
            )

        if intent == "query":

            return random.choice(
                QUERY_FILLERS
            )

        return random.choice(
            FAQ_FILLERS
        )