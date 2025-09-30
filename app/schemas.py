from pydantic import BaseModel

class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    id: int
    class Config:
        orm_mode = True

class ItemBase(BaseModel):
    name: str

class ItemCreate(ItemBase):
    owner_id: int  # 📝 BOLA: using body-based ID without verifying ownership

class ItemOut(ItemBase):
    id: int
    owner_id: int
    class Config:
        orm_mode = True