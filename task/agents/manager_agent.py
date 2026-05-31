from agents import inventory_agent, diet_agent
from models import AskInput, DietInput


class ManagerAgent:
    def __init__(self):
        pass

def run(ask: AskInput):
    get_inventory = inventory_agent.InventoryAgent()
    inventory = get_inventory.run(items=ask.items)

    get_diet_agent = diet_agent.DietAgent()
    diet_details = get_diet_agent.run(DietInput(items=inventory.usable_items, diet=ask.diet))

    return {
        "usable_items": inventory.usable_items,
        "diet_filtered": diet_details.compatible_items,
        "suggestions": diet_details.suggested_recipe_ideas
    }