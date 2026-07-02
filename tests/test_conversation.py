from app.context import build_context
from app.conversation import ConversationManager


def test_context_builder():

    context = build_context(
        "Hello Doctor Patil tomorrow at 4 PM my phone number is 9876543210"
    )

    assert context["doctor"] == "Dr. Patil"
    assert context["phone"] == "9876543210"
    assert context["time"] == "16:00"
    assert context["date"] is not None


def test_conversation_manager():

    manager = ConversationManager()

    manager.update(
        {
            "intent": "book_appointment",
            "doctor": "Dr. Patil",
            "date": "2026-07-02",
        }
    )

    assert manager.ready() is False

    assert manager.next_question() == "What time would you prefer?"

    manager.update(
        {
            "time": "16:00",
            "patient_name": "Arjish",
        }
    )

    assert manager.ready() is True

    assert manager.next_question() is None