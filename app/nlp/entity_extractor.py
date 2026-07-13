from app.nlp.doctor_parser import extract_doctor
from app.nlp.greeting_detector import is_greeting


class EntityExtractor:

    def extract(
        self,
        text: str,
    ):

        return {

            "doctor": extract_doctor(text),

            "greeting": is_greeting(text),

        }