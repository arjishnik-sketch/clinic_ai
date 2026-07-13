"""
Conversation Session

Maintains the current conversation state across
multiple turns.
"""


class ConversationSession:

    def __init__(self):

        self.reset()

    def reset(self):

        self.intent = {}

        self.waiting_for = None

        self.turns = []

    ###########################################################
    # Conversation History
    ###########################################################

    def add_turn(
        self,
        speaker: str,
        message: str,
    ):

        self.turns.append(
            {
                "speaker": speaker,
                "message": message,
            }
        )

        if len(self.turns) > 20:
            self.turns.pop(0)

    ###########################################################
    # Intent
    ###########################################################

    def update(self, new_data: dict):

        for key, value in new_data.items():

            if value not in (None, "", "unknown"):

                self.intent[key] = value

    def get(self):

        return self.intent

    ###########################################################
    # Missing Information
    ###########################################################

    def missing_fields(self):

        required = []

        if self.intent.get("intent") == "book_appointment":

            required = [
                "doctor",
                "date",
                "time",
            ]
        missing = []

        for field in required:

            if not self.intent.get(field):

                missing.append(field)

        return missing

    ###########################################################
    # Waiting State
    ###########################################################

    def set_waiting(self, field: str):

        self.waiting_for = field

    def clear_waiting(self):

        self.waiting_for = None

    def get_waiting(self):

        return self.waiting_for