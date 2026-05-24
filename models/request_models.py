from pydantic import BaseModel
from typing import Optional

class PostRequest(BaseModel):
    topic: str
    length: str
    language: str
    tone: Optional[str] = None
    post: Optional[str] = None