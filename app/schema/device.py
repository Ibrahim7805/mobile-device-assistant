from pydantic import BaseModel, Field
from typing import Literal, Dict, List

class Device(BaseModel):
    brand: str
    model: str
    specs: Dict[str, str]
    release_year : int
    price_tier: Literal[
        "budget", 
        "mid-range",
        "flagship"
    ] 

class ExtractRequest(BaseModel):
    text :str = Field(max_length=200, min_length=1)

class ExtractResponse(Device):
    pass


class SearchRequest(BaseModel):
    q:str = Field(max_length=500, min_length=200)


class SearchResult(BaseModel):
    document:str
    score: float


class SearchResponse(BaseModel):
    results:List[SearchResult]

