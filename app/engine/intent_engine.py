"""
Central AI pipeline.

Everything eventually flows through this engine.

Audio
    ↓
Whisper
    ↓
Context Builder
    ↓
LLM
    ↓
Conversation Manager
    ↓
Intent Router
"""

from app.context import build_context
from app.conversation import ConversationManager
from app.conversation import ConversationSession
from app.llm.qwen_client import QwenClient
from app.actions.intent_router import handle_intent
from app.brain import ReceptionistBrain, Workflow
from app.nlp import EntityExtractor

class IntentEngine:

    def __init__(self):

        self.llm = QwenClient()
        self.manager = ConversationManager()
        self.session = ConversationSession()
        self.brain = ReceptionistBrain()
        
        self.entities = EntityExtractor()
        
        
    async def process_text(self, transcript: str):

        # -----------------------------
        # Build deterministic context
        # -----------------------------
        context = build_context(transcript)
        
        entities = self.entities.extract(
            context["clean_transcript"]
        )

        if entities["greeting"]:

            return {
                "status": "completed",
                "response": "Good day! How may I assist you today?",
                "intent": {
                    "intent": "greeting"
                }
            }

        # --------------------------------------------------
        # Fast-path continuation (No LLM)
        # --------------------------------------------------

        if self.brain.is_booking():

            waiting = self.session.get_waiting()

            if waiting:

                value = context.get(waiting)

                if value:

                    intent = self.session.get().copy()
                    
                    
                    intent[waiting] = value

                    self.session.update(
                        {
                            waiting: value
                        }
                    )

                    self.session.clear_waiting()

                    missing = self.session.missing_fields()

                    if missing:

                        field = missing[0]

                        self.session.set_waiting(field)

                        questions = {

                            "doctor":
                            "Which doctor would you like to see?",

                            "date":
                            "Which day would you like to come?",

                            "time":
                            "What time would you prefer?",

                        }

                        question = questions.get(
                            field,
                            "Could you please provide more information?"
                        )

                        return {
                            "status": "needs_information",
                            "question": question,
                            "intent": intent,
                        }
                    
                    self.brain.reset()

                    skill = self.brain.choose_skill(intent)

                    response = await skill.execute(intent)

                    return {

                        "status":
                        "completed",

                        "response":
                        response,

                        "intent":
                        intent,

                    }


        # -----------------------------
        # Conversation Memory
        # -----------------------------

        self.session.add_turn(
            "user",
            context["clean_transcript"],
        )

        waiting_for = self.session.get_waiting()

        if waiting_for:

            intent = self.session.get().copy()

            value = context.get(waiting_for)

            if value:

                intent[waiting_for] = value

                self.session.update(
                    {
                        waiting_for: value,
                    }
                )

                self.session.clear_waiting()

            else:

                llm_result = await self.llm.extract_intent(
                    context["clean_transcript"]
                )

                value = llm_result.get(waiting_for)

                if value:

                    intent[waiting_for] = value

                    self.session.update(
                        {
                            waiting_for: value,
                        }
                    )

                    self.session.clear_waiting()

        else:

            intent = await self.llm.extract_intent(
                context["clean_transcript"]
            )

            self.session.update(intent)

            intent = self.session.get()


        # -----------------------------
        # Fill missing fields using
        # deterministic parsers
        # -----------------------------
        doctor = (
            context.get("doctor")
            or entities.get("doctor")
        )

        if doctor:

            intent["doctor"] = doctor

        if context["phone"]:
            intent["phone"] = context["phone"]

        if context["date"]:
            intent["date"] = context["date"]

        if context["time"]:
            intent["time"] = context["time"]

        # -----------------------------
        # Update conversation state
        # -----------------------------
        self.manager.update(intent)

        # -----------------------------
        # Update active workflow
        # -----------------------------

        if intent.get("intent") == "book_appointment":

            self.brain.set_workflow(
                Workflow.BOOKING
            )
            
        # -----------------------------
        # Missing information?
        # -----------------------------
        missing = self.session.missing_fields()

        if missing:

            field = missing[0]

            self.session.set_waiting(field)

            questions = {
                "doctor": "Which doctor would you like to see?",
                "date": "Which day would you like to come?",
                "time": "What time would you prefer?",
            }

            return {
                "status": "needs_information",
                "question": questions[field],
                "intent": intent,
            }
            
        # -----------------------------
        # Execute booking/query/etc
        # -----------------------------
        
        self.session.clear_waiting()
        
        skill = self.brain.choose_skill(intent)

        response = await skill.execute(intent)

        return {
            "status": "completed",
            "response": response,
            "intent": intent,
        }