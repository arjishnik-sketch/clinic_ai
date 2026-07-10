"""
Simple conversation memory.
"""


class ConversationSession:

    def __init__(self):

        self.reset()

    def reset(self):

        self.intent = {}

    def update(self, new_data: dict):

        for key, value in new_data.items():

            if value not in (None, "", "unknown"):

                self.intent[key] = value

    def get(self):

        return self.intent

    def missing_fields(self):

        required = [
            "intent",
            "doctor",
            "date",
            "time",
        ]

        missing = []

        for field in required:

            if not self.intent.get(field):

                missing.append(field)

        return missing