from fastapi import FastAPI
import asyncio
from models import InventoryInput, DietInput, AskInput, PlanInput, RecommendInput, RecipeResponse
from agents import inventory_agent, diet_agent, manager_agent, planner_agent
from typing import List
from loggin import get_logger

logger = get_logger("app")

app = FastAPI()
@app.get("/")
async def hello():
    return {"message": "Success!"}

#asyncio.run(hello())

@app.post("/ask")
async def post_ask(user_input: AskInput):
    logger.info("Received /ask request: items=%s, diet=%s", user_input.items, user_input.diet)
    output = manager_agent.ManagerAgent().run(user_input)
    logger.info("/ask response: %s", output["suggestions"])
    return output

@app.post("/inventory")
async def post_inventory(user_input: InventoryInput):
    logger.info("Received /inventory request: ingredientes=%s", user_input.items)
    output = inventory_agent.InventoryAgent().run(user_input)
    logger.info("/inventory response: %s", output.usable_items)
    return output

@app.post("/diet")
async def post_diet(user_input: DietInput):
    logger.info("Received /diet request: ingredientes=%s, diet=%s", user_input.items, user_input.diet)
    output = diet_agent.DietAgent().run(user_input)
    logger.info("/diet response: %s", output.suggested_recipe_ideas)
    return output

@app.post("/plan")
async def post_plan(user_input: PlanInput):
    logger.info("Received /plan request: recipe=%s", user_input.base_recipe)
    output = planner_agent.PlannerAgent().run(user_input)
    logger.info("/plan response: ingredientes=%s, steps=%s", output.ingredients, output.steps)
    return output

@app.post("/recommend")
async def post_recommend(user_input: RecommendInput):
    logger.info("Received /recommend request: items=%s, diet=%s, count=%s", user_input.items, user_input.diet, user_input.recipe_count)
    recipes: List[RecipeResponse] = []
    suggestions = manager_agent.ManagerAgent().run(AskInput(items=user_input.items, diet=user_input.diet))["suggestions"]
    for suggestion in suggestions[:user_input.recipe_count]:
        recipe = planner_agent.PlannerAgent().run(PlanInput(base_recipe=suggestion))
        recipes.append(recipe)
        logger.info("/recommend response: recipe title=%s, ingredients=%s, steps=%s", recipe.title, recipe.ingredients, recipe.steps)
    return {"recipes": recipes}

#asyncio.run(post_recommend(RecommendInput(items=["egg", "flour", "sugar", "milk"],diet="vegetarian", recipe_count=2)))
