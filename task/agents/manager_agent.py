from agents import inventory_agent, diet_agent
from models import AskInput, DietInput

class ManagerAgent:
    def __init__(self):
        self.inventory_agent = inventory_agent.InventoryAgent()
        self.diet_agent = diet_agent.DietAgent()

    def run(self, ask: AskInput):
        inventory = self.inventory_agent.run(items=ask.items)
        diet_details = self.diet_agent.run(DietInput(items=inventory.usable_items, diet=ask.diet))

        return {
            "usable_items": inventory.usable_items,
            "diet_filtered": diet_details.compatible_items,
            "suggestions": diet_details.suggested_recipe_ideas
        }