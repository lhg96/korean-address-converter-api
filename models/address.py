"""
주소 관련 Pydantic 모델
"""

from pydantic import BaseModel, Field
from typing import List, Optional


class AddressInfo(BaseModel):
    """주소 정보 모델"""
    full_address: Optional[str] = Field(None, description="전체 주소")
    full_address_eng: Optional[str] = Field(None, description="영문 주소") 
    zipcode: Optional[str] = Field(None, description="우편번호")
    region: Optional[str] = Field(None, description="지역")


class AddressSearchResponse(BaseModel):
    """주소 검색 응답 모델"""
    success: bool = Field(True, description="성공 여부")
    message: str = Field("", description="응답 메시지")
    addresses: List[AddressInfo] = Field([], description="주소 목록")
    total_count: int = Field(0, description="총 결과 수")
