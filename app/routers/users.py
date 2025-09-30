from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import User
from app.schemas import UserCreate, UserOut
from app.auth import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=UserOut)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = User(username=user.username, password=user.password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.get("/{id}", response_model=UserOut)
def read_user(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # 📝 BOLA: missing check that id == current_user.id
    return user

@router.delete("/{id}")
def delete_user(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # 📝 BOLA: no authorization, any user can delete any other user
    db.delete(user)
    db.commit()
    return {"detail": "Deleted"}

@router.put("/{id}", response_model=UserOut)
def update_user(id: int, updated: UserCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # 📝 BOLA: no owner check before update
    user.username = updated.username
    user.password = updated.password
    db.commit()
    db.refresh(user)
    return user

@router.get("/", response_model=UserOut)
def get_current_user_info(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # ✅ FIXED: Only return current user's information
    return current_user