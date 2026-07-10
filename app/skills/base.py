from abc import ABC, abstractmethod


class BaseSkill(ABC):

    @abstractmethod
    async def execute(self, intent: dict):
        pass