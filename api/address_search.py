"""
한국 주소 검색 API
"""

import aiohttp
import logging
from fastapi import APIRouter, Query, HTTPException

from models.address import AddressSearchResponse, AddressInfo
from config.settings import settings

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/korean", tags=["Korean Address"])


@router.get("/search")
async def search_korean_address(
    keyword: str = Query(..., description="검색 키워드"),
    limit: int = Query(20, ge=1, le=100)
):
    """한국 주소 검색"""
    if not keyword.strip():
        raise HTTPException(status_code=400, detail="검색 키워드가 필요합니다")
    
    # Mock 데이터 사용 여부 확인
    if settings.USE_MOCK_DATA:
        logger.info("Using mock data for address search")
        from mock_data import mock_addresses
        
        addresses = []
        for addr in mock_addresses:
            if keyword in addr["full_address"]:
                address_info = AddressInfo(
                    full_address=addr["full_address"],
                    zipcode=addr["zipcode"],
                    region=addr.get("region", "")
                )
                addresses.append(address_info)
                if len(addresses) >= limit:
                    break
        
        return AddressSearchResponse(
            success=True,
            message=f"주소 검색 완료: {len(addresses)}개 결과",
            addresses=addresses,
            total_count=len(addresses)
        )
    
    # 실제 정부 API 사용
    try:
        if not settings.ADDRESS_API_KEY:
            raise HTTPException(status_code=500, detail="ADDRESS_API_KEY가 설정되지 않았습니다")
        
        # 정부 도로명주소 API 호출
        params = {
            'confmKey': settings.ADDRESS_API_KEY,
            'currentPage': 1,
            'countPerPage': limit,
            'keyword': keyword,
            'resultType': 'json'
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.get(settings.ADDRESS_API_URL, params=params) as response:
                if response.status != 200:
                    raise HTTPException(status_code=response.status, detail="API 호출 실패")
                
                data = await response.json()
                
                # API 응답 구조 확인
                results = data.get('results', {})
                if results.get('common', {}).get('errorCode') != '0':
                    error_message = results.get('common', {}).get('errorMessage', 'API 오류')
                    return AddressSearchResponse(
                        success=False,
                        message=f"검색 오류: {error_message}",
                        addresses=[],
                        total_count=0
                    )
                
                # 주소 데이터 파싱
                juso_list = results.get('juso', [])
                addresses = []
                
                for juso in juso_list:
                    address_info = AddressInfo(
                        full_address=juso.get('roadAddr', ''),
                        zipcode=juso.get('zipNo', ''),
                        region=f"{juso.get('siNm', '')} {juso.get('sggNm', '')}".strip()
                    )
                    addresses.append(address_info)
                
                total_count = int(results.get('common', {}).get('totalCount', 0))
                
                return AddressSearchResponse(
                    success=True,
                    message=f"주소 검색 완료: {len(addresses)}개 결과",
                    addresses=addresses,
                    total_count=total_count
                )
                
    except Exception as e:
        logger.error(f"Korean search error: {e}")
        return AddressSearchResponse(
            success=False,
            message="검색 중 오류가 발생했습니다",
            addresses=[],
            total_count=0
        )
