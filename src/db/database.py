from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from src.core.config import setting

engine=create_engine(url=setting.DB_CONNECTION)
Base=declarative_base()
LocalSession=sessionmaker(bind=engine)

