from sqlalchemy.orm import Session
from . import models, schemas


def get_game(db: Session, game_id: int):
    return db.query(models.Game).filter(models.Game.id == game_id).first()


def get_games(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Game).offset(skip).limit(limit).all()


def create_game(db: Session, game: schemas.GameCreate):
    db_game = models.Game(
        name=game.name,
        platform=game.platform,
        year=game.year,
        genre=game.genre,
        publisher=game.publisher,
    )
    db.add(db_game)
    db.commit()
    db.refresh(db_game)
    return db_game


def update_game(db: Session, game_id: int, game_update: schemas.GameUpdate):
    db_game = get_game(db, game_id)
    if not db_game:
        return None
    if game_update.name is not None:
        db_game.name = game_update.name
    if game_update.platform is not None:
        db_game.platform = game_update.platform
    if game_update.year is not None:
        db_game.year = game_update.year
    if game_update.genre is not None:
        db_game.genre = game_update.genre
    if game_update.publisher is not None:
        db_game.publisher = game_update.publisher
    db.commit()
    db.refresh(db_game)
    return db_game


def delete_game(db: Session, game_id: int):
    db_game = get_game(db, game_id)
    if not db_game:
        return False
    db.delete(db_game)
    db.commit()
    return True
