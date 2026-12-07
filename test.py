from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,field_validator

app = FastAPI()


class Item(BaseModel):
    # text:str = None #TODO check what with taht
    text:str = ""
    is_done:bool = False

items= []

@app.get("/")
def root():
    return {"Hello":"World"}

@app.post("/items")
def create_item(item:Item):
    items.append(item)
    return items

@app.get("/items/{item_id}")
# def get_item(item_id:int)->str: TODO האם זה ולידציה החזרה????
def get_item(item_id:int)->Item:
    if item_id < len(items):
        return items[item_id]
    else:
        raise HTTPException(status_code=404,detail=f"Item {item_id} not Found")




@app.get("/items")
def get_items(limit:int=2):
    return items[0:limit]