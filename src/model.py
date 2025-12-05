from sqlalchemy import (Column, Integer, String, ARRAY, Float, VARCHAR)

from sqlalchemy.ext.declarative import declarative_base

from dotenv import load_dotenv

Base = declarative_base()

class IMDB(Base):
    __tablename__ = 'imdb_storage_one'
    _id = Column(Integer, primary_key = True, autoincrement = True)
    imdb_id=Column(VARCHAR(100))
    genre = Column(VARCHAR(200))
    director = Column(VARCHAR(100))
    name = Column(VARCHAR(100))
    imdb_score = Column(Float)
    popularity = Column(Float)