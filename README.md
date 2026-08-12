# 🏠 Korean Address Search & Converter API

![Python](https://img.shields.io/badge/python-3.11+-blue.svg?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-005571?style=flat&logo=fastapi&logoColor=white)
![Uvicorn](https://img.shields.io/badge/Uvicorn-0.24-499848?style=flat&logo=uvicorn&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-563D7C?style=flat&logo=bootstrap&logoColor=white)
![aiohttp](https://img.shields.io/badge/aiohttp-3.9-2C5BB4?style=flat&logo=python&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

> **🇰🇷 프로젝트 개요** — 한국 정부 공식 도로명주소 API(주소링크)와 영문주소 API를 활용해 키워드 기반의 한국 주소·영문 주소 검색을 제공하는 FastAPI 기반 웹 서비스입니다. API 키 없이 바로 실행 가능한 **Mock 모드**와 실제 정부 API를 연동하는 **Live 모드**를 지원하며, Bootstrap 5 기반 반응형 웹 UI와 자동 생성 API 문서(Swagger UI)를 제공합니다.

## 📱 Screenshots

### Web Interface
![주소 검색 화면](screenshots/searchAddress.png)
*Korean Address Search Interface - Real-time search results with postal code information*

![영문 주소 검색 화면](screenshots/searchEnglishAddress.png)
*English Address Search Interface - Search Korean addresses with English keywords*

### API Documentation
![RESTful API 문서](screenshots/restfulAPIDoc.png)
*Auto-generated API Documentation via Swagger UI - Interactive testing available*

## 🌟 주요 기능 (Key Features)

### 📍 주소 검색
- **한국 주소 검색**: 정부 도로명주소 API 기반 키워드 검색 (도로명/구·군/동/건물명)
- **영문 주소 검색**: 정부 영문주소 API 기반 영문 키워드 검색
- **우편번호·지역 정보**: 검색 결과에 우편번호(zipcode)와 시·도/구 단위 지역 정보 포함
- **실시간 검색**: 최신 주소 데이터 기준 결과 반환

### 🎯 검색 가능한 키워드 예시
- 도로명: `테헤란로`, `강남대로`
- 구/군: `강남구`, `종로구`, `해운대구`
- 동: `역삼동`, `청담동`, `신사동`
- 건물명: `코엑스`, `롯데월드타워`

### 🎛️ Mock / Live 이중 모드
- `USE_MOCK_DATA=true` (기본값): API 키 없이 샘플 데이터로 즉시 동작 (개발/데모용)
- `USE_MOCK_DATA=false`: 정부 API 키를 `.env`에 설정하고 실제 주소 검색 수행

### 🌐 웹 인터페이스
- Bootstrap 5 기반 모던 디자인, 반응형 레이아웃 (모바일 지원)
- 한국어/영문 검색 지원, Enter 키 검색, 실시간 결과 표시, 로딩 스피너

## 🛠️ 기술 스택 (Tech Stack)

| 계층 | 기술 | 용도 |
|------|------|------|
| **Backend** | ![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi&logoColor=white) · Pydantic · Uvicorn | REST API 서버, 데이터 검증, ASGI 서버 |
| **HTTP Client** | aiohttp · requests | 비동기 정부 API 호출 |
| **Frontend** | Bootstrap 5 · Font Awesome · JavaScript ES6+ | 웹 UI (Jinja2 템플릿) |
| **환경 관리** | python-dotenv · pandas | `.env` 설정, 데이터 처리 |
| **선택 사항** | OpenAI · Google Maps · korean-romanizer · SQLAlchemy/Redis | AI/지도/DB 확장 예비 |
| **데이터 소스** | [도로명주소 API](https://business.juso.go.kr/addrlink/addrLinkApi.do) · [영문주소 API](https://business.juso.go.kr/addrlink/addrEngApi.do) | 정부 공식 주소 데이터 |

## 📁 프로젝트 구조 (Project Structure)

```
korean-address-converter-api/
├── app.py                    # FastAPI 메인 앱 (라우터 등록, 웹 UI)
├── api/
│   ├── address_search.py     # 한국 주소 검색 API (/api/korean/search)
│   └── english_address.py    # 영문 주소 검색 API (/api/english/search)
├── models/
│   └── address.py            # Pydantic 응답 모델
├── config/
│   └── settings.py           # 환경 변수 및 설정 관리
├── mock_data.py              # Mock 모드용 샘플 주소 데이터
├── templates/
│   └── index.html            # Bootstrap 5 웹 인터페이스
├── screenshots/              # 데모 스크린샷
├── requirements.txt
└── README.md
```

## 🚀 빠른 시작 (Quick Start)

### 1. 설치

```bash
git clone https://github.com/lhg96/korean-address-converter-api.git
cd korean-address-converter-api

# 가상 환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt
```

### 2. 환경 변수 설정

`.env` 파일을 생성하고 필요한 값을 채웁니다. **Mock 모드(기본값)**로 실행하려면 API 키 없이 바로 실행할 수 있습니다.

```env
# 서버 설정
HOST=127.0.0.1
PORT=8000
DEBUG=true
ENVIRONMENT=dev
LOG_LEVEL=INFO

# 데이터 모드 (기본: mock)
USE_MOCK_DATA=true   # false로 설정하면 아래 정부 API 키 필요

# 정부 도로명주소 / 영문주소 API 키
# 발급: https://business.juso.go.kr
ADDRESS_API_KEY=your_address_api_key
ENGLISH_ADDRESS_API_KEY=your_english_api_key
DETAIL_ADDRESS_API_KEY=your_detail_api_key

# 선택: 외부 AI/지도 서비스
OPENAI_API_KEY=
GOOGLE_MAPS_API_KEY=
GOOGLE_TRANSLATE_API_KEY=
```

> **⚠️ Live 모드 사용 시**: [business.juso.go.kr](https://business.juso.go.kr)에서 API 키를 발급받아 `USE_MOCK_DATA=false`로 설정해야 합니다. `.env` 파일은 보안상 버전 관리에서 제외하세요.

### 3. 실행

```bash
python app.py
# 또는
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

브라우저에서 **http://localhost:8000** 접속 (웹 UI), **http://localhost:8000/docs** 접속 (Swagger UI)

## 📡 API 엔드포인트 (API Endpoints)

| Method | Endpoint | 설명 |
|--------|----------|------|
| `GET` | `/` | 웹 인터페이스 |
| `GET` | `/api/korean/search?keyword={키워드}&limit={개수}` | 한국 주소 검색 |
| `GET` | `/api/english/search?keyword={키워드}&limit={개수}` | 영문 주소 검색 |
| `GET` | `/docs` | Swagger UI 자동 문서 |
| `GET` | `/redoc` | ReDoc 자동 문서 |

**파라미터**

| 이름 | 타입 | 기본값 | 설명 |
|------|------|--------|------|
| `keyword` | string | (필수) | 검색 키워드 (도로명/구·군/동/건물명) |
| `limit` | int | `20` | 결과 개수 (1~100) |

### 한국 주소 검색 예시

```bash
curl "http://localhost:8000/api/korean/search?keyword=강남구&limit=20"
```

```json
{
  "success": true,
  "message": "주소 검색 완료: 2개 결과",
  "total_count": 2,
  "addresses": [
    {
      "full_address": "서울특별시 강남구 테헤란로 123",
      "zipcode": "06234",
      "region": "서울 강남구"
    },
    {
      "full_address": "서울특별시 강남구 역삼동 456",
      "zipcode": "06235",
      "region": "서울 강남구"
    }
  ]
}
```

### 영문 주소 검색 예시

```bash
curl "http://localhost:8000/api/english/search?keyword=gangnam&limit=20"
```

## 🧪 테스트 (Testing)

```bash
# 서버 실행 후 간단한 스모크 테스트
curl "http://localhost:8000/api/korean/search?keyword=테헤란로"
curl "http://localhost:8000/api/english/search?keyword=seoul"
```

- **Mock 모드**: `.env` 없이 즉시 실행 가능 (샘플 데이터 기반)
- **Live 모드**: 실제 정부 API 호출 → 일일 호출 한도에 주의 (테스트 시 Mock/LIVE 모드를 구분해 실행)

## 🚀 배포 (Deployment)

### Docker (예시)

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t address-search-api .
docker run -p 8000:8000 -e USE_MOCK_DATA=true address-search-api
```

### systemd (예시)

```ini
[Unit]
Description=Address Converter API
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/korean-address-converter-api
Environment="USE_MOCK_DATA=false"
ExecStart=/usr/bin/python3 app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

## 🔮 향후 확장 계획 (Roadmap)

- **다국어 주소 변환**: 영문(미국형)·일본식·중국식·독일식 주소 형식 변환
- **법정동 코드 검색**: 10자리 법정동 코드 기반 조회/통계
- **상세주소 검색**: 동·층·호 단위 상세 주소 (정부 상세주소 API 연동)
- **DB/캐시 연동**: PostgreSQL/MongoDB, Redis 캐싱
- **AI 기반**: 오타 교정, 주소 자동 완성, 지도 연동

## 📄 라이선스 (License)

이 프로젝트는 **MIT License**로 배포됩니다. 자세한 내용은 `LICENSE` 파일을 참조하세요.

참고 링크:
- [FastAPI](https://fastapi.tiangolo.com/)
- [도로명주소 API](https://business.juso.go.kr/addrlink/addrLinkApi.do)
- [Postcodify](https://github.com/poesis/postcodify)

## 🤝 기여 (Contributing)

1. Fork → Feature Branch (`git checkout -b feature/new-feature`) → Commit → Push → Pull Request
2. 변경 시 관련 API를 최소 1회 실행하여 검증해 주세요.
3. API 키는 반드시 `.env`로 관리하고 커밋하지 마세요.

## 📞 문의 (Contact)

**개발 컨설팅 및 외주 문의**

- **Email**: [hyun.lim@okkorea.net](mailto:hyun.lim@okkorea.net)
- **Homepage**: [https://www.okkorea.net](https://www.okkorea.net)

**전문 분야**: IoT 시스템 설계 · 임베디드 개발 (Arduino/ESP32) · AI 서비스 (LLM, MCP Agent) · 클라우드 (GCP) · 하드웨어 프로토타이핑

---

**Made with ❤️ using FastAPI and Bootstrap**
