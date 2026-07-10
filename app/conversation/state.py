from dataclasses import dataclass, field


@dataclass
class ConversationState:

    intent: str | None = None

    patient_name: str | None = None

    phone: str | None = None

    doctor: str | None = None

    date: str | None = None

    time: str | None = None

    notes: str | None = None

    waiting_for: str | None = None

    history: list = field(default_factory=list)

    def reset(self):

        self.intent = None
        self.patient_name = None
        self.phone = None
        self.doctor = None
        self.date = None
        self.time = None
        self.notes = None
        self.waiting_for = None
        self.history.clear()