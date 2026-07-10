from app.skills import (
    BookingSkill,
    QuerySkill,
    FAQSkill,
)


class SkillRouter:

    def __init__(self):

        self.skills = {
            "book_appointment": BookingSkill(),
            "query": QuerySkill(),
            "faq": FAQSkill(),
        }

    def get_skill(self, intent: dict):

        intent_name = intent.get("intent", "faq")

        return self.skills.get(
            intent_name,
            FAQSkill(),
        )