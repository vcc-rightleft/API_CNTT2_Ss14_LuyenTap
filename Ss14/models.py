from sqlalchemy import Column,Integer,String,FLOAT
from database import BASE

class Game(BASE):
    __tablename__='games'
    id = Column(Integer,primary_key=True,index=True)
    game_name = Column(String,nullable=False)
    developer = Column(String,nullable=False)
    genre = Column(String,nullable=False)
    price = Column(FLOAT,nullable=False)
    release_year = Column(Integer,nullable=False)

