from datetime import datetime
from pydantic import BaseModel, HttpUrl, ConfigDict

class URLCreate(BaseModel):
    original_url: HttpUrl

class URLOut(BaseModel):
    short_code: str
    original_url: str
    clicks: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)