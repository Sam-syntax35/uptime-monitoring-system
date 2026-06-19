from pydantic import BaseModel, HttpUrl, ConfigDict


class ServiceCreate(BaseModel):
    name: str
    url: HttpUrl
    interval_seconds: int = 60


class ServiceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    url: str
    interval_seconds: int
    
    
  
    