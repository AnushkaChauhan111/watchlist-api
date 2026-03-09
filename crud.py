from sqlalchemy.orm import Session
import models
import schemas


def create_item(db: Session, item: schemas.ItemRequest):
    new_item = models.User(**item.model_dump())
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item


def get_items(db: Session):
    return db.query(models.User).all()


def get_item(db: Session, item_id: int):
    return db.query(models.User).filter(models.User.id == item_id).first()


def update_item(db: Session, item_id: int, item: schemas.UserUpdate):
    db_item = db.query(models.User).filter(models.User.id == item_id).first()

    if db_item is None:
        return None

    if item.title is not None:
        db_item.title = item.title

    if item.url is not None:
        db_item.url = item.url

    db.commit()
    db.refresh(db_item)
    return db_item


def delete_item(db: Session, item_id: int):
    db_item = db.query(models.User).filter(models.User.id == item_id).first()

    if db_item is None:
        return None

    db.delete(db_item)
    db.commit()
    return db_item