# app/crud.py
from sqlalchemy.orm import Session
from . import models, schemas

# 一覧取得
def get_news_list(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.News).order_by(models.News.created_at.desc()).offset(skip).limit(limit).all()

# 単一取得
def get_news(db: Session, news_id: int):
    return db.query(models.News).filter(models.News.id == news_id).first()

# 作成
def create_news(db: Session, news: schemas.NewsCreate):
    db_news = models.News(title=news.title, body=news.body)
    db.add(db_news)
    db.commit()
    db.refresh(db_news)
    return db_news

# 更新
def update_news(db: Session, news_id: int, news: schemas.NewsCreate):
    db_news = db.query(models.News).filter(models.News.id == news_id).first()
    if not db_news:
        return None
    db_news.title = news.title
    db_news.body = news.body
    db.commit()
    db.refresh(db_news)
    return db_news

# 削除
def delete_news(db: Session, news_id: int):
    db_news = db.query(models.News).filter(models.News.id == news_id).first()
    if not db_news:
        return None
    db.delete(db_news)
    db.commit()
    return db_news

