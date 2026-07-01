"""
Qwen LLM client via Ollama's HTTP API — no heavy ML dependencies.
Ollama must be running locally: https://ollama.com

Usage:
    from app.llm.qwen_client import QwenClient
    client = QwenClient()
    text   = await client.chat("Book an appointment for Ravi at 10am Monday")
    intent = await client.extract_intent(transcript_text)
"""
import json
import httpx
from loguru import logger
from app.config import settings


class QwenClient:
    def __init__(self):
        self._base  = settings.ollama_host
        self._model = settings.qwen_model
        logger.info(f"LLM client ready — model: {self._model} @ {self._base}")

    async def chat(self, user_message: str, system: str | None = None) -> str:
        """
        Send a single-turn message to Qwen and return the response text.
        """
        system_prompt = system or settings.llm_system_prompt
        payload = {
            "model": self._model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_message},
            ],
            "options": {
                "temperature": settings.llm_temperature,
                "num_predict": settings.llm_max_tokens,
            },
            "stream": False,
            "keep_alive": "30m",
        }

        timeout = httpx.Timeout(
            connect=10,
            read=300,
            write=30,
            pool=30,
        )

        async with httpx.AsyncClient(timeout=timeout) as client:
            logger.info("Sending request to Ollama...")

            try:
                response = await client.post(
                    f"{self._base}/api/chat",
                    json=payload,
                )
            
                response.raise_for_status()
                
                logger.info("Received response from Ollama.")

            except Exception as e:
                logger.exception(f"Ollama request failed: {e}")
                raise
        content = response.json()["message"]["content"]
        
        logger.debug(f"LLM raw response: {content[:200]}")
        
        return content

    async def extract_intent(self, transcript: str) -> dict:
        """
        Ask Qwen to parse a clinic voice transcript into structured JSON.

        Returns a dict with keys:
          intent       : "book_appointment" | "cancel" | "query" | "unknown"
          patient_name : str | null
          date         : "YYYY-MM-DD" | null
          time         : "HH:MM" | null
          doctor       : str | null
          notes        : str | null
        """
##
        
        system = (
            "You are a medical receptionist.\n"
            "\n"
            "Return ONLY valid JSON.\n"
            "No markdown.\n"
            "No explanations.\n"
            "\n"
            "Extract these fields:\n"
            "intent,\n"
            "patient_name,\n"
            "phone,\n"
            "doctor,\n"
            "date,\n"
            "time,\n"
            "question,\n"
            "notes\n"
            "\n"
            "intent must be one of:\n"
            "book_appointment\n"
            "cancel\n"
            "query\n"
            "reschedule\n"
            "faq\n"
            "unknown\n"
            "\n"
            "Missing values must be null.\n"
            "Today's date is {{today}}.\n"
            "\n"
            "Convert relative dates like:\n"
            "- today\n"
            "- tomorrow\n"
            "- next Monday\n"
            "\n"
            "into YYYY-MM-DD.\n"
            "\n"
            "Convert times into 24-hour HH:MM format.\n"
            "\n"
            "Output JSON only."
        )

##
        
        raw = await self.chat(user_message=transcript, system=system)

        # Strip accidental markdown code fences
        raw = raw.strip().strip("```json").strip("```").strip()

        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            logger.warning(f"LLM returned non-JSON: {raw[:200]}")
            return {"intent": "unknown", "raw": raw}
