from services.llm_client import LLMClient
from models import DietInput, DietResponse

class DietAgent:
    def __init__(self):
        self.llm = LLMClient()

    def run(self, diet: DietInput) -> DietResponse:
        input_data = diet
        diet = input_data.diet
        items = input_data.items
        prompt = (
            f"You are a kitchen assistant. Given the JSON array of items: {items}:\n"
            f"and the name of a diet: {diet}\n"
            "Return a JSON object with:\n"
            f"  compatible_items: an array of ingredients that are non-empty and suitable for cooking (remove blank or invalid entries), and are compatible or relevant to the diet {diet} provided\n"
            f"  suggested_recipe_ideas: an array of recipe names that are compatible with the {diet} provided.\n"
            "Respond ONLY with valid JSON."
        )
        return self.llm.call_model_json(prompt, DietResponse)