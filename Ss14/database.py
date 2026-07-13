from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import DeclarativeBase,sessionmaker

DATABASE_URL='mysql+pymysql://root:123456@localhost/game_store_db'
Engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=Engine
)
class BASE(DeclarativeBase):
    pass
