from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey

Base = declarative_base()

class Operator(Base):
    __tablename__ = 'operators'

    id = Column(Integer, primary_key =True, index= True)
    name = Column(String(50), nullable=False)
    password = Column(String(100), nullable=False)
    