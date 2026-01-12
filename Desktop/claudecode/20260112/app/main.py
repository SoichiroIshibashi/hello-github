"""
FastAPIメインアプリケーション
"""
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from app.routers import backtest

# FastAPIアプリケーション作成
app = FastAPI(
    title="日本株バックテストシステム",
    description="Yahoo Financeから日本株データを取得し、テクニカル指標ベースのバックテストを実行",
    version="1.0.0"
)

# CORS設定
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 静的ファイル
app.mount("/static", StaticFiles(directory="static"), name="static")

# ルーター登録
app.include_router(backtest.router, tags=["backtest"])


@app.get("/health")
async def health_check():
    """ヘルスチェックエンドポイント"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
