from fastapi import FastAPI
from app.database import engine, Base
from app.routers import users, items
from app.auth import router as auth_router

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Mount auth and API routers
app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(items.router, prefix="/items", tags=["items"])