from app.brain.workflow import Workflow


class ReceptionistBrain:

    def __init__(self):

        self.workflow = Workflow.IDLE

    def set_workflow(self, workflow: Workflow):

        self.workflow = workflow

    def get_workflow(self):

        return self.workflow

    def reset(self):

        self.workflow = Workflow.IDLE

    def is_booking(self):

        return self.workflow == Workflow.BOOKING