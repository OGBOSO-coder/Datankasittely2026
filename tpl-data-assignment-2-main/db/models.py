from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Example: table for JSONPlaceholder "cars"
class Cars(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, autoincrement=True)
    make = Column(String(50), nullable=False)
    model = Column(String(50), nullable=False)
    year = Column(Integer, nullable=False)
    engine_type = Column(String(50), nullable=False)
    hp = Column(Integer, nullable=False)
    fuel_type = Column(String(50), nullable=False)