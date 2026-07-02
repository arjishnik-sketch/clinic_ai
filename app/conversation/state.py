from dataclasses import dataclass


@dataclass
class ConversationState:

    patient_name: str | None = None
    phone: str | None = None
    doctor: str | None = None
    date: str | None = None
    time: str | None = None

    intent: str | None = None

    def is_booking_complete(self):

        return all([
            self.patient_name,
            self.doctor,
            self.date,
            self.time,
        ])