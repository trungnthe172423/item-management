from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Item
from app.schemas import ItemCreate, ItemOut
from app.auth import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ItemOut)
def create_item(item: ItemCreate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    db_item = Item(name=item.name, owner_id=item.owner_id)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/by-query")
def read_item_by_query(id: int = Query(...), current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    # 📝 BOLA: insecure direct reference via query parameter
    return item

@router.get("/{item_id}", response_model=ItemOut)
def read_item(item_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    # 📝 BOLA: missing owner enforcement on path param
    return item


@router.put("/{item_id}", response_model=ItemOut)
def update_item(item_id: int, name: str, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    # 📝 BOLA: no check that item.owner_id == current_user.id
    item.name = name
    db.commit()
    db.refresh(item)
    return item

@router.put("/transfer/{item_id}")
def transfer_item(item_id: int, new_owner: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    # 📝 BOLA: still vulnerable - allow horizontal escalation by transferring without permission
    # This endpoint intentionally keeps the BOLA vulnerability for educational purposes
    old_owner_id = item.owner_id
    item.owner_id = new_owner
    db.commit()
    db.refresh(item)
    return {
        "message": f"Item {item_id} transferred from owner {old_owner_id} to owner {new_owner}",
        "item": item
    }