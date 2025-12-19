from fastapi import FastAPI, Depends, Request, Form, status, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app import models, schemas, crud
from app.database import engine, get_db

# DBテーブル作成
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="News CMS")

# テンプレートと static フォルダ設定
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# ルートパス
@app.get("/")
def root():
    return RedirectResponse(url="/news", status_code=status.HTTP_302_FOUND)

# ニュース一覧
@app.get("/news")
def news_list(request: Request, db: Session = Depends(get_db)):
    news_items = crud.get_news_list(db)
    return templates.TemplateResponse("news_list.html", {
        "request": request,
        "news_items": news_items
    })

# ニュース作成フォーム
@app.get("/news/create")
def news_create_form(request: Request):
    return templates.TemplateResponse("news_form.html", {"request": request})

@app.post("/news/create")
def news_create_post(
    request: Request,
    title: str = Form(...),
    body: str = Form(...),
    db: Session = Depends(get_db)
):
    crud.create_news(db, schemas.NewsCreate(title=title, body=body))
    return RedirectResponse(url="/news", status_code=status.HTTP_303_SEE_OTHER)

# ニュース詳細表示
@app.get("/news/{news_id}")
def news_detail(request: Request, news_id: int, db: Session = Depends(get_db)):
    news = crud.get_news(db, news_id=news_id)
    if news is None:
        raise HTTPException(status_code=404, detail="News not found")
    return templates.TemplateResponse("news_detail.html", {
        "request": request,
        "news": news
    })

# ニュース更新フォーム
@app.get("/news/{news_id}/edit")
def news_edit_form(request: Request, news_id: int, db: Session = Depends(get_db)):
    news = crud.get_news(db, news_id=news_id)
    if news is None:
        raise HTTPException(status_code=404, detail="News not found")
    return templates.TemplateResponse("news_edit.html", {
        "request": request,
        "news": news
    })

# ニュース更新処理
@app.post("/news/{news_id}/edit")
def news_edit_post(
    request: Request,
    news_id: int,
    title: str = Form(...),
    body: str = Form(...),
    db: Session = Depends(get_db)
):
    news = crud.update_news(db, news_id=news_id, news=schemas.NewsUpdate(title=title, body=body))
    if news is None:
        raise HTTPException(status_code=404, detail="News not found")
    return RedirectResponse(url=f"/news/{news_id}", status_code=status.HTTP_303_SEE_OTHER)

# ニュース削除
@app.post("/news/{news_id}/delete")
def news_delete(news_id: int, db: Session = Depends(get_db)):
    news = crud.delete_news(db, news_id=news_id)
    if news is None:
        raise HTTPException(status_code=404, detail="News not found")
    return RedirectResponse(url="/news", status_code=status.HTTP_303_SEE_OTHER)
