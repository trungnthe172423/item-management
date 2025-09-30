from app.database import SessionLocal, engine
from app.models import Base, User, Item
from faker import Faker

# Recreate tables
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

fake = Faker()

if __name__ == "__main__":
    db = SessionLocal()
    # Create sample users
    users = [User(username=f"user{i}", password="pass") for i in range(1, 6)]
    db.add_all(users)
    db.commit()
    # Create items owned by users
    for i in range(1, 11):
        owner_id = fake.random_int(min=1, max=5)
        item = Item(name=fake.word(), owner_id=owner_id)
        db.add(item)
    db.commit()
    db.close()