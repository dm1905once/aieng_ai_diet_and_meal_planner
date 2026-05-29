import os, dotenv
from openai import OpenAI

dotenv.load_dotenv()

class LLMClient:
    def __init__(self):
        self.api_key = os.getenv("LITELLM_API_KEY")
        self.api_url = os.getenv("LITELLM_BASE_URL")
        self.model = "gpt-4o-mini"
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.api_url
        )

    def call_model_json(self, prompt: str) -> Dict[str, Any]:
        response = self.client.responses.create(
            input=prompt
        )
        return response.output_text