"""
애플리케이션 설정 및 환경 변수 관리
"""

import os
import logging
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv()


class Settings:
    """애플리케이션 설정 클래스"""
    
    # API 정보
    APP_NAME: str = "🏠 Address Converter API"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = """
    ## 한국 주소 다국어 변환 서비스
    
    이 API는 한국 주소를 다양한 국가 형식으로 변환하는 서비스를 제공합니다.
    
    ### 주요 기능
    - 📍 **주소 검색**: 키워드로 한국 주소 검색
    - 🌐 **다국어 변환**: 영문(미국형), 일본식, 중국식, 독일식 주소 형식 지원
    - 📊 **상세 정보**: 우편번호, 도시명, 구/군명 등 세분화된 정보 제공
    
    ### 사용 방법
    1. `/search-address` 엔드포인트로 주소를 검색합니다
    2. `/convert` 또는 `/convert-detailed` 엔드포인트로 주소를 변환합니다
    3. 웹 인터페이스는 `/` 경로에서 이용 가능합니다
    
    ### 데이터 모드
    현재 **MockData** 모드로 동작하며, 데모용 샘플 데이터를 제공합니다.
    """
    
    # 서버 설정
    HOST: str = os.getenv("HOST", "127.0.0.1")
    PORT: int = int(os.getenv("PORT", "8000"))
    DEBUG: bool = os.getenv("DEBUG", "True").lower() in ("true", "1", "yes")
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "dev")
    
    # 도로명주소 API 설정
    ADDRESS_API_URL: str = "https://business.juso.go.kr/addrlink/addrLinkApi.do"
    ADDRESS_API_KEY: str = os.getenv("ADDRESS_API_KEY", "")
    
    # 영문주소 검색 API 설정
    ENGLISH_ADDRESS_API_URL: str = "https://business.juso.go.kr/addrlink/addrEngApi.do"
    ENGLISH_ADDRESS_API_KEY: str = os.getenv("ENGLISH_ADDRESS_API_KEY", "")
    
    # 상세주소 검색 API 설정
    DETAIL_ADDRESS_API_URL: str = "https://business.juso.go.kr/addrlink/addrDetailApi.do"
    DETAIL_ADDRESS_API_KEY: str = os.getenv("DETAIL_ADDRESS_API_KEY", "")
    
    # 영문주소 검색 API 설정
    ENGLISH_ADDRESS_API_KEY: str = os.getenv("ENGLISH_ADDRESS_API_KEY", "")
    
    # 상세주소 검색 API 설정  
    DETAIL_ADDRESS_API_KEY: str = os.getenv("DETAIL_ADDRESS_API_KEY", "")
    
    # MockData 사용 여부
    USE_MOCK_DATA: bool = os.getenv("USE_MOCK_DATA", "True").lower() in ("true", "1", "yes")
    
    # AI 서비스 API 키 설정
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GOOGLE_MAPS_API_KEY: str = os.getenv("GOOGLE_MAPS_API_KEY", "")
    GOOGLE_TRANSLATE_API_KEY: str = os.getenv("GOOGLE_TRANSLATE_API_KEY", "")
    
    # 데이터베이스 설정 (향후 확장)
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./address_converter.db")
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    
    # CORS 설정
    ALLOWED_ORIGINS: list = ["*"]
    CORS_CREDENTIALS: bool = True
    CORS_METHODS: list = ["*"]
    CORS_HEADERS: list = ["*"]
    
    # 템플릿 디렉토리
    TEMPLATES_DIR: str = "templates"
    
    # 지원되는 주소 형식
    SUPPORTED_FORMATS: list = [
        "영문(미국형)",
        "일본식", 
        "중국식",
        "독일식"
    ]
    
    # 로깅 설정
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    # 연락처 정보
    CONTACT_INFO: dict = {
        "name": "Address Converter API Support",
        "url": "https://example.com/contact/",
        "email": "support@example.com",
    }
    
    # 라이선스 정보
    LICENSE_INFO: dict = {
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    }
    
    @property
    def is_development(self) -> bool:
        """개발 환경인지 확인"""
        return self.ENVIRONMENT.lower() in ("dev", "development")
    
    @property
    def is_production(self) -> bool:
        """운영 환경인지 확인"""
        return self.ENVIRONMENT.lower() in ("prod", "production")
    
    @property
    def has_openai_key(self) -> bool:
        """OpenAI API 키가 설정되었는지 확인"""
        return bool(self.OPENAI_API_KEY)
    
    @property
    def has_google_maps_key(self) -> bool:
        """Google Maps API 키가 설정되었는지 확인"""
        return bool(self.GOOGLE_MAPS_API_KEY)
    
    @property
    def has_address_api_key(self) -> bool:
        """도로명주소 API 키가 설정되었는지 확인"""
        return bool(self.ADDRESS_API_KEY)
    
    @property
    def has_english_address_api_key(self) -> bool:
        """영문주소 검색 API 키가 설정되었는지 확인"""
        return bool(self.ENGLISH_ADDRESS_API_KEY)
    
    @property
    def has_detail_address_api_key(self) -> bool:
        """상세주소 검색 API 키가 설정되었는지 확인"""
        return bool(self.DETAIL_ADDRESS_API_KEY)
    
    @property
    def has_english_address_api_key(self) -> bool:
        """영문주소 검색 API 키가 설정되었는지 확인"""
        return bool(self.ENGLISH_ADDRESS_API_KEY)
    
    @property  
    def has_detail_address_api_key(self) -> bool:
        """상세주소 검색 API 키가 설정되었는지 확인"""
        return bool(self.DETAIL_ADDRESS_API_KEY)


# 전역 설정 인스턴스
settings = Settings()

# 로깅 설정
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)