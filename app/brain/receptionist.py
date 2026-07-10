from app.brain.workflow import Workflow
from app.brain.skill_router import SkillRouter


class ReceptionistBrain:

    def __init__(self):

        self.workflow = Workflow.IDLE

        self.router = SkillRouter()

    def set_workflow(
        self,
        workflow: Workflow,
    ):

        self.workflow = workflow

    def get_workflow(self):

        return self.workflow

    def reset(self):

        self.workflow = Workflow.IDLE

    def is_booking(self):

        return self.workflow == Workflow.BOOKING

    def choose_skill(
        self,
        intent: dict,
    ):

        return self.router.get_skill(intent)