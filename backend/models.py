from sqlalchemy import Column,Integer,String,Float,DateTime
from datetime import datetime
from backend.database import Base

class Metric(Base):

    __tablename__="metrics"

    id=Column(Integer,primary_key=True)
    node=Column(String)
    cpu=Column(Float)
    memory=Column(Float)
    network=Column(Float)
    timestamp=Column(DateTime,default=datetime.utcnow)