from fastapi import FastAPI
import asyncio
from models import InventoryInput, DietInput
from services.llm_client import LLMClient
from agents import inventory_agent, diet_agent

app = FastAPI()

@app.get("/")

async def hello():
    return {"message":"Success!"}

#asyncio.run(hello())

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
