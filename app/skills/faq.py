from app.skills.base import BaseSkill


class FAQSkill(BaseSkill):

    async def execute(self, intent: dict):

        return (
            "I'll answer that shortly.",
            intent,
        )