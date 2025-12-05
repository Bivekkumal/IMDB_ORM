from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
from model import Base
from sqlalchemy_utils import (create_database,
                              database_exists)
import pymysql


load_dotenv()

class SessionMaker:
    def get_engine(self):
        user = os.getenv("MYSQL_USER")
        password = os.getenv("MYSQL_PASSWORD")
        host = os.getenv("MYSQL_HOST")
        port = os.getenv("MYSQL_PORT")
        database = os.getenv("MYSQL_DATABASE")

        conn_str = \
            f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"
        if not database_exists(conn_str):
            create_database(conn_str)
        _engine = create_engine(conn_str, pool_size=50, echo=True)
        Base.metadata.create_all(_engine)
        return _engine
    
    def get_session(self):
        _engine = self.get_engine()
        session = sessionmaker(bind = _engine)
        return session