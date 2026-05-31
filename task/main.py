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
async def post_ask(ask: AskInput):
    logger.info("Received /ask request: items=%s, diet=%s", input.items, input.diet)
    output = manager_agent.ManagerAgent().run(ask)
    logger.info("/ask response: %s", output["suggestions"])
    return output

@app.post("/inventory")
async def post_inventory(input: InventoryInput):
    logger.info("Received /inventory request: ingredientes=%s", input.items)
    output = inventory_agent.InventoryAgent().run(input)
    logger.info("/inventory response: %s", output.usable_items)
    return output

@app.post("/diet")
async def post_diet(input: DietInput):
    logger.info("Received /diet request: ingredientes=%s, diet=%s", input.items, input.diet)
    output = diet_agent.DietAgent().run(input)
    logger.info("/diet response: %s", output.suggested_recipe_ideas)
    return output

@app.post("/plan")
async def post_plan(input: PlanInput):
    logger.info("Received /plan request: recipe=%s", input.base_recipe)
    output = planner_agent.PlannerAgent().run(input)
    logger.info("/plan response: ingredientes=%s, steps=%s", output.ingredients, output.steps)
    return output

@app.post("/recommend")
async def post_recommend(request: RecommendInput):
    logger.info("Received /recommended request: items=%s, diet=%s, count=%s", request.items, request.diet, request.items)
    recipes: List[RecipeResponse] = []
    suggestions = manager_agent.ManagerAgent().run(AskInput(items=request.items, diet=request.diet))["suggestions"]
    for suggestion in suggestions[:request.recipe_count]:
        recipes.append(planner_agent.PlannerAgent().run(PlanInput(base_recipe=suggestion)))
    logger.info("/recommend response: first recipe: %s, last recipe:%s, for a total of %s recipes", recipes[0].ingredients, recipes[-1].ingredients, len(recipes))
    return {"recipes": recipes}
