from services.llm_client import LLMClient
from models import PlanInput, RecipeResponse

class PlannerAgent:
    def __init__(self):
        self.llm = LLMClient()


    def run(self, plan: PlanInput) -> RecipeResponse:
        prompt = (
            f"You are a culinary expert agent.\n"
            f"Given the name of a recipe: {plan.base_recipe}\n"
            f"You are going to provide detailed information about the given recipe: title, ingredients and preparation steps.\n"
            f"Your response will consist on a JSON object containing the following pieces of information:\n"
            f"  title: the title of recipe,\n"
            f"  ingredients: the list of the ingredients needed to prepare the recipe,\n"
            f"  steps: the ordered list of steps required to prepare the recipe. These steps will be formatted as follows:\n"
            f"          step_number: a number indicating the order of this step in the sequence\n"
            f"          instruction: the instruction to perform a given step\n"
            f"Respond only with valid JSON"
        )
        return self.llm.call_model_json(prompt, RecipeResponse)