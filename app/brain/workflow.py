from enum import Enum


class Workflow(Enum):

    IDLE = "idle"

    BOOKING = "booking"

    CANCELLING = "cancelling"

    RESCHEDULING = "rescheduling"

    FAQ = "faq"

    QUERY = "query"

    HUMAN_HANDOFF = "human_handoff"

    COMPLETED = "completed"