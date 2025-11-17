# 🏠 Korean Address Search & Converter API

![Python](https://img.shields.io/badge/python-v3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-563D7C?style=flat&logo=bootstrap&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

A modern **FastAPI-based web service** for searching and converting Korean addresses using official government APIs. 한국 정부 공식 도로명주소 API와 영문주소 API를 활용하여 정확하고 실시간 주소 검색을 제공합니다.

## 📱 Screenshots

### Web Interface
![주소 검색 화면](screenshots/searchAddress.png)
*Korean Address Search Interface - Real-time search results with postal code information*

![영문 주소 검색 화면](screenshots/searchEnglishAddress.png)
*English Address Search Interface - Search Korean addresses with English keywords*

### API Documentation
![RESTful API 문서](screenshots/restfulAPIDoc.png)
*Auto-generated API Documentation via Swagger UI - Interactive testing available*

## 🌟 Key Features

### 📍 **Address Search**
- **Korean Address Search**: Using official government road address API
- **English Address Search**: Government English address search API
- **Real-time Search**: Accurate results with latest address data

### 🎯 **Supported Search Keywords**
- Road names: "테헤란로", "강남대로", "대종로594번길"
- District names: "강남구", "종로구", "해운대구" 
- Dong names: "역삼동", "청담동", "신사동"
- Building names: "코엑스", "롯데월드타워"

### 🌐 **Web Interface**
- Modern design based on Bootstrap 5
- Responsive layout (mobile-friendly)
- Real-time search result display
- Korean/English search support

## 🏗️ Project Structure

```
addresTransfer/
├── app.py                    # FastAPI main application
├── api/                      # API endpoints
│   ├── address_search.py     # Korean address search API
│   └── english_address.py    # English address search API
├── models/
│   └── address.py           # Address data models (Pydantic)
├── config/
│   └── settings.py          # Environment settings & API key management
├── templates/
│   └── index.html           # Web interface
├── mock_data.py             # Test sample data
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables (API keys)
└── README.md               # Project documentation
```

## 🚀 Quick Start

### 1. Environment Setup
```bash
# Clone repository
git clone <repository-url>
cd addresTransfer

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Environment Variables
Create `.env` file and configure as follows:
```env
# Server settings
HOST=127.0.0.1
PORT=8000
DEBUG=true
LOG_LEVEL=INFO

# API key settings (Government Road Address API)
# Get API keys from https://business.juso.go.kr
ADDRESS_API_KEY=your_address_api_key_here
ENGLISH_ADDRESS_API_KEY=your_english_api_key_here
USE_MOCK_DATA=false

# Environment configuration
ENVIRONMENT=dev
```

> **⚠️ Important**: To use government road address API, you need to get API keys from [business.juso.go.kr](https://business.juso.go.kr)

### 3. Run Server
```bash
python app.py
```

Or

```bash
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

### 4. Access Web Interface
Open browser and go to http://localhost:8000

## 📡 API Endpoints

### Korean Address Search
```http
GET /api/korean/search?keyword={search_term}&limit={result_count}
```

**Example Request:**
```bash
curl "http://localhost:8000/api/korean/search?keyword=강남구&limit=20"
```

**Response Example:**
```json
{
  "success": true,
  "message": "Address search completed: 2 results",
  "total_count": 2,
  "addresses": [
    {
      "full_address": "서울특별시 강남구 테헤란로 123",
      "zipcode": "06234",
      "region": "서울 강남구"
    }
  ]
}
```

### English Address Search
```http
GET /api/english/search?keyword={search_term}&limit={result_count}
```

**Example Request:**
```bash
curl "http://localhost:8000/api/english/search?keyword=gangnam&limit=20"
```

## 🎨 Web Interface Features

### Korean Address Search (Blue Card)
- Search addresses with Korean keywords
- Real-time search result display
- Includes postal code and region information

### English Address Search (Green Card)  
- Search addresses with English keywords
- Provides English address results
- Korean-English address mapping information

### Search Functions
- **Keyword Input**: Enter address to search in input field
- **Enter Key Support**: Quick search with Enter key
- **Real-time Results**: Display results immediately after search
- **Loading Status**: Show spinner during search

## 🛠️ Tech Stack

### Backend
- **FastAPI**: High-performance Python web framework
- **Pydantic**: Data validation and serialization
- **aiohttp**: Asynchronous HTTP client
- **uvicorn**: ASGI server

### Frontend
- **Bootstrap 5**: Modern UI framework
- **Font Awesome**: Icon library
- **JavaScript ES6+**: Modern JavaScript
- **Fetch API**: HTTP communication

### Data Sources
- **Government Road Address API**: https://business.juso.go.kr/addrlink/addrLinkApi.do
- **Government English Address API**: https://business.juso.go.kr/addrlink/addrEngApi.do

## 🔧 Configuration Options

### Mock Data vs Real API
```env
# Use mock data (for development/testing)
USE_MOCK_DATA=true

# Use real government API (for production)
USE_MOCK_DATA=false
```

### Logging Level
```env
LOG_LEVEL=INFO    # DEBUG, INFO, WARNING, ERROR
```

### Server Settings
```env
HOST=127.0.0.1   # Binding host
PORT=8000        # Server port
DEBUG=true       # Debug mode
```

## 🧪 Testing

### Direct API Testing
```bash
# Test Korean address search
python3 -c "
import requests
response = requests.get('http://localhost:8000/api/korean/search?keyword=강남구')
print(response.json())
"

# Test English address search
python3 -c "
import requests
response = requests.get('http://localhost:8000/api/english/search?keyword=gangnam')
print(response.json())
"
```

### Web Interface Testing
1. Access http://localhost:8000
2. Open developer console (F12)
3. Enter search terms for testing
4. Check API call logs in console

## 📚 API Documentation

After running the server, you can view auto-generated API documentation at:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔐 Security & API Keys

### API Key Management
- Government road address API keys are managed in `.env` file
- Environment variables recommended for production deployment
- Keep `.env` file out of version control to prevent API key exposure

### CORS Settings
```python
# Allow access from all domains (for development)
allow_origins=["*"]

# For production, allow only specific domains
allow_origins=["https://yourdomain.com"]
```

## 🚀 Deployment

### Docker Deployment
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
# Build Docker image
docker build -t address-search-api .

# Run Docker container
docker run -p 8000:8000 -e ADDRESS_API_KEY=your_key address-search-api
```

### System Service Setup
```ini
# /etc/systemd/system/address-api.service
[Unit]
Description=Address Search API
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/addresTransfer
Environment="ADDRESS_API_KEY=your_key"
Environment="USE_MOCK_DATA=false"
ExecStart=/usr/bin/python3 app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

## 🚀 Future Upgrade Plans

### 🔄 **Address Conversion Features**
- **Multi-language Address Conversion**: Convert Korean addresses to English (US format), Japanese, Chinese, German formats
- **Structured Address Information**: Provide detailed information such as postal codes, city names, district/county names
- **Address Format Standardization**: Format conversion according to country-specific address systems

### 📊 **Extended Search Features**
- **Detailed Address Search**: Detailed address information including building dong, floor, room number
- **Legal Dong Code Search**: Utilize 10-digit legal dong code dataset
- **Administrative Dong Information**: Link with Statistics Korea administrative dong data
- **Postal Code Search**: Regional postal codes and English-Korean road name addresses

### 🤖 **AI-based Features**
- **Smart Address Recommendation**: AI-based address auto-completion
- **Address Typo Correction**: Search term correction through natural language processing
- **Multi-language Translation**: Integration with Google Translate API

### 🔧 **System Expansion**
- **Database Integration**: PostgreSQL/MongoDB support
- **Caching System**: Performance optimization through Redis
- **API Key Management**: Multi-API key load balancing
- **Real-time Monitoring**: System status and usage statistics

### 📱 **User Experience Improvements**
- **Map Integration**: Google Maps/Kakao Map API integration
- **Favorites**: Save frequently searched addresses
- **Search History**: Recent search history management
- **Excel Download**: Batch download of search results

## 🤝 Contributing

1. Fork this repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## 📄 License

This project is distributed under the MIT License. See the `LICENSE` file for more details.

## 📞 Contact

**Development Consulting & Outsourcing Services Available**

### 👨‍💼 Project Manager Contact

**Email**: [hyun.lim@okkorea.net](mailto:hyun.lim@okkorea.net)  
**Homepage**: [https://www.okkorea.net](https://www.okkorea.net)

### 🛠️ Expertise Areas

- **IoT System Design & Development**
- **Embedded Software Development** (Arduino, ESP32)
- **AI Service Development** (LLM, MCP Agent)
- **Cloud Service Construction** (Google Cloud Platform)
- **Hardware Prototyping**

### 💼 Services

- **Technical Consulting**: IoT project planning and design consultation
- **Development Outsourcing**: Full-stack development from firmware to cloud
- **Educational Services**: Embedded/IoT development training and mentoring

---

## 🙏 Acknowledgments

- **Government Road Address API**: Providing accurate address data
- **FastAPI**: Fast and modern API framework
- **Bootstrap**: Beautiful UI components

---

**Made with ❤️ using FastAPI and Bootstrap**

## Setup

### Requirements
- Python 3.11+
- (선택) `pytest`, `docker`, `systemd`

### 1. Repository
```bash
git clone <repository-url>
cd addresTransfer
```

### 2. Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Variables
생성한 `.env` 파일에 필요한 값을 채웁니다.

```bash
# 서버
HOST=127.0.0.1
PORT=8000
DEBUG=true
ENVIRONMENT=dev
LOG_LEVEL=INFO

# 데이터 모드
USE_MOCK_DATA=true  # false로 두면 실시간 API 호출

# 도로명주소 / 영문주소 / 상세주소 API
# https://business.juso.go.kr 에서 발급받은 API 키를 입력
ADDRESS_API_KEY=your_address_api_key
ENGLISH_ADDRESS_API_KEY=your_english_api_key
DETAIL_ADDRESS_API_KEY=your_detail_api_key

# 선택: 외부 AI/지도 서비스
OPENAI_API_KEY=
GOOGLE_MAPS_API_KEY=
GOOGLE_TRANSLATE_API_KEY=
```

### 5. Run Locally
```bash
python app.py
# or
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### Switching Data Modes
- `USE_MOCK_DATA=true`: 샘플 데이터/Mock 통계/테스트 키
- `USE_MOCK_DATA=false`: `ADDRESS_API_KEY`, `ENGLISH_ADDRESS_API_KEY`, `DETAIL_ADDRESS_API_KEY` 필수

## API Reference

| Endpoint | Method | 설명 |
| --- | --- | --- |
| `/api/search-address/` | `GET/POST` | 키워드 기반 도로명주소 검색 |
| `/api/convert` | `POST` | 간단한 주소 변환 (문자열) |
| `/api/convert-detailed` | `POST` | 구조화된 상세 변환 결과 |
| `/api/english-address/search` | `GET` | 영문 주소 검색 (신규) |
| `/api/detail-address/search` | `GET` | 상세주소/동·층·호 정보 (신규) |
| `/api/legal-dong/search` | `GET` | 법정동명/코드 키워드 검색 |
| `/api/legal-dong/code/{code}` | `GET` | 10자리 법정동 코드 정확 조회 |
| `/api/legal-dong/statistics` | `GET` | 시도별 분포 등 통계 |
| `/api/health` | `GET` | 헬스 체크 |
| `/api/api/info` | `GET` | 지원 포맷/엔드포인트/문서 URL |
| `/api/api/validate-key` | `GET` | 도로명주소 API 키 검증 (Live 모드) |
| `/api/mock/stats` | `GET` | Mock 데이터 통계 (Mock 모드) |

### Sample Payloads

#### 주소 변환
```bash
POST /api/convert-detailed
{
  "input_address": "서울특별시 강남구 테헤란로 123",
  "target_format": "영문(미국형)"
}
```

```json
{
  "original_address": "서울특별시 강남구 테헤란로 123",
  "converted_address": "123 Teheran-ro, Gangnam-gu, Seoul, South Korea",
  "target_format": "영문(미국형)",
  "postal_code": "06234",
  "country": "South Korea",
  "city": "Seoul",
  "district": "Gangnam-gu",
  "street": "Teheran-ro",
  "building_name": "",
  "notes": "도로명주소 API 기반 변환"
}
```

#### 영문주소 검색 (신규)
```bash
GET /api/english-address/search?keyword=Seoul&currentPage=1&countPerPage=10
```

응답 예시:
```json
{
  "success": true,
  "message": "영문주소 검색 성공: 1516개 결과",
  "total_count": 1516,
  "addresses": [
    {
      "road_addr": "101 Teheran-ro, Gangnam-gu, Seoul",
      "korAddr": "서울특별시 강남구 테헤란로 101",
      "zip_no": "06134",
      "eng_addr": "101 Teheran-ro, Gangnam-gu, Seoul",
      "bdMgtSn": "1168010100106480024023791"
    }
  ]
}
```

에러 코드:

| 코드 | 의미 |
| --- | --- |
| `0` | 정상 |
| `E0001` | 승인되지 않은 KEY |

#### 상세주소 검색 (신규)
```bash
GET /api/detail-address/search?admCd=1168010100&rnMgtSn=116803122010&buldMnnm=101&buldSlno=0&searchType=dong
```

응답 예시:
```json
{
  "success": true,
  "message": "상세주소 검색 성공: 2개 결과",
  "total_count": 2,
  "details": [
    {
      "adm_cd": "1168010100",
      "rn_mgt_sn": "116803122010",
      "dong_nm": "A동",
      "floor_nm": "3층",
      "ho_nm": "301호"
    }
  ]
}
```

에러 코드:

| 코드 | 의미 |
| --- | --- |
| `0` | 정상 |
| `-999` | 시스템 오류 |
| `E0001`~`E0006` | 필수 파라미터 누락/권한 문제 |

#### 법정동 검색
```bash
GET /api/legal-dong/search?keyword=종로구
```

응답 예시:
```json
{
  "success": true,
  "message": "법정동 검색 완료: 25개 결과",
  "total_count": 114,
  "dong_list": [
    {
      "dong_code": "1111010100",
      "dong_name": "서울특별시 종로구 청운동",
      "is_abolished": false
    }
  ]
}
```

## Web Interface

- 접속: `http://localhost:8000/`
- 기능: 주소 검색, 변환 폼, 결과 카드, API 모드 표시(MockData/LIVE)
- 템플릿: `templates/index.html` (Bootstrap 5, Font Awesome)

## Testing

| 명령 | 설명 |
| --- | --- |
| `cd tests && python run_all_tests.py` | 구성/모델/Mock/API/엔드포인트 전체 테스트 |
| `python -m pytest -v` | pytest 기반 전체 실행 |
| `python tests/run_extended_api_tests.py` | 도로명/영문/상세 주소 API 통합 테스트 (23개) |
| `pytest tests/test_english_address_api.py -v -s` | 영문주소 전용 |
| `pytest tests/test_detail_address_api.py -v -s` | 상세주소 전용 |

최근 실행 기준:
- 총 **23개** 확장 API 테스트 (기존 8 + 영문 6 + 상세 9) 모두 통과
- 실행 시간: 약 8.5초
- 테스트에서 Live API 호출 시 실제 정부 API 한도에 영향을 줄 수 있으므로 Mock/LIVE 모드를 구분해서 실행하세요.

## Deployment

### Docker
```Dockerfile
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### systemd (예시)
```
[Unit]
Description=Address Converter API
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/addresTransfer
Environment="USE_MOCK_DATA=false"
ExecStart=/usr/bin/python3 app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

## Contributing & License

1. Fork → Branch → Commit → Push → PR
2. 변경 시 해당 API 테스트를 최소 1회 실행해주세요.
3. Mock/LIVE 모드 및 API 키를 `.env`로 관리해 주세요.

이 프로젝트는 **MIT License**로 배포됩니다.  
참고 링크:
- [FastAPI](https://fastapi.tiangolo.com/)
- [도로명주소 API](https://business.juso.go.kr/addrlink/addrLinkApi.do)
- [Postcodify](https://github.com/poesis/postcodify)

**Made with ❤️ by AI Assistant**
