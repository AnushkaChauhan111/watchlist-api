from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import engine, Base, get_db

app = FastAPI()

# Create database tables
Base.metadata.create_all(bind=engine)


# ADD ITEM
@app.post("/add", response_model=schemas.ItemResponse)
def add_item(item: schemas.ItemRequest, db: Session = Depends(get_db)):
    return crud.create_item(db, item)


# VIEW ALL ITEMS
@app.get("/view", response_model=list[schemas.ItemResponse])
def view_all(db: Session = Depends(get_db)):
    return crud.get_items(db)


# VIEW ONE ITEM
@app.get("/view/{id}", response_model=schemas.ItemResponse)
def view_item(id: int, db: Session = Depends(get_db)):
    item = crud.get_item(db, id)

    if item is None:
        raise HTTPException(status_code=404, detail="id not found")

    return item


# DELETE ITEM
@app.delete("/delete/{id}")
def delete_item(id: int, db: Session = Depends(get_db)):
    item = crud.delete_item(db, id)

    if item is None:
        raise HTTPException(status_code=404, detail="id not found")

    return {"message": "Item successfully deleted"}


# UPDATE ITEM
@app.put("/update/{id}", response_model=schemas.ItemResponse)
def update_item(id: int, user: schemas.UserUpdate, db: Session = Depends(get_db)):
    item = crud.update_item(db, id, user)

    if item is None:
        raise HTTPException(status_code=404, detail="id not found")

    return item