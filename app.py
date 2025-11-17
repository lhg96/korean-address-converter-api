"""
Korean Address Search API
주소 검색 API 서비스

주요 기능:
1. 한국 주소 검색 
2. 영문 주소 검색
"""

import logging
import uvicorn
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates

# API imports
from config.settings import settings
from api import address_search, english_address

# 로깅 설정
logging.basicConfig(level=settings.LOG_LEVEL)
logger = logging.getLogger(__name__)

# Templates 설정
templates = Jinja2Templates(directory="templates")

# FastAPI 애플리케이션 생성 
app = FastAPI(
    title="주소 검색 API",
    description="한국 주소 검색 서비스",
    version="1.0.0"
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API 라우터 등록
app.include_router(address_search.router, prefix="/api")
app.include_router(english_address.router, prefix="/api")


@app.get("/")
async def home(request: Request):
    """메인 웹 페이지"""
    return templates.TemplateResponse(
        "index.html", 
        {"request": request, "title": "주소 검색 서비스"}
    )


if __name__ == "__main__":
    logger.info("🚀 주소 검색 API 서버 시작")
    logger.info(f"🔗 웹 인터페이스: http://localhost:{settings.PORT}")
    logger.info(f"📚 API 문서: http://localhost:{settings.PORT}/docs")
    
    uvicorn.run(
        "app:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True
    )
