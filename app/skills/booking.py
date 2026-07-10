from app.skills.base import BaseSkill
from app.actions.intent_router import handle_intent


class BookingSkill(BaseSkill):

    async def execute(self, intent: dict):

        return await handle_intent(intent)