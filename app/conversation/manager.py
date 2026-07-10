from app.conversation.state import ConversationState


class ConversationManager:

    def __init__(self):

        self.state = ConversationState()

    def remember(self, role: str, text: str):

        self.state.history.append(
            {
                "role": role,
                "text": text,
            }
        )

    def update(self, data: dict):

        for key, value in data.items():

            if hasattr(self.state, key):

                if value not in [None, "unknown", ""]:

                    setattr(
                        self.state,
                        key,
                        value,
                    )

    def reset(self):

        self.state.reset()