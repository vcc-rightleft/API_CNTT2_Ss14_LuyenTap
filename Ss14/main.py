from fastapi import FastAPI, Depends,HTTPException
from pydantic import BaseModel
from sqlalchemy import func
from database import SessionLocal
from sqlalchemy.orm import Session
from models import Game
app = FastAPI()

class gameCrate(BaseModel):
    game_name : str
    developer : str
    genre : str
    price : float
    release_year:int

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
@app.get('/')
def get_api():
    return{
        'message' : 'Ket noi database thanh cong'
    }
@app.get('/games/sreach')
def search_game(genre_:str,db:Session = Depends(get_db)):
    game = db.query(Game).filter(Game.genre.ilike(f'%{genre_}%')).first()
    if game is None:
        raise HTTPException(
            status_code= 404,
            detail='Không tìm thấy game'
        )
    return{
        'message':'Tìm kiếm thành công',
        'data':game
    } 
@app.get('/games/filter')
def filter_game(genre_:str,db:Session = Depends(get_db)):
    game = db.query(Game).filter(Game.genre.ilike(f'%{genre_}%')).all()
    if game is None:
        raise HTTPException(
            status_code= 404,
            detail='Không tìm thấy game'
        )
    return{
        'message':'Lọc thành công',
        'data':game
    } 
@app.get('/games/sort')
def sort_game(key:str='price',order:str='desc',db:Session = Depends(get_db)):
    games = db.query(Game).all()
    if key.lower() == 'price' and order.lower() == 'desc':
        games = db.query(Game).order_by(Game.price.desc()).all()
    elif key.lower() == 'price' and order.lower() == 'asc':
        games = db.query(Game).order_by(Game.price.asc()).all()
    elif key.lower() == 'release_year' and order.lower() == 'asc':
        games = db.query(Game).order_by(Game.release_year.asc()).all()  
    elif key.lower() == 'release_year' and order.lower() == 'desc':
        games = db.query(Game).order_by(Game.release_year.desc()).all()    
    return{
        'message':'Sắp xếp thành công',
        'data':games
    }  
@app.get('/games')
def get_games(db:Session = Depends(get_db)):
    games = db.query(Game).all()
    return{
        'message':'Lấy danh sách thành công',
        'data':games
    }
@app.get('/games/{game_id}')
def get_game_detail(game_id:int,db:Session = Depends(get_db)):
    game = db.query(Game).filter(Game.id == game_id).first()
    if game is None:
        raise HTTPException(
            status_code= 404,
            detail='Không tìm thấy game'
        )
    return{
        'message':'Lấy chi tiết thành công',
        'data':game
    }   
@app.post('/games')
def add_game(game:gameCrate,db:Session = Depends(get_db)):
    new_game = Game(
        game_name = game.game_name,
        developer = game.developer,
        genre = game.genre,
        price = game.price,
        release_year = game.release_year
    )
    db.add(new_game)
    db.commit()
    db.refresh(new_game)
    return{
        'message':'Thêm thành công',
        'data':new_game
    } 
@app.put('/games/{game_id}')
def update_game(game_id:int,update_game:gameCrate,db:Session = Depends(get_db)):
    game = db.query(Game).filter(Game.id == game_id).first()
    if game is None:
        raise HTTPException(
            status_code= 404,
            detail='không tìm thấy game'
        )
    game.game_name=update_game.game_name
    game.developer=update_game.developer
    game.genre=update_game.genre
    game.price=update_game.price
    game.release_year=update_game.release_year
    db.commit()
    db.refresh(game)
    return{
        'message':'Sửa thành công',
        'data':game
    }
@app.delete('/game/{game_id}')
def delete_game(game_id:int,db:Session = Depends(get_db)):
    game = db.query(Game).filter(Game.id == game_id).first()
    if game is None:
        raise HTTPException(
            status_code= 404,
            detail='không tìm thấy game'
        )
    db.delete(game)
    db.commit()
    return{
        'message':'Xóa thành công',
        'data':game
    }
    