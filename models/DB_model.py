from sqlalchemy import Column, Integer, String, DateTime
from database import Base
from datetime import datetime

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)  # Renamed from topic
    content = Column(String)  # Renamed from post
    tone = Column(String, default="professional")
    language = Column(String)
    word_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)