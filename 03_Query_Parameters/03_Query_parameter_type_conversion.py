# Query parameter type conversion
# https://fastapi.tiangolo.com/tutorial/query-params/#optional-parameters

from fastapi import FastAPI

app = FastAPI()

@app.get("/items/{item_id}")
async def get_item(item_id: str, q: str | None=None, short: bool = False):
  item = {"item_id": item_id}

  if q:
    item.update({"q":q})
  
  if not short:
    item.update(
      {"description": "This is Amazing Item that has Long Description"}
    )
  return item



# This endpoint fetches an item by ID.
# Optionally, you can:
# -  Pass a query q to include in the response.
# - Pass sort=true to hide the description. 
# It returns a JSON object with different keys depending on the query parameters.