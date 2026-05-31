import os, dotenv
from openai import OpenAI
from models import InventoryResponse, DietResponse, RecipeResponse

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

    def call_model_json(self, prompt: str, response_type: object):
        if response_type.__qualname__ == "InventoryResponse":
            text_format = InventoryResponse
        elif response_type.__qualname__ == "DietResponse":
            text_format = DietResponse
        elif response_type.__qualname__ == "RecipeResponse":
            text_format = RecipeResponse
        else:
            raise TypeError(f"Unsupported response type {type(response_type)}")

        response = self.client.responses.parse(
            model=self.model,
            input=prompt,
            text_format=text_format
        )
        return response.output_parsed


