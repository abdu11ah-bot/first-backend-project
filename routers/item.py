from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models.item import Item
from schemas.item import ItemCreate, ItemResponse, ItemUpdate
from routers.auth import get_current_user
from models.user import User

router = APIRouter(
    prefix="/items",
    tags=["items"]
    )

@router.post("/", response_model=ItemResponse)
def creat_item(
    item: ItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
    ):
    new_item = Item(**item.model_dump(), owner_id=current_user.id)
    
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    
    return new_item

@router.get("/", response_model=List[ItemResponse])
def get_items(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
    ):
    items = db.query(Item).filter(Item.owner_id == current_user.id).all()
    return items 

@router.patch("/{item_id}", response_model=ItemResponse)
def update_item(
    item_id: int,
    item_update: ItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
    ):
    item = db.query(Item).filter(
        Item.id == item_id,
        Item.owner_id == current_user.id
        ).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    for var, value in item_update.model_dump(exclude_unset=True).items():
        setattr(item, var, value)
        
    db.commit()
    db.refresh(item)
    return item

@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    db:Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
    ):
    item = db.query(Item).filter(
        Item.id == item_id,
        Item.owner_id == current_user.id
        ).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(item)
    db.commit()
    return {"detail": "Item deleted successfully"}


#for admin to get any user's all items
@router.get("/user/{user_id}", response_model=List[ItemResponse])
def get_user_items(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
    ):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")
    items = db.query(Item).filter(Item.owner_id == user_id).all()
    return items