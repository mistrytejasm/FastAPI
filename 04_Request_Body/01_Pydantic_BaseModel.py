# https://fastapi.tiangolo.com/tutorial/body/

# Import Pydantic's BaseModel

from pydantic import BaseModel
from fastapi import FastAPI

class Item(BaseModel):
  name: str
  description: str | None = None
  price: float
  tax: float | None=None

app = FastAPI()

@app.post("/items/")
async def create_iteam(item: Item):
  return item