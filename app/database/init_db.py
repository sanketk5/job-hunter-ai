from app.database.database import Base
from app.database.database import engine

import app.models.company

Base.metadata.create_all(bind=engine)

print("Database Created")
