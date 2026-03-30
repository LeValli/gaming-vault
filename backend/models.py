from sqlalchemy import Column, Integer, String
from .database import Base


class Game(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    platform = Column(String, index=True, nullable=False)
    year = Column(Integer, nullable=True)
    genre = Column(String, index=True, nullable=True)
    publisher = Column(String, index=True, nullable=True)
