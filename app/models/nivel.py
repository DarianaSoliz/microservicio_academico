from sqlalchemy import Column, Integer
from app.database import Base

class Nivel(Base):
    __tablename__ = "nivel"
    
    nivel = Column(Integer, primary_key=True)