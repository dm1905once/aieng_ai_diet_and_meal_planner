from fastapi import FastAPI
import asyncio
from models import InventoryInput, DietInput, AskInput, PlanInput, RecommendInput, RecipeResponse
from agents import inventory_agent, diet_agent, manager_agent, planner_agent
from typing import List

app = FastAPI()

@app.get("/")

async def hello():
    return {"message": "Success!"}

#asyncio.run(hello())

@app.post("/ask")
async def post_ask(ask: AskInput):
    output = manager_agent.ManagerAgent().run(ask)
    return output

@app.post("/inventory")
async def post_inventory(inventory: InventoryInput):
    output = inventory_agent.InventoryAgent().run(inventory)
    return output

@app.post("/diet")
async def post_diet(diet: DietInput):
    output = diet_agent.DietAgent().run(diet)
    return output

@app.post("/plan")
async def post_plan(plan: PlanInput):
    agent = planner_agent.PlannerAgent()
    return agent.run(plan)

@app.post("/recommend")
async def post_recommend(request: RecommendInput):
    recipes: List[RecipeResponse] = []
    suggestions = manager_agent.ManagerAgent().run(AskInput(items=request.items, diet=request.diet))["suggestions"]
    for suggestion in suggestions[:request.recipe_count]:
        recipes.append(planner_agent.PlannerAgent().run(PlanInput(base_recipe=suggestion)))
    return {"recipes": recipes}
