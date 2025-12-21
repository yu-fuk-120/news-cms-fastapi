from fastapi import FastAPI, Depends, Request, Form, status, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from datetime import datetime
import pytz
from starlette.middleware.sessions import SessionMiddleware
from app import models, schemas, crud
from app.database import engine, get_db
from app.auth import get_current_user

# DBテーブル作成
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="News CMS")

# セッション管理ミドルウェア
app.add_middleware(SessionMiddleware, secret_key="your-secret-key-change-in-production")

# テンプレートと static フォルダ設定
templates = Jinja2Templates(directory="templates")

# 日本時間（JST）に変換するカスタムフィルター
def to_jst(dt):
    """日時を日本時間（JST）に変換"""
    if dt is None:
        return None
    if dt.tzinfo is None:
        # タイムゾーン情報がない場合は、UTCとして扱う
        dt = pytz.UTC.localize(dt)
    jst = pytz.timezone('Asia/Tokyo')
    return dt.astimezone(jst)

templates.env.filters['to_jst'] = to_jst
app.mount("/static", StaticFiles(directory="static"), name="static")

# ルートパス
@app.get("/")
def root():
    return RedirectResponse(url="/news", status_code=status.HTTP_302_FOUND)

# ニュース一覧
@app.get("/news")
def news_list(request: Request, db: Session = Depends(get_db)):
    news_items = crud.get_news_list(db)
    user_id = request.session.get("user_id")
    current_user = None
    if user_id:
        current_user = db.query(models.User).filter(models.User.id == user_id).first()
    return templates.TemplateResponse("news_list.html", {
        "request": request,
        "news_items": news_items,
        "current_user": current_user
    })

# ログイン
@app.get("/login")
def login_form(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = crud.authenticate_user(db, username, password)
    if not user:
        return templates.TemplateResponse("login.html", {
            "request": request,
            "error": "ユーザー名またはパスワードが正しくありません"
        }, status_code=status.HTTP_401_UNAUTHORIZED)
    request.session["user_id"] = user.id
    return RedirectResponse(url="/news", status_code=status.HTTP_303_SEE_OTHER)

# ログアウト
@app.post("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/news", status_code=status.HTTP_303_SEE_OTHER)

# ニュース作成フォーム（ログイン必須）
@app.get("/news/create")
def news_create_form(request: Request, current_user: models.User = Depends(get_current_user)):
    return templates.TemplateResponse("news_form.html", {"request": request})

@app.post("/news/create")
def news_create_post(
    request: Request,
    title: str = Form(...),
    body: str = Form(...),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    crud.create_news(db, schemas.NewsCreate(title=title, body=body))
    return RedirectResponse(url="/news", status_code=status.HTTP_303_SEE_OTHER)

# ニュース詳細表示
@app.get("/news/{news_id}")
def news_detail(request: Request, news_id: int, db: Session = Depends(get_db)):
    news = crud.get_news(db, news_id=news_id)
    if news is None:
        raise HTTPException(status_code=404, detail="News not found")
    user_id = request.session.get("user_id")
    current_user = None
    if user_id:
        current_user = db.query(models.User).filter(models.User.id == user_id).first()
    return templates.TemplateResponse("news_detail.html", {
        "request": request,
        "news": news,
        "current_user": current_user
    })

# ニュース更新フォーム（ログイン必須）
@app.get("/news/{news_id}/edit")
def news_edit_form(
    request: Request,
    news_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    news = crud.get_news(db, news_id=news_id)
    if news is None:
        raise HTTPException(status_code=404, detail="News not found")
    return templates.TemplateResponse("news_edit.html", {
        "request": request,
        "news": news
    })

# ニュース更新処理（ログイン必須）
@app.post("/news/{news_id}/edit")
def news_edit_post(
    request: Request,
    news_id: int,
    title: str = Form(...),
    body: str = Form(...),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    news = crud.update_news(db, news_id=news_id, news=schemas.NewsUpdate(title=title, body=body))
    if news is None:
        raise HTTPException(status_code=404, detail="News not found")
    return RedirectResponse(url=f"/news/{news_id}", status_code=status.HTTP_303_SEE_OTHER)

# ニュース削除（ログイン必須）
@app.post("/news/{news_id}/delete")
def news_delete(
    news_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    news = crud.delete_news(db, news_id=news_id)
    if news is None:
        raise HTTPException(status_code=404, detail="News not found")
    return RedirectResponse(url="/news", status_code=status.HTTP_303_SEE_OTHER)
