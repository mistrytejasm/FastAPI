# Query parameter list / multiple values

# When you define a query parameter explicitly with Query you can also declare it to receive a list of values, or said in another way, to receive multiple values.

from typing import Annotated
from fastapi import FastAPI, Query

app = FastAPI()

@app.get("/items/")
async def read_items(q: Annotated[list[str] | None, Query()] = None):
  query_item = {"q":q}
  return query_item 