from fastapi import FastAPI
import asyncio
from models import InventoryInput, DietInput, AskInput, PlanInput
from agents import inventory_agent, diet_agent, manager_agent, planner_agent

app = FastAPI()

@app.get("/")

async def hello():
    return {"message": "Success!"}

#asyncio.run(hello())

@app.post("/ask")
async def post_ask(ask: AskInput):
    agent = manager_agent.ManagerAgent()
    output = agent.run(ask)
    return output

@app.post("/inventory")
async def post_inventory(inventory: InventoryInput):
    agent = inventory_agent.InventoryAgent()
    output = agent.run(inventory)
    return output

@app.post("/diet")
async def post_diet(diet: DietInput):
    agent = diet_agent.DietAgent()
    output = agent.run(diet)
    return output

@app.post("/plan")
async def post_plan(plan: PlanInput):
    agent = planner_agent.PlannerAgent()
    return agent.run(plan)
