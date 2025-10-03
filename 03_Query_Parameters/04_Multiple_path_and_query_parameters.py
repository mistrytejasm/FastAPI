# https://fastapi.tiangolo.com/tutorial/query-params/#query-parameter-type-conversion

# Multiple path and query parameters¶
# You can declare multiple path parameters and query parameters at the same time, FastAPI knows which is which.

# And you don't have to declare them in any specific order.

# They will be detected by name:

from fastapi import FastAPI

app = FastAPI()

@app.get('/users/{user_id}/items/{item_id}') 
async def read_user_item(user_id: str, item_id: str, q: str | None=None, short: bool=False):
  
  item = {"item_id":item_id,
          "Owner_id": user_id}
  
  if q:
    item.update({"q":q})

  if not short:
    item.update(
      {"description": "This is Amazing Item That has long descripton."}
    )
  return item


# Pass sort=true to hide the description.

