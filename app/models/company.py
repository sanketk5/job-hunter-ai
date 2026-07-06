from sqlalchemy import Column, Integer, String
from app.database.database import Base


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    careers_url = Column(String)

    website = Column(String)

    last_checked = Column(String)
