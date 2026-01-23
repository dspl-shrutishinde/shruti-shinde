from fastapi import FastAPI, HTTPException
from typing import List


app = FastAPI()


db = []

@app.post("/items/", response_model=Item, status_code=201)
def create_item(item: Item):
    
    db.append(item.dict())
    return item

@app.get("/items/", response_model=List[Item])
def read_items():
   
    return db

@app.get("/items/{item_id}", response_model=Item)
def read_item(item_id: int):
   
    for item in db:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, item_update: Item):
    
    for index, item in enumerate(db):
        if item["id"] == item_id:
            db[index] = item_update.dict()
            return item_update
    raise HTTPException(status_code=404, detail="Item not found")

@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    
    for index, item in enumerate(db):
        if item["id"] == item_id:
            del db[index]
            return {"message": "Item deleted"} # Or use `Response(status_code=204)`
    raise HTTPException(status_code=404, detail="Item not found")

