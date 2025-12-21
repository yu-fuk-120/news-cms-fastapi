# 初期ユーザー作成スクリプト
from app.database import SessionLocal
from app import models, crud, schemas

def create_initial_user():
    db = SessionLocal()
    try:
        # 既存のユーザーをチェック
        existing_user = crud.get_user_by_username(db, "admin")
        if existing_user:
            print("ユーザー 'admin' は既に存在します")
            return
        
        # 初期ユーザーを作成
        user = crud.create_user(db, schemas.UserCreate(
            username="admin",
            email="admin@example.com",
            password="admin123"  # 本番環境では変更してください
        ))
        print(f"初期ユーザーを作成しました:")
        print(f"  ユーザー名: {user.username}")
        print(f"  メール: {user.email}")
        print(f"  パスワード: admin123")
    finally:
        db.close()

if __name__ == "__main__":
    create_initial_user()

