from app.configs.config import settings
from google import genai

from app.prompts.text_prompt import build_prompt
from app.data_ingestion.preprocess_data import encoded_tax_data

class LLMService:
    """
    LLM service using Gemini 2.5 flash with a prompt string model.
    """
    def __init__(self):
        self.client = genai.Client(api_key=settings.GOOGLE_API_KEY)

    def get_response(self, user_question: str) -> str:
        user_question = (user_question or "").strip()

        if not user_question:
            return "Please provide a valid question."
        
        prompt = build_prompt(user_question=user_question, encoded_base64_data=encoded_tax_data)

        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={
                "temperature": 0.2,
                "max_output_tokens": 2500
            }
        )

        text = getattr(response, "text", None)
        if not text:
            return "I could not generate the answer from the model."
        return text.strip()
    
llm_service = LLMService()

if __name__ == "__main__":
    answer = llm_service.get_response(user_question="what is the house number of the person who has not paid the house tax?")
    print(answer)
