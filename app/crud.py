# app/crud.py
from sqlalchemy.orm import Session
import bcrypt
from . import models, schemas

# パスワード関連
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def get_password_hash(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

# ニュース関連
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

# ユーザー関連
def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user

